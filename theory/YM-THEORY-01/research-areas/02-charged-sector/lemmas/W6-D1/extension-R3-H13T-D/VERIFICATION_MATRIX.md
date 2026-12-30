# Per-hypothesis verification and scope
Exact source/statement dependencies: R1 manuscript, R2 manuscript; pinned predecessor [#101](https://github.com/ilakkmanoharan/YangMillsResearch/pull/101) at 23bd11d3273d3aa164cc2d58efa62e78361142b2. All packet hashes in SHA256SUMS, actual checks in evidence/CHECKER_STATUS.md.
| ID | Exact analytical statement / dependency | Matching formal proof and scope | Verdict |
|---|---|---|---|
| R1.H1 | Good iff vertex signs solve edge coboundary; W_s(B)=W_1(B), product Haar sign invariance | Full graph/Haar theorem unformalized | finite analytic, review pending; no full axiom audit |
| R1.H2 | Given exact spin-bond measure, conditionally independent bonds with p_e<=1-exp(-2 beta); bad domination; common mass C implies a<=Z_s/Z_1<=1/a | WilsonWinding.shared_mass_ratio covers ONLY scalar implication (a*m<=c<=n and a*n<=c<=m, m,a>0) | scoped Lean pass; full statement analytically argued, unformalized |
| R2.H1 | Negative simple cycle length k>=L; product-bound <=2dN/(2d-1)*rho^L/(1-rho), rho<1 | No full Lean declaration | finite analytic; graph enumeration regression only |
| R2.H2 | Negative cycle crosses every cut; product bound [1-(1-p)^A]^L; R1 ratio | No full Lean declaration | finite analytic; graph enumeration regression only |
| R2.H3 | Exact last-step semigroup propagation, E r=1, inverse moments; order-one quadratic | WilsonWinding.inverse_chord covers ONLY pointwise 1/r<=a+1/a-r for 0<a<=r<=1/a | scoped Lean pass; transfer and integration analytically argued, unformalized |
| W6 physical weak-coupling cubic and fine-history | No actual bound established | Open | OPEN |
Both scoped declarations: SHA256 54b9cf2d319ae56b7652d71636dbc987914eb1be1056907933944a005c9278c9; Lean 4.19.0; pinned Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b; exact [job](https://github.com/ilakkmanoharan/YangMillsResearch/actions/runs/52681769819/job/163037311919) observed 04:49:51 UTC; propext, Classical.choice, Quot.sound only. Neither helper proves the full corresponding hypothesis.
