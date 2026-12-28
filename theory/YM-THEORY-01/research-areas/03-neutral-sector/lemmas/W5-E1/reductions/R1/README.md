# W5-E1.R1 — 2. R1: exact block operator matrix and Gram bound

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/03-neutral-sector/lemmas/W5-E1/packet/manuscript.md) (Git blob `685aaf6d1c51c93e11f651b8e93a786c7c301af9`).

## Original mathematical argument (verbatim)

For nonzero innovation spaces $H_i=\operatorname{ran}\Pi_i$, suppose positive bounds $d_i$ and symmetric nonnegative $c_{ij}=c_{ji}$ ($i\ne j$) satisfy
$$\|T u\|^2\le d_i\|u\|^2\quad(u\in H_i),\qquad
|\langle Tu,Tv\rangle|\le c_{ij}\|u\|\|v\|\quad(u\in H_i,v\in H_j).$$
These can be taken as $d_i=\|\Pi_i P_a^{2b}\Pi_i\|$ and $c_{ij}=\|\Pi_i P_a^{2b}\Pi_j\|$. Zero spaces cause no difficulty.

**Theorem 1.** With $R=\max_i(d_i+\sum_{j\ne i}c_{ij})$, $\|Tf\|^2\le R\|f\|^2$.

Proof. Expand the squared norm of $\sum_i Tf_i$. Bound each off-diagonal pair by $2c_{ij}\|f_i\|\|f_j\|\le c_{ij}(\|f_i\|^2+\|f_j\|^2)$. Collect each coefficient, then use orthogonality. This is a finite Hilbert-space Gram/Schur bound; it does not depend on the number of blocks when row sums are uniform.

For instance, if $d_i\le d$ and blocks are ordered so that $c_{ij}\le A q^{|i-j|}$, $0\le q<1$, then $R\le d+2Aq/(1-q)$. If that bound is less than one uniformly, the criterion gives uniform contraction. A more general geometry replaces the factor two by actual bounds on numbers of blocks at each distance. This is a sufficient criterion and not an estimate on Wilson dynamics.

## Numbered hypotheses / proof targets

- [R1.H90](hypotheses/R1.H90.md)
- [R1.H1](hypotheses/R1.H1.md)
- [R1.H101](hypotheses/R1.H101.md)
