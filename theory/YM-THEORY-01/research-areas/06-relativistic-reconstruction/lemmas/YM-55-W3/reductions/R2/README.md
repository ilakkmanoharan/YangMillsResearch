# YM-55-W3.R2 — 3. Quantitative covariance certificate

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/06-relativistic-reconstruction/lemmas/YM-55-W3/packet/manuscript.md) (Git blob `0060c170f2225a82afd35f66db363c0d9878bd81`).

## Original mathematical argument (verbatim)

Suppose uniformly in $a,V$ for six coordinate planes
$$|a^{4n}\sum_{\mathbf x} (L^a_{ij}C_{a,n})(\mathbf x)\varphi(\mathbf x)|
\le\epsilon_{a,n}p_{N+4}(\varphi),\qquad \epsilon_{a,n}\to0.$$
Combined with Section 2 this implies $|S_{a,n}(L_{ij}\varphi)|\le(\epsilon_{a,n}+cM_n a^2)p_{N+4}(\varphi)$. Along the coordinate-plane rotation flow $R_{ij}(\theta)$, differentiating the rotated test and integrating in angle bounds the finite rotation defect by $|\theta|(\epsilon_{a,n}+cM_na^2)p_{N+4}(\varphi)$ with a rotation-invariant seminorm (use Euclidean tensor norms). Orthogonal elimination writes each $SO(4)$ matrix as a product of finitely many plane rotations with bounded angles (at most six elimination rotations and two sign corrections). Telescoping yields a uniform-in-angle bound with a fixed multiple of the same error. Any distributional subsequential limit is invariant under all rotations. Exact lattice translations also pass to continuous translations if there is a uniform distributional seminorm bound: approximate a continuous displacement by a lattice one at distance $O(a)$ and use the mean-value estimate on shifted tests. For limits of periodic extensions the invariance holds at lattice translations on the full cover.

The displayed dynamical defect and weighted total variation are new explicit *sufficient* Wilson obligations; neither is proved uniformly. Rotation defects at isolated configurations or perturbative estimates alone do not verify them.

## Numbered hypotheses / proof targets

- [R2.H90](hypotheses/R2.H90.md)
