# YM-54-W3.R2 — 3. Scaled cumulant criterion

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/05-continuum-correlations/lemmas/YM-54-W3/packet/manuscript.md) (Git blob `af4e00becf7d9beba87d27b8d2d8f0b0b20d2667`).

## Original mathematical argument (verbatim)

For a finite law write $\kappa_k(x_1,\ldots,x_k)$ for the joint cumulant of the centered plaquette variables, defined by the moment-partition formula. Let
$$K_{k,a}=\sup_{x_1}\sum_{x_2,\ldots,x_k}|\kappa_k(x_1,\ldots,x_k)|.$$
The sums are over the sampled lattice (or a larger grid for a stronger bound). Multilinearity and the triangle inequality yield, for $k\ge2$,
$$|\kappa_k(X_a(f))|\le \ell^{d(k-1)}|Z_a|^k K_{k,a}
 \|f\|_{1,\ell}\|f\|_\infty^{k-1},$$
where $\|f\|_{1,\ell}=\ell^d\sum_x|f(x)|$. Define the scaled summability hypothesis
$$\sup_{a,V}\ell^{d(k-1)}|Z_a|^kK_{k,a}\le M_k<\infty.$$
For each $k=2,\ldots,2r$ satisfying it, the moment-cumulant identity gives a uniform $2r$th absolute moment: since $\kappa_1=0$, only set partitions without singleton blocks contribute,
$$\mathbb E|X_a(f)|^{2r}
\le\sum_{\mathcal P:\,|B|\ge2}\prod_{B\in\mathcal P}
 M_{|B|}\|f\|_{1,\ell}\|f\|_\infty^{|B|-1}.$$
For example the fourth moment has bound $M_4 \|f\|_{1,\ell}\|f\|_\infty^3+3M_2^2\|f\|_{1,\ell}^2\|f\|_\infty^2$. Mixed moments follow by the same multilinearity or polarization/Hölder. This is a sufficient criterion on the actual Wilson connected correlations, not their derivation. For test functions with fixed compact support or Schwartz decay, the norms on the right are uniformly bounded for small $\ell$; on increasing volumes this requires compatible embeddings.

Uniform second moments make every finite vector of tests tight. A diagonal subsequence on a countable dense rational linear family, with uniform second-moment control on differences, gives consistent finite-dimensional limits. Fourth moments give uniform integrability of products, so connected correlations pass on that subsequence. This does not yet prove a random tempered distribution, the all-order linear-growth hypothesis, or uniqueness of the sequence; such compactness and regularity require separate proof.

## Numbered hypotheses / proof targets

- [R2.H90](hypotheses/R2.H90.md)
