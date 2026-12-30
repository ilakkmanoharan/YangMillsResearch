# task1.1.1 — Joint-volume free energy of the central-boundary temporal spin twist

Area: W6-D1

Priority: 98/100 — Directly tests whether the actual extreme row log-range is viable along running cutoffs.

Status: **waiting_children** | First seen: 2026-12-29

Parent: task1.1

Dependencies: none

Scheduled: {'at': '2026-12-30T05:07:21Z', 'kind': 'awaiting prerequisites'}

## Theory

Finite central-boundary spin model yields exact energy defect and D_beta<=beta Delta; elementary lower bound loses N log p(delta), nonuniform in physical scaling.

## Decisive objective

Find a rigorous comparison of periodic and antiperiodic O(4) temporal spin partition functions along joint L,beta scaling (or prove an obstruction). Distinguish fixed-volume Laplace limit from physical running coupling.

## Evidence sources

- https://github.com/ilakkmanoharan/YangMillsResearch/pull/101

- https://github.com/ilakkmanoharan/YangMillsResearch/blob/23bd11d3273d3aa164cc2d58efa62e78361142b2/theory/YM-THEORY-01/research-areas/02-charged-sector/lemmas/W6-D1/extension-R3-H13T-C/companion/row-oscillation.md

## Work checkpoints

### 2026-12-30T05:07:21Z — waiting_children

Substantive joint-volume finite Wilson result: nonnegative spin-bond expansion shares exact good-subgraph mass under seam sign; uniform endpoint ratio a<=Z_s/Z_1<=1/a, a=1-epsilon. At rho=(2d-1)(1-exp(-2beta))<1, epsilon<=2dN/(2d-1)*rho^L/(1-rho); all finite beta epsilon<=[1-exp(-2beta A)]^L. Thus strong-coupling growing cubes and increasing-beta thin tori with L exp(-2beta A)->infinity screen; pointwise bound propagates to all integer time blocks; E_Q r^{-1}-1<=epsilon^2/(1-epsilon). Actual exact scoped Lean audit PASS, both scalar helpers only (not full graph/Haar/semigroup). Python exact Q8 12 trials/34816 state assignments/224 subsets, 4 graph trials/262232 subsets, 620 chord checks passed. Reviewed rendered 3+2+2 PDF pages; canonical 28/28 blobs, private source and backup 29/29 including provenance; public lemmalib scoped exact 6/6 and passive 6/6. No official exact target; prior BSD rejection open, no duplicate.

General fixed U,V temporal edge term f in [-1,1] transforms by vertex-center signs. Positive expansion of exp(beta(1+t f)) admits identical W_t(B) on every good graph (sign coboundary). Conditional active edges dominated by product p. Odd winding requires length >=L and every longitudinal cut; combine cycle and cut bounds. No product assumption about unconditional spins, no uniform spacetime measure assumption. Positive invariant stationary transfer cancellation gives ratio and semigroup last-step comparison, not fine history. Finite actual analytic proof, physical weak-coupling cubic case not solved.

Evidence: ['https://github.com/ilakkmanoharan/YangMillsResearch/pull/105', 'https://github.com/ilakkmanoharan/YangMillsResearch/pull/103', 'https://github.com/ilakkmanoharan/YangMillsResearch/pull/104', 'https://github.com/ilakkmanoharan/YangMillsResearch/blob/021c5e10edf4b7bf64bd1a6837d0387d6ea0c62b/theory/YM-THEORY-01/research-areas/02-charged-sector/lemmas/W6-D1/extension-R3-H13T-D/pdf/manuscript.pdf', 'https://github.com/ilakkmanoharan/YangMillsResearch/blob/021c5e10edf4b7bf64bd1a6837d0387d6ea0c62b/theory/YM-THEORY-01/research-areas/02-charged-sector/lemmas/W6-D1/extension-R3-H13T-D/MANIFEST.json', 'https://github.com/ilakkmanoharan/YangMillsResearch/actions/runs/52681769819/job/163037311919', 'https://github.com/ilakkmanoharan/lemmalib/pull/114']

Scope: Strong-coupling cubic and thin-torus joint regimes, arbitrary fixed endpoints and all finite integer time blocks. Physical increasing-beta cubic, actual fine filtration, full theorem formalization, independent scientific review, all merge gates and external eligibility OPEN. Two scalar helper proof declarations exact checked.

Next: task1.1.1.1, task1.1.1.2, task1.1.1.3, task3

## Next decisive mathematical objectives

task1.1.1.1, task1.1.1.2, task1.1.1.3

Related existing objectives: task3

## Batch PR, paper, checker and routing evidence

    {
      "batch": {
        "component_prs": [
          "https://github.com/ilakkmanoharan/YangMillsResearch/pull/103",
          "https://github.com/ilakkmanoharan/YangMillsResearch/pull/104"
        ],
        "head": "021c5e10edf4b7bf64bd1a6837d0387d6ea0c62b",
        "integration_pr": "https://github.com/ilakkmanoharan/YangMillsResearch/pull/105",
        "paper": "https://github.com/ilakkmanoharan/YangMillsResearch/blob/021c5e10edf4b7bf64bd1a6837d0387d6ea0c62b/theory/YM-THEORY-01/research-areas/02-charged-sector/lemmas/W6-D1/extension-R3-H13T-D/pdf/manuscript.pdf",
        "reciprocal_pr_links_verified": true,
        "research_id": "W6-D1.R3.H13T-D",
        "routing_blockers": "Full public Lab and other chronological archives lack observed H13T-A/B/C open predecessors; do not merge out of order. Existing broad central register update previously rejected; distinct packet registration and queue projection only until appropriate approved catalog update. No actual official delivery or venue receipt.",
        "scoped_public_archive": {
          "branch": "archive/w6-d1-h13td-scoped-20261229",
          "head": "7e33eb69ab2628652b35fd29efcf5b5c51aa5567",
          "link": "https://github.com/ilakkmanoharan/lemmalib/pull/114",
          "matched": 6,
          "pr": 114,
          "repo": "ilakkmanoharan/lemmalib"
        }
      },
      "verification": {
        "axiom_audit_pass": true,
        "axioms": [
          "propext",
          "Classical.choice",
          "Quot.sound"
        ],
        "checker_receipt": "https://github.com/ilakkmanoharan/YangMillsResearch/actions/runs/52681769819/job/163037311919",
        "declarations": [
          "WilsonWinding.shared_mass_ratio",
          "WilsonWinding.inverse_chord"
        ],
        "full_statement": "unformalized",
        "no_sorry_admit": true,
        "scalar_statement_match": true,
        "source_blob": "4575161204a363df6c7fc432a402563670e1b7ec",
        "source_sha256": "54b9cf2d319ae56b7652d71636dbc987914eb1be1056907933944a005c9278c9",
        "statement_match": false,
        "toolchain": "leanprover/lean4:v4.19.0; Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b",
        "verdict": "pass-scoped-only"
      }
    }

## Subsequent scoped evidence (does not promote task status)

    [
      {
        "article": "https://sci-layer.vercel.app/articles/ym-w6-d1-r3-h13t-d-winding-bond-screening",
        "evidence_url": "https://github.com/ilakkmanoharan/YangMillsResearch/blob/ca7c249a9c5a10e64e8a621daf2927198c11e411/registers/publication-receipts/2026-12-29-W6-H13T-D-E-SciLayer.json",
        "observed_at": "2026-12-30T05:42:04.528391+00:00",
        "paper": "https://sci-layer.vercel.app/papers/ym-w6-d1-r3-h13t-d-winding-bond-screening/Research_Paper.pdf",
        "publication_commit": "84d87a44de53e812b678675155d363ecc4999bbe",
        "receipt_id": "SciLayer-84d87a44de53e812b678675155d363ecc4999bbe-W6-D1.R3.H13T-D",
        "result": "Vercel deployment success, live article page and exact PDF Git blob verified for W6-D1.R3.H13T-D. No Zenodo/alphaXiv/official receipt.",
        "scope": "Live published preprint; finite analytic result and scoped Lean support only, independent review and full continuum theorem not established."
      }
    ]
