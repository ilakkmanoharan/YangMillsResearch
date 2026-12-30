# H13T-C precise verification matrix

# R1 verification matrix
- W6-D1.R3.H13T-C.R1.H1: central identity/center seam spatial endpoints produce the normalized signed S³ integral. Dependency: finite transfer [H13T #92](https://github.com/ilakkmanoharan/YangMillsResearch/pull/92). Analytic only; full Lean theorem not formalized; kernel/axioms unknown.
- W6-D1.R3.H13T-C.R1.H2: maxima E and E−AL(1−cos(pi/L)); L≥3, rectangular torus with A longitudinal cycles. Depends on R1.H1 and antiperiodic shift spectral decomposition; explicit equality state. Analytic only; full Lean theorem not formalized; kernel/axioms unknown.
- Exact analytic source companion/twist-energy.md SHA256 1c6bea55eaa731a14eb0250f7b10172c3d8435fb80d011eeb877f9120e034c1f; PDF sha256 76503918db671c1fc97d13fd67b8dbe0ff8e3838f3d6cd6e01a9da250d3f4935; experiment script 717a811882717643568f449e4eabc486b4115ca908b29aff6dbffd874d5bb3c3, observed record 070a7f5a55ee9d95a73f178751551f5aff6126171fefcccd2ccef931ea977775.
- Test record: 48 shift eigenvalue and 5 explicit equality configurations, plus separate numeric rotation/ball consistency checks; no Gibbs sampling. Exact commit pinned by PR/registration, no kernel verdict, no approved axiom audit.

# R2 verification matrix
- W6-D1.R3.H13T-C.R2.H1: 0≤log(Z+/Z−)≤beta Delta for beta≥0 at the central endpoints; depends R1.H1, coordinate power series and product-Haar spread. Analytic only; full Lean theorem not formalized; kernel/axioms unknown.
- W6-D1.R3.H13T-C.R2.H2: explicit Haar ball lower bracket and fixed-volume slope Delta; depends R1.H2 and R2.H1. Analytic only; full Lean theorem not formalized; kernel/axioms unknown.
- W6-D1.R3.H13T-C.R2.H3: single-step row log essential range ≥ 2D_beta, fixed-volume unbounded as beta increases; depends R2.H1–H2, positive ground-state continuity and invariance in #92. Full theorem unformalized. Scalar candidate WilsonEndpoint.reciprocal_log_gap in formal/EndpointLog.lean, sha256 04a560e8b41ffc272c82f330ea5bdd7ff6693750f589945c9b3406e937998427, NOT RUN, axioms unobserved.
- Exact analytic source companion/row-oscillation.md SHA256 4ed44a45c8351311c7b087dbc22c58c0a4a43d5abf7d31536262ae684ce80162; PDF sha256 d55ea491c10bb60b7d50cac3004b74a7e535d7fd9b76fbb9f17ca19207bf4aef. Test 100 rotation identities/5 ball scalar checks; numerical not physical data or proof. Exact commit pinned by component/registration. No joint physical limit or generalized local conditional conclusion.
