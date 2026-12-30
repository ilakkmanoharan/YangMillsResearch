#!/usr/bin/env python3
"""Offline recursive queue. Cloud agent performs network, mathematics, Lean and submissions."""
import argparse, copy, datetime as dt, json, os, re, tempfile
from pathlib import Path

REPOS = ("YangMillsResearch", "YangMillsMassGapLab", "YangMillsMassGapLab-backup")
STATES = {"ready", "running", "blocked", "waiting_children", "verified", "integrated"}
ID = re.compile(r"task[1-9][0-9]*(?:\.[1-9][0-9]*)*\Z")
SHA = re.compile(r"[0-9a-f]{40}\Z")
MAX_ACTIVE = 2

def require(test, msg):
    if not test: raise ValueError(msg)

def instant(value):
    t = dt.datetime.fromisoformat(value.replace("Z", "+00:00"))
    require(t.tzinfo is not None, "timestamp must have offset")
    return t

def day(value):
    require(dt.date.fromisoformat(value).isoformat() == value, "date YYYY-MM-DD")
    return value

def read(path): return json.loads(Path(path).read_text(encoding="utf-8"))
def dump(x): return json.dumps(x, indent=2, ensure_ascii=False, sort_keys=True)+"\n"

def write(path, content):
    path=Path(path); path.parent.mkdir(parents=True,exist_ok=True)
    fd,tmp=tempfile.mkstemp(dir=path.parent,prefix=".queue-")
    try:
        with os.fdopen(fd,"w",encoding="utf-8") as f: f.write(content)
        os.replace(tmp,path)
    finally:
        if os.path.exists(tmp): os.unlink(tmp)

def empty(): return {"schema":1,"revision":0,"next_root":1,"nodes":{},"daily":{}}

def verify_gate(v):
    require(v.get("verdict")=="pass" and v.get("statement_match") is True
            and v.get("axiom_audit_pass") is True and v.get("no_sorry_admit") is True
            and SHA.fullmatch(v.get("head_sha","")) and v.get("checker_receipt")
            and v.get("declarations") and v.get("toolchain"),
            "exact statement, actual Lean checker/axiom receipt, pin and commit required")

def integration_gate(b):
    require(b.get("integration_pr") and b.get("paper") and b.get("reciprocal_links_verified") is True
            and all(b.get("component_prs",{}).get(k) for k in ("reduction","hypothesis","lean_proof"))
            and b.get("routing_receipt"),"integration requires component PRs, matching paper and routing receipts")

def validate(g):
    ns=g["nodes"]
    require(g["schema"]==1 and isinstance(g["revision"],int),"unknown schema")
    require(len({n["key"] for n in ns.values()})==len(ns),"duplicate objective key")
    require(sum(n["status"]=="running" for n in ns.values())<=MAX_ACTIVE,"too many claims")
    for i,n in ns.items():
        require(ID.fullmatch(i) and n["id"]==i,"bad ID")
        require(n["status"] in STATES and type(n["priority"]) is int and 0<=n["priority"]<=100,"bad state/rank")
        require(n["priority_reason"] and n["sources"],"priorities and sources required")
        p=n["parent"]
        if p: require(p in ns and i.rsplit(".",1)[0]==p and i in ns[p]["children"],"bad parent")
        else: require("." not in i,"bad root")
        for c in n["children"]: require(c in ns and ns[c]["parent"]==i,"bad child")
        for d in n["depends_on"]+n["related"]: require(d in ns and d!=i,"unknown/self link")
        require(bool(n["lease"])==(n["status"]=="running"),"lease mismatch")
        if n["lease"]: instant(n["lease"]["expires_at"])
        if n["status"] in {"verified","integrated"}: verify_gate(n["verification"])
        if n["status"]=="integrated": integration_gate(n["batch"])
    visiting,visited=set(),set()
    def visit(i):
        require(i not in visiting,"dependency/child cycle")
        if i in visited: return
        visiting.add(i)
        for d in ns[i]["depends_on"]+ns[i]["children"]: visit(d)
        visiting.remove(i);visited.add(i)
    for i in ns: visit(i)
    return g

def new_node(i,c,parent,date):
    require(type(c["priority"]) is int and 0<=c["priority"]<=100,"bad rank")
    require(all(isinstance(c.get(k),str) and c[k].strip() for k in
                ("key","title","area","theory","objective","priority_reason")),"missing task details")
    require(isinstance(c["sources"],list) and c["sources"],"source-grounded candidate required")
    return dict(id=i,key=c["key"],parent=parent,children=[],related=[],depends_on=list(c.get("depends_on",[])),
        title=c["title"],area=c["area"],theory=c["theory"],objective=c["objective"],sources=c["sources"],
        priority=c["priority"],priority_reason=c["priority_reason"],first_seen=date,status="ready",
        scheduled={"date":date,"kind":"priority queue; no guaranteed execution time"},lease=None,
        attempts=[],batch={},verification={},next_child=1)

def ranked(g):
    ns=g["nodes"]
    return sorted((n for n in ns.values() if n["status"] in {"ready","waiting_children"} and
         all(ns[d]["status"] in {"verified","integrated"} for d in
             n["depends_on"]+(n["children"] if n["status"]=="waiting_children" else []))),
         key=lambda n:(-n["priority"],n["first_seen"],tuple(map(int,n["id"][4:].split(".")))))

def plan(g,obs,date):
    day(date);require(date not in g["daily"],"daily snapshot is write-once")
    instant(obs["observed_at"]);pins=obs["repositories"]
    require(set(pins)==set(REPOS),"account for all three Yang-Mills repositories")
    for r,p in pins.items():
        require(p.get("coverage") and (SHA.fullmatch(p.get("head_sha","")) or p.get("blocker")),"exact repo pin or blocker: "+r)
    cs=obs["candidates"]
    require(len(cs)<=30 and (len(cs)>=5 or obs.get("shortfall_reason")),"5–30 genuine tasks or documented shortfall")
    require(len({c["key"] for c in cs})==len(cs),"duplicate daily key")
    keys={n["key"]:i for i,n in g["nodes"].items()};ids=[]
    for c in cs:
        if c["key"] in keys:
            i=keys[c["key"]];n=g["nodes"][i]
            n["priority"],n["priority_reason"]=c["priority"],c["priority_reason"]
            n["sources"]=sorted(set(n["sources"]+c["sources"]))
        else:
            i="task"+str(g["next_root"]);g["next_root"]+=1
            g["nodes"][i]=new_node(i,c,None,date);keys[c["key"]]=i
        ids.append(i)
    for c,i in zip(cs,ids):
        for k in c.get("dependency_keys",[]):
            require(k in keys,"unknown dependency key "+k)
            if keys[k] not in g["nodes"][i]["depends_on"]: g["nodes"][i]["depends_on"].append(keys[k])
    ids.sort(key=lambda i:-g["nodes"][i]["priority"])
    g["daily"][date]={"date":date,"observed_at":obs["observed_at"],"repositories":pins,
        "shortfall_reason":obs.get("shortfall_reason"),"tasks":[{k:copy.deepcopy(g["nodes"][i][k]) for k in
        ("id","title","area","objective","priority","priority_reason","status","depends_on","sources")} for i in ids]}
    validate(g)

def claim(g,task,worker,now,minutes):
    t=instant(now);require(1<=minutes<=180 and worker.strip(),"lease 1–180 min, owner required")
    active=[n for n in g["nodes"].values() if n["status"]=="running"]
    require(len(active)<MAX_ACTIVE,"all claim slots occupied")
    require(not any(instant(n["lease"]["expires_at"])<=t for n in active),"expired lease; reconcile side effects first")
    require(ranked(g) and ranked(g)[0]["id"]==task,"claim highest eligible objective")
    n=g["nodes"][task];n["status"]="running"
    n["lease"]={"worker":worker,"started_at":now,"expires_at":(t+dt.timedelta(minutes=minutes)).isoformat()}
    n["scheduled"]={"kind":"claimed","at":now,"worker":worker};validate(g)

def record(g,task,worker,when,u):
    instant(when);n=g["nodes"][task]
    require(n["status"]=="running" and n["lease"]["worker"]==worker,"claim owner required")
    require(u.get("result") and u.get("theory_note") and u.get("evidence"),"record actual theory, result and evidence")
    st=u["status"];require(st in STATES-{"running"},"bad result state")
    require(st!="blocked" or u.get("blocker"),"blocked needs exact reason")
    if st in {"verified","integrated"}: verify_gate(u.get("verification",{}))
    if st=="integrated": integration_gate(u.get("batch",{}))
    keys={v["key"]:i for i,v in g["nodes"].items()};following=[];date=day(u["date"])
    require(isinstance(u.get("next_objectives"),list),"explicit next_objectives required; [] allowed")
    for c in u["next_objectives"]:
        key=c["key"];require(key!=n["key"],"self rediscovery")
        if key in keys:
            i=keys[key]
            if i not in n["children"] and i not in n["related"]: n["related"].append(i)
        else:
            i=task+"."+str(n["next_child"]);n["next_child"]+=1
            g["nodes"][i]=new_node(i,c,task,date);n["children"].append(i);keys[key]=i
        following.append(i)
    for c in u["next_objectives"]:
        child=g["nodes"][keys[c["key"]]]
        if child["parent"]==task:
            for k in c.get("dependency_keys",[]):
                require(k in keys,"unknown child dependency")
                if keys[k] not in child["depends_on"]: child["depends_on"].append(keys[k])
    require(st!="waiting_children" or n["children"],"waiting_children requires children")
    n["attempts"].append(dict(at=when,worker=worker,result=u["result"],theory_note=u["theory_note"],
        evidence=u["evidence"],status=st,next_objectives=following,blocker=u.get("blocker"),
        scope=u.get("scope","Open/conditional unless exact matching verification"),batch=u.get("batch",{}),
        verification=u.get("verification",{})))
    n["status"]=st;n["lease"]=None
    if "verification" in u: n["verification"]=u["verification"]
    if "batch" in u: n["batch"]=u["batch"]
    n["scheduled"]={"kind":"awaiting prerequisites" if st in {"blocked","waiting_children"} else "checkpoint recorded","at":when}
    validate(g)

def reopen(g,task,when,note,evidence,expired=False):
    t=instant(when);n=g["nodes"][task]
    require(note and evidence,"observed reconciliation mandatory")
    if expired: require(n["status"]=="running" and instant(n["lease"]["expires_at"])<=t,"only expired claim")
    else: require(n["status"]=="blocked","only blocked task")
    n["attempts"].append(dict(at=when,result="Reconciliation: "+note,evidence=evidence,status="ready"))
    n["status"]="ready";n["lease"]=None;n["scheduled"]={"kind":"reopened","at":when};validate(g)

def task_md(n):
    lines=[f'# {n["id"]} — {n["title"]}',f'Area: {n["area"]}',f'Priority: {n["priority"]}/100 — {n["priority_reason"]}',
        f'Status: **{n["status"]}** | First seen: {n["first_seen"]}',f'Parent: {n["parent"] or "root"}',
        f'Dependencies: {", ".join(n["depends_on"]) or "none"}',f'Scheduled: {n["scheduled"]}',"## Theory",n["theory"],
        "## Decisive objective",n["objective"],"## Evidence sources"]+["- "+v for v in n["sources"]]+["## Work checkpoints"]
    for a in n["attempts"]:
        lines += [f'### {a["at"]} — {a["status"]}',a["result"],a.get("theory_note",""),"Evidence: "+str(a.get("evidence")),
                  "Scope: "+a.get("scope","not a proof claim")]
        if a.get("blocker"): lines+=["Blocker: "+a["blocker"]]
        if a.get("next_objectives"): lines+=["Next: "+", ".join(a["next_objectives"])]
    lines+=["## Next decisive mathematical objectives",", ".join(n["children"]) or "None yet; derive after substantive work.",
        "Related existing objectives: "+(", ".join(n["related"]) or "none"),"## Batch PR, paper, checker and routing evidence",
        "    "+dump({"batch":n["batch"],"verification":n["verification"]}).strip().replace("\n","\n    ")]
    if n.get("scoped_receipts"):
        lines+=["## Subsequent scoped evidence (does not promote task status)", "    "+dump(n["scoped_receipts"]).strip().replace("\n","\n    ")]
    return "\n\n".join(lines)+"\n"

def snapshot_md(s):
    lines=[f'# Yang–Mills decisive objectives — {s["date"]}',"Morning/initial snapshot; open hypotheses are not proofs.",
           f'Observed: {s["observed_at"]}',"## Repository evidence"]
    for r,p in sorted(s["repositories"].items()): lines += [f'- {r}: {p.get("head_sha",p.get("blocker"))} — {p["coverage"]}']
    lines += ["","## Ranked worklist"]
    if s.get("shortfall_reason"): lines += [s["shortfall_reason"]]
    for n in s["tasks"]:
        lines += [f'- **{n["id"]} · {n["priority"]}/100 · {n["title"]}** ({n["status"]})',
            f'  - {n["objective"]}',f'  - Priority: {n["priority_reason"]}',f'  - Dependencies: {", ".join(n["depends_on"]) or "none"}']
    return "\n".join(lines)+"\n"

def map_md(g):
    lines=[f'# Yang–Mills task map — revision {g["revision"]}',
        "100 = highest. Blocked/waiting are OPEN, not proofs.","","## Next eligible"]
    lines += [f'- {n["id"]} ({n["priority"]}) {n["title"]}' for n in ranked(g)]
    lines += ["","## Whole recursive objective tree",""]
    def node(i,depth):
        n=g["nodes"][i]
        lines.append("    "+"  "*depth+f'{i} [{n["priority"]}, {n["status"]}] {n["title"]} | children={",".join(n["children"]) or "-"} | deps={",".join(n["depends_on"]) or "-"} | schedule={n["scheduled"]} | batch={n["batch"].get("integration_pr", n["batch"].get("existing_integration_pr","-"))}')
        for c in n["children"]: node(c,depth+1)
    for i,n in sorted(g["nodes"].items(),key=lambda pair:tuple(map(int,pair[0][4:].split(".")))):
        if not n["parent"]: node(i,0)
    return "\n".join(lines)+"\n"

def save(root,g,old):
    validate(g);g["revision"]=old+1
    base=Path(root)/"everyday-tasks"; graph=base/"yang-mills/graph.json"
    # Write-once dated snapshots; one atomic Git tree with exact parent is mandatory on remote.
    for date,s in g["daily"].items():
        for suffix,data in [("TASKS.json",dump(s)),("TASKS.md",snapshot_md(s))]:
            p=base/date/suffix
            require(not p.exists() or p.read_text(encoding="utf-8")==data,"immutable daily snapshot mismatch")
            if not p.exists(): write(p,data)
    for i,n in g["nodes"].items(): write(base/n["first_seen"]/"tasks"/(i+".md"),task_md(n))
    write(base/"yang-mills/MAP.md",map_md(g));write(graph,dump(g))
    # Generate the master on every mutation; graph is the authoritative state.
    # Import lazily so this module remains usable by dispatcher and tests.
    import importlib.util
    spec=importlib.util.spec_from_file_location("ym_dispatcher",Path(__file__).with_name("dispatcher.py"))
    disp=importlib.util.module_from_spec(spec);spec.loader.exec_module(disp)
    disp.persist(root,g,dt.datetime.now(dt.timezone.utc).isoformat())

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root",default=".");p.add_argument("--expect-revision",type=int)
    s=p.add_subparsers(dest="op",required=True)
    q=s.add_parser("plan");q.add_argument("--date",required=True);q.add_argument("--observations",required=True)
    q=s.add_parser("rank");q.add_argument("--limit",type=int,default=2)
    q=s.add_parser("claim");q.add_argument("--task",required=True);q.add_argument("--worker",required=True);q.add_argument("--now",required=True);q.add_argument("--minutes",type=int,default=90)
    q=s.add_parser("record");q.add_argument("--task",required=True);q.add_argument("--worker",required=True);q.add_argument("--now",required=True);q.add_argument("--update",required=True)
    for op in ("unblock","reconcile"):
        q=s.add_parser(op);q.add_argument("--task",required=True);q.add_argument("--now",required=True);q.add_argument("--note",required=True);q.add_argument("--evidence",required=True)
    q=s.add_parser("email");q.add_argument("--date",required=True)
    s.add_parser("check")
    a=p.parse_args();path=Path(a.root)/"everyday-tasks/yang-mills/graph.json"
    g=validate(read(path)) if path.exists() else empty();old=g["revision"]
    if a.op=="rank":
        free=MAX_ACTIVE-sum(n["status"]=="running" for n in g["nodes"].values())
        print(dump([{"id":n["id"],"priority":n["priority"],"title":n["title"]} for n in ranked(g)[:max(0,min(a.limit,free))]]));return
    if a.op=="check": print(f"OK revision {old}; {len(g['nodes'])} objectives");return
    if a.op=="email": print(snapshot_md(g["daily"][day(a.date)]));return
    require(a.expect_revision==old,"stale/missing graph revision: reload")
    if a.op=="plan": plan(g,read(a.observations),a.date)
    elif a.op=="claim": claim(g,a.task,a.worker,a.now,a.minutes)
    elif a.op=="record": record(g,a.task,a.worker,a.now,read(a.update))
    else: reopen(g,a.task,a.now,a.note,a.evidence,a.op=="reconcile")
    save(a.root,g,old);print(f"Saved revision {g['revision']}; {len(g['nodes'])} objectives")

if __name__=="__main__": main()
