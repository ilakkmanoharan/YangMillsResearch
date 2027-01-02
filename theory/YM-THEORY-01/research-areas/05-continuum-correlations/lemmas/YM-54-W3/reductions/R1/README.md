# YM-54-W3.R1 — 2. Sparse-link variance theorem

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/05-continuum-correlations/lemmas/YM-54-W3/packet/manuscript.md) (Git blob `af4e00becf7d9beba87d27b8d2d8f0b0b20d2667`).

## Original mathematical argument (verbatim)

Let $I$ be the contributing subgrid sites and choose the positively oriented direction-1 link at each $x\in I$. Distinct chosen links belong to no common geometric plaquette: two parallel links in the same plaquette have transverse separation exactly one lattice spacing, while distinct subgrid sites differ by at least three in some coordinate, including across periodic seams. Each observable plaquette contains exactly its own chosen link. Conditional on all other links, these selected links are independent because no action plaquette touches more than one of them. Each conditional link density relative to Haar is bounded below by $e^{-12\beta}$: a four-dimensional link touches six plaquettes, each trace in $[-1,1]$, and the normalizer is between $e^{-6\beta}$ and $e^{6\beta}$.

Given the remaining links, the selected plaquette holonomy is a Haar-preserving left/right transform of its chosen link (or inverse). Haar variance $\sigma_G^2=\operatorname{Var}_{\rm Haar}(s)>0$ by nontriviality, faithfulness, continuity and full Haar support. Taking the infimum over constants in the squared deviation therefore gives conditional variance at least $e^{-12\beta}\sigma_G^2$. Conditional independence makes variances additive, even for signed weights. Total variance yields
$$\boxed{\operatorname{Var}X_a(f)\ge
 e^{-12\beta}\sigma_G^2 Z_a^2\ell^{2d}\sum_x f(x)^2.}$$
Thus the smearing is not identically constant whenever $Z_a\ne0$ and a sampled weight is nonzero. At fixed spatial cutoff, the spatial slice bound passes to the ground-state marginal by the positive transfer infinite-time limit for these bounded continuous observables. The lower bound is of order $e^{-12\beta}Z_a^2\ell^d$ for fixed smooth nonzero test; it deteriorates without an appropriate normalization and does not imply any uniform upper moments for that normalization.

## Numbered hypotheses / proof targets

- [R1.H90](hypotheses/R1.H90.md)
