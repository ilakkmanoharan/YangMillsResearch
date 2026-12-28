# W6-E1.R1 — 2. R1: weighted innovation Gram criterion

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/03-neutral-sector/lemmas/W6-E1/packet/manuscript.md) (Git blob `e4d0e7776841b0dbf0a897900d38152acdb44be3`).

## Original mathematical argument (verbatim)

Assume diagonal bounds $\|Tf_i\|^2\le d_i\|f_i\|^2$ and cross bounds $|\langle Tf_i,Tf_j\rangle|\le c_{ij}\|f_i\|\|f_j\|$, $c_{ij}=c_{ji}\ge0$. These are operator bounds on complete innovation spaces, not only individual samples.

**Theorem 1.** If positive weights w and $0<\kappa\le1$ satisfy

$$d_i+\sum_{j\ne i} c_{ij}w_j/w_i\le1-\kappa$$

for every i, then $\|Tf\|^2\le(1-\kappa)\|f\|^2$ for all centered neutral f in the complete orthogonal decomposition.

Proof. With $x_i=\|f_i\|$, expand the squared norm and use the real inequality $2x_ix_j\le (w_j/w_i)x_i^2+(w_i/w_j)x_j^2$, obtained from the square of the difference of the scaled x's. Sum over unordered pairs. Orthogonality gives the final claim. Arbitrary weights need not be comparable: for each finite cutoff the bound holds exactly, but construction of positive weights satisfying the entire row condition uniformly is required. This is a weighted Schur estimate, not an assertion of new matrix theory.

Example: $d=(4/5,1/5)$, $c_{12}=1/4$, $w=(3,1)$ give weighted rows $53/60$ and $19/20$. The first unweighted row is $21/20>1$. The symmetric Gram-bound matrix is positive definite (determinant 39/400) so the example is not inconsistent with a Gram operator.

## Numbered hypotheses / proof targets

- [R1.H90](hypotheses/R1.H90.md)
- [R1.H1](hypotheses/R1.H1.md)
- [R1.H101](hypotheses/R1.H101.md)
- [R1.H102](hypotheses/R1.H102.md)
