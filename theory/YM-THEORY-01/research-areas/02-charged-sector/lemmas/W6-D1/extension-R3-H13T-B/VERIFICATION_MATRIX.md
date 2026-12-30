# Per-hypothesis verification register

Immutable predecessor: public #95 at 1c1326ac7609de862a168b519f5aa7e5a01b4aab (open).

| ID | Dependencies and exact proof | Evidence | Lean scope/axioms | Next action |
|---|---|---|---|---|
| R1.H1 | companion/conditional-mgf.md, Taylor remainder + conditional mean/variance | Synthetic 448 floating MGF comparisons | No full declaration; unexecuted / unknown | Exact formal measure-theoretic proof |
| R1.H2 | R1.H1, predecessor block projection; companion/conditional-mgf.md | 448 exact projections | No full declaration / unknown | Verify projection and Jensen formalization |
| R2.H1 | R1.H2, central symmetry, density change; companion/coarse-moments.md | Restricted sufficient regime only | No full declaration / unknown | Physical tail and fine-filtration proof |
| R2.H2 | companion/coarse-moments.md explicit positive reversible kernel | 7 exact row means/variance, 21 exact integer moments | formal/MomentObstruction.lean: rare_atom_variance_bound and cubic_rare_atom_numerator, scalar only, NOT RUN, axioms unknown | Exact kernel audit and actual theorem formalization |

File-level content SHA-256 in SHA256SUMS; actual component commit receipts in integration registration. Evidence status as of 2026-12-29 CT, no new trusted checker results.
