"""Neutral-cap research packet completeness gate; not proof or remote review approval."""
import hashlib
import json
import re
import sys
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_json(root, name):
    return json.loads((root / name).read_text())


def validate(root):
    m = read_json(root, "MANIFEST.json")
    lemma = m["lemma_id"]
    papers = [m["parent_paper"], *(c["paper"] for c in m["components"])]
    for p in papers:
        for kind in ("source", "pdf"):
            a = p[kind]
            require(sha(root / a["path"]) == a["sha256"], f"paper {kind} hash mismatch: {p['id']}")
        s = (root / p["source"]["path"]).read_text()
        for heading in ("Abstract", "Background and literature", "Research questions", "References", "Verification", "Limitations", "Future objectives"):
            require(re.search(r"^# " + heading + r"$", s, re.M), f"missing {heading}: {p['id']}")
        q = s.split("# Research questions", 1)[1].split("\n# ", 1)[0]
        require(len(re.findall(r"^\d+\.\s+\S", q, re.M)) >= 2, f"missing numbered questions: {p['id']}")
        require((root / p["pdf"]["path"]).read_bytes().startswith(b"%PDF-"), f"not PDF: {p['id']}")
    e = read_json(root, "evidence/quadrature-rerun.json")
    require(e["checked_source"]["path"] == "experiments/check.py" and sha(root / e["checked_source"]["path"]) == e["checked_source"]["sha256"], "quadrature source provenance")
    require(e["started_at_utc"] and e["finished_at_utc"] >= e["started_at_utc"] and e["command"] == ["python", "experiments/check.py"], "quadrature command/time")
    require(all(e["environment"].get(k) for k in ("python", "scipy", "numpy")), "missing dependency version")
    require(e["exit_code"] == 0 and e["result"]["passed"] is True and e["result"]["checks"] == 218, "quadrature failed")
    require(e["original_execution_provenance"] and e["scope"].startswith("New reproducibility run"), "historical provenance distinction")
    for name in ("evidence/check.json", "evidence/quadrature-rerun.stdout.json", "evidence/quadrature-rerun.stderr.txt"):
        require(sha(root / name) == e["artifacts"].get(name), f"missing or mismatched artifact {name}")
    require(read_json(root, "evidence/check.json") == read_json(root, "evidence/quadrature-rerun.stdout.json") == e["result"], "quadrature aggregate mismatch")
    require(sha(root / m["evidence"]["path"]) == m["evidence"]["sha256"], "manifest evidence hash")
    comps = {c["id"]: c for c in m["components"]}
    h = comps[lemma + ".R01.H01"]
    require(lemma + ".R01" in h["depends_on"], "R01 common-cap dependency missing")
    predecessor = "W6-D1.R3.H13T-I-LOCAL-OCCUPATION.R02.H01"
    pdeps = h["external_dependencies"]
    require(any(x["id"] == predecessor and x["head"] == "944a56b021ce7c7811638a52d70febfa2610bebb" and x["pr"].endswith("/pull/146") for x in pdeps), "pinned neutral occupation predecessor missing")
    require(set(m["publication_receipts"]) == {"receipts/parent.json", "receipts/r01.json", "receipts/r01.h01.json"}, "individual receipt inventory")
    by_paper = {p["id"]: p for p in papers}
    for file in m["publication_receipts"]:
        r = read_json(root, file)
        p = by_paper.pop(r["paper_id"])
        require(r["paper"]["source_sha256"] == p["source"]["sha256"] and r["paper"]["pdf_sha256"] == p["pdf"]["sha256"], "receipt paper checksum mismatch")
        require(re.fullmatch(r"[0-9a-f]{40}", r["source_commit"]), "receipt missing source pin")
        require(r["source_commit"] in r["paper"]["source"] and r["source_commit"] in r["paper"]["pdf"], "receipt URLs not source-pinned")
        require(r["publication"]["status"] == "not submitted" and r["publication"]["doi"] is None, "unexpected official publication claim")
        require(r["review_status"] and r["blockers"] and r["verification"]["execution_receipt"], "receipt missing status/evidence/blocker")
    require(not by_paper, "missing per-paper receipt")
    mapping = {c["id"]: c for c in m["integrated_component_prs"]}
    for key, number in ((lemma + ".R01", 147), (lemma + ".R01.H01", 148)):
        c = mapping[key]
        require(c["pr"].endswith(f"/pull/{number}") and re.fullmatch(r"[0-9a-f]{40}", c["head"]), "component PR/head mapping absent")
    # The local staging layout uses indexes/; on the actual repo walk to its root.
    repo = root / "indexes"
    if not (repo / "registers/LEMMA_CATALOG.json").exists():
        repo = next((p for p in root.parents if (p / "registers/LEMMA_CATALOG.json").is_file()), None)
    require(repo is not None, "repository catalog not available")
    catalog = read_json(repo, "registers/LEMMA_CATALOG.json")
    topic = read_json(repo, "research/YM-THEORY-01/CATALOG.json")
    registered = {r["id"]: r for r in catalog["papers"]}
    active = {r["id"]: r for a in topic["areas"] for q in a["lemmas"] for r in q.get("extensions", [])}
    pr_index = (repo / "PR_INDEX.md").read_text()
    for r in (lemma, lemma + ".R01", lemma + ".R01.H01"):
        require(r in registered and r in active and r in pr_index, f"missing research registration: {r}")
        require(registered[r].get("receipt") and active[r].get("receipt"), f"missing catalog receipt: {r}")
    require(predecessor in registered[lemma + ".R01.H01"]["dependencies"], "catalog predecessor missing")
    parent = read_json(root, "receipts/parent.json")
    require(parent["component_prs"] == m["integrated_component_prs"], "parent review mapping mismatch")
    for line in (root / "SHA256SUMS").read_text().splitlines():
        digest, name = line.split("  ", 1)
        require(sha(root / name) == digest, f"packet checksum mismatch {name}")
    expected = {str(p.relative_to(root)) for p in root.rglob("*") if p.is_file() and p.name != "SHA256SUMS" and "__pycache__" not in p.parts}
    listed = {line.split("  ", 1)[1].removeprefix("./") for line in (root / "SHA256SUMS").read_text().splitlines()}
    # The caller may have local working index copies outside the packet.
    expected = {p for p in expected if not p.startswith("indexes/")}
    require(listed == expected, "packet checksum inventory mismatch")
    return "PASS: paper sections, source/PDF hashes, exact rerun provenance, dependency pins, per-paper receipts, integration mappings, packet checksums; no proof/remote review verdict"


if __name__ == "__main__":
    print(validate(Path(__file__).resolve().parents[1]))
