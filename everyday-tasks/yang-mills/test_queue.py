import copy, importlib.util, pathlib, tempfile, unittest
spec=importlib.util.spec_from_file_location("ymq",pathlib.Path(__file__).with_name("queue.py"))
q=importlib.util.module_from_spec(spec);spec.loader.exec_module(q)
T="2026-12-29T21:00:00-06:00";D="2026-12-29"
def candidate(k,p=90,dep=None):
    return dict(key=k,title=k,area="W6-D1",theory="conditional",objective="test",priority=p,
                priority_reason="test priority",sources=["https://example.invalid/evidence"],dependency_keys=dep or [])
def observation(cs):
    return dict(observed_at=T,repositories={r:dict(head_sha="a"*40,coverage="observed") for r in q.REPOS},
                candidates=cs,shortfall_reason="test fixture")
def graph():
    g=q.empty();q.plan(g,observation([candidate("a",100),candidate("b",99),candidate("c",98,["a"])]),D);return g
def update(children=(),status="waiting_children"):
    return dict(date=D,status=status,theory_note="conditional",result="observed analytic work",evidence=["test"],
                next_objectives=list(children))
class Queue(unittest.TestCase):
    def test_rank_dependencies(self):
        self.assertEqual([x["id"] for x in q.ranked(graph())],["task1","task2"])
    def test_highest_only(self):
        with self.assertRaises(ValueError):q.claim(graph(),"task2","a",T,90)
    def test_two_max(self):
        g=graph();q.claim(g,"task1","a",T,90);q.claim(g,"task2","b",T,90)
        with self.assertRaises(ValueError):q.claim(g,"task3","c",T,90)
    def test_wrong_owner(self):
        g=graph();q.claim(g,"task1","a",T,90)
        with self.assertRaises(ValueError):q.record(g,"task1","b",T,update([candidate("a1")]))
    def test_recursion(self):
        g=graph();q.claim(g,"task1","a",T,90);q.record(g,"task1","a",T,update([candidate("a1",100),candidate("a2",98)]))
        self.assertEqual(g["nodes"]["task1"]["children"],["task1.1","task1.2"])
        q.claim(g,"task1.1","b",T,90);q.record(g,"task1.1","b",T,update([candidate("a11",100)]))
        self.assertEqual(g["nodes"]["task1.1"]["children"],["task1.1.1"]);q.validate(g)
    def test_dedup_across_day(self):
        g=graph();q.plan(g,observation([candidate("a",91)]),"2026-12-30")
        self.assertEqual(len(g["nodes"]),3);self.assertEqual(g["nodes"]["task1"]["priority"],91)
    def test_dedup_child(self):
        g=graph();q.claim(g,"task1","a",T,90);q.record(g,"task1","a",T,update([candidate("b")],"ready"))
        self.assertEqual(g["nodes"]["task1"]["related"],["task2"]);self.assertEqual(len(g["nodes"]),3)
    def test_same_day_immutable(self):
        with self.assertRaises(ValueError):q.plan(graph(),observation([candidate("a")]),D)
    def test_cycle(self):
        g=graph();g["nodes"]["task1"]["depends_on"]=["task3"]
        with self.assertRaises(ValueError):q.validate(g)
    def test_expired_claim_requires_reconciliation(self):
        g=graph();q.claim(g,"task1","a",T,1)
        with self.assertRaises(ValueError):q.claim(g,"task2","b","2026-12-29T21:02:00-06:00",90)
        q.reopen(g,"task1","2026-12-29T21:02:00-06:00","checked all external effects","actual receipts",True)
        self.assertEqual(q.ranked(g)[0]["id"],"task1")
    def test_no_false_verified(self):
        g=graph();q.claim(g,"task1","a",T,90)
        with self.assertRaises(ValueError):q.record(g,"task1","a",T,update([],"verified"))
    def test_integration_needs_all_receipts(self):
        with self.assertRaises(ValueError):q.integration_gate({"integration_pr":"x","paper":"y"})
    def test_exact_receipts_gate(self):
        g=graph();q.claim(g,"task1","a",T,90);u=update([],"verified")
        u["verification"]=dict(verdict="pass",statement_match=True,axiom_audit_pass=True,no_sorry_admit=True,
             head_sha="a"*40,checker_receipt="fixture",declarations=["test"],toolchain="fixture")
        q.record(g,"task1","a",T,u);self.assertEqual(g["nodes"]["task1"]["status"],"verified")
        self.assertIn("task3",[n["id"] for n in q.ranked(g)])
    def test_write_once_reload(self):
        g=graph()
        with tempfile.TemporaryDirectory() as tmp:
            q.save(tmp,g,0);g=q.read(pathlib.Path(tmp)/"everyday-tasks/yang-mills/graph.json")
            p=pathlib.Path(tmp)/"everyday-tasks/2026-12-29/TASKS.md";original=p.read_bytes()
            q.claim(g,"task1","a",T,90);q.save(tmp,g,1);self.assertEqual(original,p.read_bytes())
    def test_shortfall_required(self):
        o=observation([]);o.pop("shortfall_reason")
        with self.assertRaises(ValueError):q.plan(q.empty(),o,D)
    def test_three_repos(self):
        o=observation([]);o["repositories"].pop(q.REPOS[-1])
        with self.assertRaises(ValueError):q.plan(q.empty(),o,D)
if __name__=="__main__":unittest.main()
