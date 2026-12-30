# Verification matrix — R1 component scope
- H1 (R1): conditional finite temporal Haar projection, derived in companion/block-averaging.md; exact H13T dependency at a48bed67a810ac62bc3e7af4a0d0f06347f5e005.
- H2 (R1): deterministic disjoint fixed-start score orthogonality, common endpoint projection and harmonic variance bound; same artifact; exact rational synthetic checks as separately recorded.
- H3 (R1): projected variance is not an upper bound on unprojected variance; same artifact.
- H4, H5, H6 (R2): PENDING DEPENDENCY; R2 companion and proof artifact are not included at this R1 component head. The synthetic test contains examples of downstream estimates but does not establish them as analytic results here. Review in PR #94 and integrate only with #95.
- Scalar Lean candidate file formal/BlockBudget.lean, unexecuted, no kernel/axiom verdict. No full Haar/Markov theorem formalized.
- Physical running-coupling and fine filtration: OPEN.
