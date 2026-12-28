# YM-55-W.R3 — 4. Explicit relativistic obstruction

**Scope:** Analytical obstruction / scope limitation.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/06-relativistic-reconstruction/lemmas/YM-55-W/packet/manuscript.md) (Git blob `620eb9134cf95f031f58595a0c692470863e927e`).

## Original mathematical argument (verbatim)

Consider a centered real stationary Gaussian field on $\mathbb R^4$ with covariance $C(x)=\prod_{\mu=0}^3 e^{-|x_\mu|}$. This is positive definite: each one-dimensional exponential is the Fourier transform of a positive Cauchy density, and products give a nonnegative product spectral measure. It is invariant under translations, coordinate permutations and sign flips (the hypercubic group). It is reflection positive in time: if $s,t>0$, $C((-s,\mathbf x)-(t,\mathbf y))=e^{-s}e^{-t}\prod_{j=1}^3e^{-|x_j-y_j|}$, a positive semidefinite kernel (a rank-one time factor times a positive spatial kernel). For the Gaussian polynomial algebra, Wick order the variables with respect to their within-half-space covariance. Reflection pairings of centered Wick monomials of different degrees vanish; equal-degree pairings are sums of products of the cross kernel, precisely positive inner products on symmetric tensor powers. Hence the full polynomial reflection form is positive. These statements also hold for smeared fields; Gaussian moments obey the expected distributional regularity.

However $C(r,0,0,0)=e^{-r}$ while $C(r/\sqrt2,r/\sqrt2,0,0)=e^{-\sqrt2 r}$ for $r>0$, despite equal Euclidean length. Full Euclidean covariance fails. This example is not Yang–Mills; it proves that hypercubic symmetry plus time reflection positivity cannot by themselves constitute the missing relativistic reconstruction theorem. Full OS covariance, growth, clustering and local field identifications must be supplied. We make no claim that a covariance identity alone proves the entire OS theorem.

## Numbered hypotheses / proof targets

- [R3.H90](hypotheses/R3.H90.md)
- [R3.H101](hypotheses/R3.H101.md)
