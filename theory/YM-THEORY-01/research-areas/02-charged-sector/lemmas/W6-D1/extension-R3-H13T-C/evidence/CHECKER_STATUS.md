# Exact checker status — H13T-C
Observed 2026-12-30 03:42 UTC (Dec 29 CT).
* The analytic R1.H1, R1.H2, R2.H1–H3 statements and proofs are reviewable in the parent and companion manuscripts. The full mathematical declarations are not yet formalized.
* `formal/EndpointLog.lean` contains only the scoped candidate `WilsonEndpoint.reciprocal_log_gap`. No sorry/admit or new axiom in this source by text inspection; no claim about dependency axioms or whether Lean accepts it.
* Pin: Lean `leanprover/lean4:v4.19.0`; Mathlib commit `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Local trusted `lean` and `lake` executables absent; exact source not run. No paid/private CI dispatch.
* Reproduction on an authorized runner with the pinned dependencies available: `lake env lean formal/EndpointLog.lean`; capture actual exit and `#print axioms`. This is not a full R2.H3 check. Do not treat candidate source or checksum as a checker receipt.
* Numerical check: `python3 experiments/check.py` (Python 3, NumPy). Output `evidence/geometry-check.json`: 48 eigenvalue cases, 5 explicit state/cycle checks, 100 randomized deterministic geometry/rotation identities, 5 Haar-ball scalar tests, seed 20261229. No Gibbs sampling or partition integral evaluation.
* Official external delivery: no exact registered target demonstrated; no kernel acceptance or approved axiom evidence for this theorem. No submission made.
