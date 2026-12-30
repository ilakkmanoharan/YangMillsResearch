# task2 — H13T-A exact Lean replay and scope repair

Area: W6-D1

Priority: 99/100 — Existing batch has candidate declarations and unresolved review/CI evidence; unblock proof integrity before claiming acceptance.

Status: **verified** | First seen: 2026-12-29

Parent: root

Dependencies: none

Scheduled: {'at': '2026-12-29T22:42:18-06:00', 'kind': 'checkpoint recorded'}

## Theory

BlockBudget.lean contains two scalar candidates, equalBlockBudget and coarseBudgetScalar, not the actual Wilson theorem. Current packet documents no executed checker.

## Decisive objective

Run pinned eligible no-cost Lean replay and #print axioms, repair genuine failures and reviews on exact #93–#95 heads; distinguish proof of scalar statements from finite transfer analysis.

## Evidence sources

- https://github.com/ilakkmanoharan/YangMillsResearch/pull/93

- https://github.com/ilakkmanoharan/YangMillsResearch/pull/94

- https://github.com/ilakkmanoharan/YangMillsResearch/pull/95

## Work checkpoints

### 2026-12-29T22:42:18-06:00 — verified

Completed task2's exact scoped Lean replay and scope repair: public standard-runner run 52679620267/job 163030280526 succeeded. Exact identical BlockBudget.lean source at #93/#94/#95 accepted two scalar declarations. Exact identical EndpointLog.lean at #100/#101 also accepted one scalar helper. Actual log confirms Lean 4.19.0, Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b, SHA256 checks, and only propext, Classical.choice, Quot.sound. All six research PR descriptions updated without modifying exact heads; evidence/catalog review PR #102 and two v0.2 paper verification addenda committed. Full finite transfer and Haar theorem formalization remains separate and open; predecessor/review/official eligibility not satisfied by this audit.

Exact task2 concern is the scoped replay of H13TA.equalBlockBudget and H13TA.coarseBudgetScalar (real divisor inequality and logarithm monotonicity). The two helpers were not treated as formalization of H13T-A.R1.H1–H3 or R2.H4–H6. C reciprocal identity is separately recorded as support for task1.1. No fabricated external receipt.

Evidence: ['https://github.com/ilakkmanoharan/YangMillsResearch/actions/runs/52679620267', 'https://github.com/ilakkmanoharan/YangMillsResearch/actions/runs/52679620267/job/163030280526', 'https://github.com/ilakkmanoharan/YangMillsResearch/blob/5e13faa7f5dc774dae8497636ac689cc91f77cb6/registers/verification-receipts/2026-12-29-W6-H13T-A-C-kernel-audit.json', 'https://github.com/ilakkmanoharan/YangMillsResearch/pull/102', 'https://github.com/ilakkmanoharan/YangMillsResearch/blob/5e13faa7f5dc774dae8497636ac689cc91f77cb6/research/YM-THEORY-01/verification-addenda/2026-12-29-H13T-A-C/H13T-A-verification-addendum-v0.2.pdf', 'https://github.com/ilakkmanoharan/YangMillsResearch/blob/5e13faa7f5dc774dae8497636ac689cc91f77cb6/research/YM-THEORY-01/verification-addenda/2026-12-29-H13T-A-C/H13T-C-verification-addendum-v0.2.pdf']

Scope: Verified only exact scoped two H13T-A helper declarations and replay/scope repair; full Wilson statements unformalized/open. PR #102 is evidence-only, not new theorem.

Next: task2.1, task2.2

## Next decisive mathematical objectives

task2.1, task2.2

Related existing objectives: none

## Batch PR, paper, checker and routing evidence

    {
      "batch": {
        "existing_component_prs": [
          "https://github.com/ilakkmanoharan/YangMillsResearch/pull/93",
          "https://github.com/ilakkmanoharan/YangMillsResearch/pull/94"
        ],
        "existing_integration_pr": "https://github.com/ilakkmanoharan/YangMillsResearch/pull/95",
        "paper_addendum": "https://github.com/ilakkmanoharan/YangMillsResearch/blob/5e13faa7f5dc774dae8497636ac689cc91f77cb6/research/YM-THEORY-01/verification-addenda/2026-12-29-H13T-A-C/H13T-A-verification-addendum-v0.2.pdf",
        "status": "scoped helpers verified; all research PRs open, full formalization pending, external receipt not asserted",
        "verification_receipt_pr": "https://github.com/ilakkmanoharan/YangMillsResearch/pull/102"
      },
      "verification": {
        "axiom_audit_pass": true,
        "checker_receipt": "https://github.com/ilakkmanoharan/YangMillsResearch/actions/runs/52679620267/job/163030280526",
        "checker_scope": "task2 exact scalar replay only",
        "declarations": [
          "H13TA.equalBlockBudget",
          "H13TA.coarseBudgetScalar"
        ],
        "full_transfer_statement_match": false,
        "head_sha": "1c1326ac7609de862a168b519f5aa7e5a01b4aab",
        "no_sorry_admit": true,
        "statement_match": true,
        "toolchain": "leanprover/lean4:v4.19.0; mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b",
        "verdict": "pass"
      }
    }

## Subsequent scoped evidence (does not promote task status)

    [
      {
        "article": "https://sci-layer.vercel.app/articles/ym-w6-d1-r3-h13t-a-temporal-block-likelihood",
        "evidence_url": "https://github.com/ilakkmanoharan/YangMillsResearch/blob/c6f4d2a9e10f438b37822226ca0247f7fd02dc5e/registers/publication-receipts/2026-12-29-W6-H13T-A-C-SciLayer.json",
        "observed_at": "2026-12-29T22:50:23-06:00",
        "paper": "https://sci-layer.vercel.app/papers/ym-w6-d1-r3-h13t-a-temporal-block-likelihood/Research_Paper.pdf",
        "publication_commit": "8322fc7d2862da0117497fdd87857d7cb3b5d26f",
        "receipt_id": "SciLayer-8322fc7d2862da0117497fdd87857d7cb3b5d26f-W6-D1.R3.H13T-A",
        "result": "Production deployment success and exact live article page verified. Full physical W6 hypotheses remain open.",
        "scope": "SciLayer published preprint, original and addendum exact Git blob readback; not independent review/official theorem acceptance; Zenodo/alphaXiv no receipt.",
        "verification_addendum": "https://sci-layer.vercel.app/papers/ym-w6-d1-r3-h13t-a-temporal-block-likelihood/Verification_Addendum_v0.2.pdf"
      }
    ]
