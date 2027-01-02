# SPP-01 — survival-propensity projection
One coherent manual research batch extending the exact neutral-anchor parent PR #152, not a duplicate parent or an official upstream submission.
* Manuscript and PDF: conditional analytic probability reductions and a sharp synthetic obstruction.
* `lean/Propensity.lean`: standalone exact integer-count candidate for part of R02.H01; UNCHECKED.
* `experiments/check.py`: exact synthetic regression, not physical sampling.
* `VERIFICATION_MATRIX.md`: per-obligation scope.
* `evidence/regression.json`: replayed actual output.
* `PUBLICATION_RECEIPTS.md`: actual status, not fabricated receipts.

Reproduce from this directory: `python3 experiments/check.py`. With a trusted isolated core Lean 4.19.0 runner, run `lean +leanprover/lean4:v4.19.0 lean/Propensity.lean` and independently inspect actual axiom output. Do not promote a proof until exact source and statement are verified. Physical hypotheses remain open.
