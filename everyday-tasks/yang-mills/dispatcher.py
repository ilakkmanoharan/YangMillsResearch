#!/usr/bin/env python3
"""Automatic next-objective selection and claim for the cloud research executor.

The graph is authoritative. No regex over prose decides priority. This program
does not impersonate an LLM, invoke a paid API, or claim to prove mathematical
statements. A cloud agent consumes the emitted work order after Git CAS readback.
"""
import argparse
import datetime as dt
import importlib.util
import json
import sys
from pathlib import Path

def load_queue():
    spec=importlib.util.spec_from_file_location("ym_research_queue",Path(__file__).with_name("queue.py"))
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);return mod

q=load_queue()

def order(g,now,parallel=False):
    q.validate(g)
    t=q.instant(now)
    active=[n for n in g["nodes"].values() if n["status"]=="running"]
    expired=[n["id"] for n in active if q.instant(n["lease"]["expires_at"])<=t]
    eligible=q.ranked(g)
    capacity=max(0,q.MAX_ACTIVE-len(active)) if parallel else (0 if active else 1)
    if expired or capacity==0: dispatchable=[]
    else: dispatchable=eligible[:capacity]
    return {"revision":g["revision"],"generated_at":now,
            "next_task_id":dispatchable[0]["id"] if dispatchable else None,
            "next_eligible_id":eligible[0]["id"] if eligible else None,
            "reason":"expired lease requires reconciliation" if expired else
                     "active claim; sequential default or capacity exhausted" if active and not capacity else
                     "no eligible task; reconcile actual blockers" if not eligible else "eligible",
            "active_ids":[n["id"] for n in active],"expired_ids":expired,
            "dispatchable_ids":[n["id"] for n in dispatchable],
            "eligible_order":[{"id":n["id"],"priority":n["priority"],"title":n["title"],
                                "status":n["status"],"dependencies":n["depends_on"]} for n in eligible],
            "all_tasks":[{"id":n["id"],"priority":n["priority"],"title":n["title"],"status":n["status"],
                          "area":n["area"],"parent":n["parent"],"children":n["children"],
                          "depends_on":n["depends_on"],"scheduled":n["scheduled"],"scoped_receipts":n.get("scoped_receipts",[])}
                         for n in sorted(g["nodes"].values(),key=lambda n:(-n["priority"],n["first_seen"],tuple(map(int,n["id"][4:].split(".")))))]}

def master_md(m):
    next_id=m["next_task_id"] or "NONE"
    next_eligible=m["next_eligible_id"] or "NONE"
    lines=["# Master research task list",f"Graph revision: {m['revision']}",
           f"NEXT_TASK_ID: {next_id}",f"NEXT_ELIGIBLE_ID: {next_eligible}",
           f"The next highest-priority eligible task is {next_eligible}.",
           f"Dispatch state: {m['reason']}",f"Active: {', '.join(m['active_ids']) or 'none'}",
           "","## Eligible execution order","", "    ORDER | PRIORITY | ID | STATUS | OBJECTIVE"]
    for index,n in enumerate(m["eligible_order"],1):
        lines.append(f"    {index:>4} | {n['priority']:>3} | {n['id']} | {n['status']} | {n['title']}")
    lines += ["","## All recursive objectives (including waiting and blocked)","",
              "    PRIORITY | ID | STATUS | PARENT | CHILDREN | OBJECTIVE"]
    for n in m["all_tasks"]:
        lines.append(f"    {n['priority']:>3} | {n['id']} | {n['status']} | {n['parent'] or '-'} | {','.join(n['children']) or '-'} | {n['title']}")
    lines += ["","The machine-readable master is derived from graph.json; NEXT_TASK_ID applies to the default sequential policy at generation time. Recompute against current graph, time, claim status and exact Git head before dispatch. The eligible order is not proof acceptance."]
    return "\n".join(lines)+"\n"

def persist(root,g,now):
    m=order(g,now)
    p=Path(root)/"everyday-tasks/yang-mills"
    q.write(p/"MASTER_TASKS.json",q.dump(m));q.write(p/"MASTER_TASKS.md",master_md(m))
    return m

def make_work(g,i,worker,resumed=False):
    n=g["nodes"][i]
    return {"action":"resume_research" if resumed else "start_research",
            "task_id":i,"graph_revision":g["revision"],"worker":worker,"lease":n["lease"],"priority":n["priority"],
            "title":n["title"],"area":n["area"],"theory":n["theory"],"objective":n["objective"],"sources":n["sources"],
            "priority_reason":n["priority_reason"],"depends_on":n["depends_on"],"prior_attempts":n["attempts"],
            "existing_batch":n["batch"],"verification":n["verification"],
            "task_file":f"everyday-tasks/{n['first_seen']}/tasks/{i}.md",
            "required_next_action":"Commit claim, read back exact remote lease and revision, then perform actual research using the task sources. Run scoped eligible exact Lean checks, write honest result/child objectives, reconcile existing batch/paper/venue receipts. Record checkpoint by queue.py record and commit it before dispatching again. Never mark unchecked statements verified."}

def next_claim(g,worker,now,minutes,parallel=False):
    q.require(worker.strip(),"unique worker ID required")
    t=q.instant(now)
    mine=[n for n in g["nodes"].values() if n["status"]=="running" and n["lease"]["worker"]==worker]
    q.require(len(mine)<=1,"worker already has multiple claims; reconcile")
    if mine and q.instant(mine[0]["lease"]["expires_at"])>t:
        return make_work(g,mine[0]["id"],worker,True),False
    m=order(g,now,parallel);i=m["next_task_id"]
    if not i:return {"action":"wait_or_reconcile","graph_revision":g["revision"],"master":m},False
    q.claim(g,i,worker,now,minutes)
    return make_work(g,i,worker),True

def attach_receipt(g,task,receipt,now):
    """Attach evidence to a non-running task without promoting its mathematical status."""
    q.instant(now);q.require(task in g["nodes"],"unknown task")
    n=g["nodes"][task]
    q.require(n["status"]!="running","coordinate with active claim owner, never overwrite a live lease")
    for key in ("receipt_id","scope","evidence_url","result"):
        q.require(isinstance(receipt.get(key),str) and receipt[key].strip(),"explicit scoped receipt field: "+key)
    q.require(receipt["evidence_url"].startswith("https://"),"receipt link must be an actual HTTPS URL")
    rows=n.setdefault("scoped_receipts",[])
    if any(r["receipt_id"]==receipt["receipt_id"] for r in rows): return False
    rows.append(dict(receipt,observed_at=now))
    q.validate(g)
    return True

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root",default=".");p.add_argument("--expect-revision",type=int)
    p.add_argument("--now",default=None)
    s=p.add_subparsers(dest="op",required=True)
    s.add_parser("refresh")
    s.add_parser("next")
    r=s.add_parser("attach-receipt");r.add_argument("--task",required=True);r.add_argument("--receipt",required=True)
    c=s.add_parser("claim-next")
    c.add_argument("--worker",required=True);c.add_argument("--minutes",type=int,default=90)
    c.add_argument("--allow-parallel",action="store_true",help="only when actual API/compute capacity is confirmed")
    a=p.parse_args();path=Path(a.root)/"everyday-tasks/yang-mills/graph.json"
    g=q.validate(q.read(path));old=g["revision"]
    now=a.now or dt.datetime.now(dt.timezone.utc).isoformat()
    if a.op=="next": print(q.dump(order(g,now)));return
    if a.expect_revision!=old: raise SystemExit("stale/missing graph revision: reload")
    if a.op=="refresh": print(q.dump(persist(a.root,g,now)));return
    if a.op=="attach-receipt":
        if attach_receipt(g,a.task,q.read(a.receipt),now): q.save(a.root,g,old)
        print(q.dump({"task_id":a.task,"revision":g["revision"],"status":g["nodes"][a.task]["status"],"scoped_receipts":g["nodes"][a.task].get("scoped_receipts",[])}));return
    work,changed=next_claim(g,a.worker,now,a.minutes,a.allow_parallel)
    if changed:
        q.save(a.root,g,old)
        # q.save regenerates the master from the new revision. Use the actual dispatch time for explicit reproducibility.
        persist(a.root,g,now)
        work["graph_revision"]=g["revision"]
    print(q.dump(work))
if __name__=="__main__":main()
