# YM-55-W2.R2 — 3. Reflected positivity and gap transfer

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/06-relativistic-reconstruction/lemmas/YM-55-W2/packet/manuscript.md) (Git blob `894327d498adbf1439dbc61fb82f52c3d80b6267`).

## Original mathematical argument (verbatim)

For positive-time polynomial tests $A_i$, assume compatible lattice discretizations and convergence of all reflected pair correlations. At each cutoff $\sum_{ij}\bar c_i c_j\langle\Theta A_{i,a}A_{j,a}\rangle_a\ge0$ by reflection positivity. Finite sums converge, giving positivity of the continuum Gram form. This does not by itself give a continuous time group, local fields or relativistic vacuum theory.

Assume centered test vectors dense in continuum vacuum complement, centered cutoff analogues with convergent norms and fixed-time matrix elements, and a compatible reconstructed strongly continuous self-adjoint contraction semigroup $e^{-tH}$ with $H\ge0$ and invariant vacuum. If $b_a a\to\tau>0$ and uniform $0<q<1$ gives $\langle f_a,P_a^{b_a}f_a\rangle\le q\|f_a\|^2$ for all centered vectors, the limit gives the same bound for $e^{-\tau H}$ on the dense centered space, hence by continuity on its closure. The spectral theorem excludes any positive spectral projection in $[0,-\log(q)/\tau-\epsilon]$ on vacuum complement, since its expectation would exceed $q$ times norm squared. Therefore
$$\operatorname{spec}H|_{\Omega^\perp}\subset[-\log(q)/\tau,\infty).$$
A nonzero complement establishes nontriviality only if identified with the required physical theory; the estimate requires all centered sectors or a valid exhaustive orthogonal assembly, not one mode.

## Numbered hypotheses / proof targets

- [R2.H90](hypotheses/R2.H90.md)
- [R2.H101](hypotheses/R2.H101.md)
- [R2.H102](hypotheses/R2.H102.md)
- [R2.H103](hypotheses/R2.H103.md)
