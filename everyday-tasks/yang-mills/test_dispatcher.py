import copy, importlib.util, pathlib, tempfile, unittest
spec=importlib.util.spec_from_file_location("ym_dispatch",pathlib.Path(__file__).with_name("dispatcher.py"))
d=importlib.util.module_from_spec(spec);spec.loader.exec_module(d)
q=d.q;T="2026-12-29T22:00:00-06:00";D="2026-12-29"
def c(key,p,dep=None):
    return dict(key=key,title=key,area="W6-D1",theory="test",objective="test",priority=p,priority_reason="test",sources=["https://example.invalid/evidence"],dependency_keys=dep or [])
def graph():
    g=q.empty();q.plan(g,dict(observed_at=T,repositories={r:dict(head_sha="a"*40,coverage="fixture") for r in q.REPOS},candidates=[c("a",100),c("b",99),c("c",98,["a"])],shortfall_reason="test"),D);return g
class Dispatch(unittest.TestCase):
    def test_first(self):
        g=graph();m=d.order(g,T);self.assertEqual(m["next_task_id"],"task1");self.assertEqual([n["id"] for n in m["eligible_order"]],["task1","task2"])
    def test_claim(self):
        g=graph();w,changed=d.next_claim(g,"u",T,90);self.assertTrue(changed);self.assertEqual(w["task_id"],"task1");self.assertEqual(w["action"],"start_research");self.assertEqual(g["nodes"]["task1"]["status"],"running")
    def test_sequential(self):
        g=graph();d.next_claim(g,"u",T,90);w,changed=d.next_claim(g,"v",T,90);self.assertFalse(changed);self.assertEqual(w["action"],"wait_or_reconcile")
    def test_parallel_limit(self):
        g=graph();d.next_claim(g,"u",T,90);w,changed=d.next_claim(g,"v",T,90,True);self.assertTrue(changed);self.assertEqual(w["task_id"],"task2");self.assertFalse(d.next_claim(g,"w",T,90,True)[1])
    def test_resume(self):
        g=graph();d.next_claim(g,"u",T,90);w,changed=d.next_claim(g,"u",T,90);self.assertFalse(changed);self.assertEqual(w["action"],"resume_research")
    def test_expired(self):
        g=graph();d.next_claim(g,"u",T,1);w,changed=d.next_claim(g,"v","2026-12-29T22:02:00-06:00",90,True);self.assertFalse(changed);self.assertEqual(w["master"]["expired_ids"],["task1"])
    def test_advance(self):
        g=graph();d.next_claim(g,"u",T,90);q.record(g,"task1","u",T,dict(date=D,status="blocked",theory_note="open",result="actual blocker",evidence=["fixture"],blocker="fixture",next_objectives=[]));self.assertEqual(d.order(g,T)["next_task_id"],"task2")
    def test_priority_children(self):
        g=graph();d.next_claim(g,"u",T,90);q.record(g,"task1","u",T,dict(date=D,status="waiting_children",theory_note="conditional",result="fixture",evidence=["fixture"],next_objectives=[c("child",100)]));self.assertEqual(d.order(g,T)["next_task_id"],"task1.1")
    def test_attach_no_promotion_and_dedup(self):
        g=graph();r=dict(receipt_id="1",scope="scoped scalar",evidence_url="https://example.invalid/a",result="fixture")
        self.assertTrue(d.attach_receipt(g,"task1",r,T));self.assertEqual(g["nodes"]["task1"]["status"],"ready")
        self.assertFalse(d.attach_receipt(g,"task1",r,T));self.assertEqual(len(g["nodes"]["task1"]["scoped_receipts"]),1)
        d.next_claim(g,"u",T,90)
        with self.assertRaises(ValueError):d.attach_receipt(g,"task1",r,T)
    def test_master_markers_and_readback(self):
        g=graph()
        with tempfile.TemporaryDirectory() as root:
            q.save(root,g,0);p=pathlib.Path(root)/"everyday-tasks/yang-mills"
            self.assertEqual(q.read(p/"MASTER_TASKS.json")["revision"],1)
            self.assertIn("NEXT_TASK_ID: task1",(p/"MASTER_TASKS.md").read_text())
            self.assertIn("The next highest-priority eligible task is task1.",(p/"MASTER_TASKS.md").read_text())
if __name__=="__main__":unittest.main()
