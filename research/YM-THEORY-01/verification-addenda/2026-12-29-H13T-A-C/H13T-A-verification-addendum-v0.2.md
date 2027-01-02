# W6-D1.R3.H13T-A — scoped verification addendum v0.2

**Finite temporal-block likelihood estimates** · December 29, 2026 Central

Research direction: Ilakkuvaselvi Manoharan. Substantial AI assistance. Independent scientific review has not been recorded. This addendum accompanies the original paper, not a separate preprint or new theorem registration.

- Parent/components: #93/#94/#95
- Original paper (preserved): https://github.com/ilakkmanoharan/YangMillsResearch/blob/1c1326ac7609de862a168b519f5aa7e5a01b4aab/theory/YM-THEORY-01/research-areas/02-charged-sector/lemmas/W6-D1/extension-R3-H13T-A/pdf/manuscript.pdf
- Actual public standard-runner [joint audit](https://github.com/ilakkmanoharan/YangMillsResearch/actions/runs/52679620267), [job](https://github.com/ilakkmanoharan/YangMillsResearch/actions/runs/52679620267/job/163030280526), success. Exact source checked and SHA256 matched: d6e4e1d6dbd6b988cbf513eeb126687464e995e6523bac8888140280683c0b6e.
- Lean 4.19.0; Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b. Allowed axiom set per actual log: propext, Classical.choice, Quot.sound; no sorryAx; the workflow checked exact allowed declarations and actual exit.

## Accepted scoped declarations

H13TA.equalBlockBudget: for real u,v,n, n>0 and n*u≤v imply u≤v/n.

H13TA.coarseBudgetScalar: for real x,y, x>0 and x≤y imply Real.log x≤Real.log y.

## Limits

Full conditional transfer, temporal disjoint-block orthogonality, actual Wilson row and physical cutoff estimates remain unformalized or open; the two verified scalar statements are not a proof of those hypotheses.

The audit neither proves the continuum Yang–Mills mass gap nor establishes an official submission, publication receipt or independent peer review. No new paper DOI created for the addendum.
