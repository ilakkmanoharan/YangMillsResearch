"""Mutation regressions for the five original Codex P1 findings."""
import copy
import json
import shutil
import tempfile
import unittest
from pathlib import Path
from validate_packet import validate, sha

ROOT = Path(__file__).resolve().parents[1]


class PacketTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name) / "packet"
        shutil.copytree(ROOT, self.root, ignore=shutil.ignore_patterns("__pycache__"))

    def tearDown(self):
        self.temp.cleanup()

    def mutate(self, file, fn):
        p = self.root / file
        j = json.loads(p.read_text())
        fn(j)
        p.write_text(json.dumps(j))
        return p

    def test_complete_packet(self):
        self.assertTrue(validate(self.root).startswith("PASS"))

    def test_missing_execution_source(self):
        self.mutate("evidence/quadrature-rerun.json", lambda j: j["checked_source"].update(sha256="0"*64))
        with self.assertRaisesRegex(ValueError, "source provenance"):
            validate(self.root)

    def test_missing_execution_artifact(self):
        (self.root / "evidence/quadrature-rerun.stdout.json").write_text("{}")
        with self.assertRaisesRegex(ValueError, "artifact"):
            validate(self.root)

    def test_missing_standalone_sections(self):
        p = self.root / "papers/r01.h01.md"
        p.write_text(p.read_text().replace("# Research questions", "# Objective"))
        self.mutate("MANIFEST.json", lambda j: j["components"][1]["paper"]["source"].update(sha256=sha(p)))
        with self.assertRaisesRegex(ValueError, "missing Research questions"):
            validate(self.root)

    def test_empty_dependencies(self):
        self.mutate("MANIFEST.json", lambda j: j["components"][1].update(depends_on=[]))
        with self.assertRaisesRegex(ValueError, "R01 common-cap dependency"):
            validate(self.root)

    def test_missing_pinned_predecessor(self):
        self.mutate("MANIFEST.json", lambda j: j["components"][1].update(external_dependencies=[]))
        with self.assertRaisesRegex(ValueError, "pinned neutral occupation"):
            validate(self.root)

    def test_missing_per_paper_receipt(self):
        self.mutate("MANIFEST.json", lambda j: j.update(publication_receipts=[]))
        with self.assertRaisesRegex(ValueError, "individual receipt"):
            validate(self.root)

    def test_missing_component_registration(self):
        self.mutate("indexes/registers/LEMMA_CATALOG.json", lambda j: j.update(papers=[p for p in j["papers"] if p["id"] != "W6-D1.R3.H13T-I-NEUTRAL-CAP.R01"]))
        with self.assertRaisesRegex(ValueError, "missing research registration"):
            validate(self.root)

    def test_missing_review_mappings(self):
        self.mutate("MANIFEST.json", lambda j: j["integrated_component_prs"][0].update(head=""))
        with self.assertRaisesRegex(ValueError, "component PR/head"):
            validate(self.root)

if __name__ == "__main__":
    unittest.main(verbosity=2)
