# Verification matrix — integrated R1/R2 scope, conditional finite analytic only
- H1 (R1): exact finite temporal Haar projection; assumptions inherited from H13T a48bed67a810ac62bc3e7af4a0d0f06347f5e005; proof companion/block-averaging.md.
- H2 (R1): fixed-start conditional orthogonality, common endpoint projection, disjoint weighted bound; same companion, H1 dependency. Synthetic rational row projection, mixed moments and weight checks.
- H3 (R1): projected variance does not upper-bound raw variance; same companion.
- H4 (R2): finite Wilson temporal weight and reversible minorization bounds; proof companion/wilson-budget.md, dependency R1.H1–H3. Synthetic finite matrix check, not SU(2) sampling or continuum estimate.
- H5 (R2): exact coarse conditional inverse-moment implication for 0 < p <= 1; same R2 companion, H4 dependency; p=1 synthetic check.
- H6 (R2): exact abstract two-state obstruction; same companion, rational regression. Not a Wilson counterexample.
- Named Lean helpers in formal/BlockBudget.lean: scoped scalar candidates ONLY, unexecuted, no kernel/axiom verdict. See evidence/CHECKER_STATUS.md for precise scope.
- Actual physical running-coupling, raw-score variance and prescribed fine filtration: OPEN.
