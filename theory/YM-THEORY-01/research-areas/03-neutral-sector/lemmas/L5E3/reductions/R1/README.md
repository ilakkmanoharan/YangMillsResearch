# L5E3.R1 — 2. Sweep contraction theorem (E3-S)

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/03-neutral-sector/lemmas/L5E3/packet/manuscript.md) (Git blob `0bd8ebc6338a11f44348d5c13b6ec9abb053a784`).

## Original mathematical argument (verbatim)

Let $H=L^2_0(\bar\pi)$ for a finite probability law, and let $R_1,\ldots,R_m$ be self-adjoint orthogonal conditional expectation projections onto complementary block sigma-algebras. Each preserves the mean. Assume approximate tensorization
$$\|f\|^2\le A\sum_{i=1}^m\|(I-R_i)f\|^2\quad(f\in H),$$
with $A>0$. Assume the undirected conflict graph has an edge when two projections may fail to commute, and maximum degree $d$. Let $S=R_m\cdots R_1$.

**Theorem.** For all $f\in H$,
$$\|Sf\|^2\le\frac{Ad^2}{1+Ad^2}\|f\|^2,$$
interpreting the right side as zero for $d=0$.

**Proof.** Set $f_0=f$, $f_i=R_i f_{i-1}$, and $\delta_i=\|f_i-f_{i-1}\|$. Orthogonality yields $\sum_i\delta_i^2=\|f\|^2-\|f_m\|^2$. For each $i$, $(I-R_i)f_i=0$. At any later commuting $j$, $(I-R_i)f_j=R_j(I-R_i)f_{j-1}$, so its norm does not increase. At any later conflicting $j$, the triangle inequality and contraction of $I-R_i$ bound the norm by its previous value plus $\delta_j$. Therefore
$$\|(I-R_i)f_m\|\le\sum_{j>i:j\sim i}\delta_j.$$
Cauchy-Schwarz bounds its square by $d\sum_{j>i:j\sim i}\delta_j^2$. Summing over $i$, each $j$ occurs at most $d$ times, so the total residual is at most $d^2\sum_j\delta_j^2$. Apply approximate tensorization to $f_m$ and rearrange. All constants are independent of $m$ if $A,d$ are uniform. The proof uses only projection identities and the stated assumptions. It is related to projection/detectability and Markov decomposition arguments; no novelty priority over that literature is claimed.

## Numbered hypotheses / proof targets

- [R1.H90](hypotheses/R1.H90.md)
- [R1.H101](hypotheses/R1.H101.md)
- [R1.H102](hypotheses/R1.H102.md)
- [R1.H103](hypotheses/R1.H103.md)
