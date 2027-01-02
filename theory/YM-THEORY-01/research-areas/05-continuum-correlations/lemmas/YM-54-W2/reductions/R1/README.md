# YM-54-W2.R1 — 2. Conditional Haar variance

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/05-continuum-correlations/lemmas/YM-54-W2/packet/manuscript.md) (Git blob `3704d1a774f243cc88b6337b0e38752c942e3051`).

## Original mathematical argument (verbatim)

For link $e$ in $p$, condition on all other links. Density relative to Haar is proportional to $\exp(\beta\sum_{q\ni e}s(U_q))$. Six geometric plaquettes touch the link; each term lies in $[-1,1]$, so normalized density is at least $e^{-12\beta}$. Given other links, $U_p$ is a left/right translate of the link or its inverse and Haar is invariant. For real $t$,
$$\int (B_p-t)^2d\nu(U_e\mid U_{e^c})\ge e^{-12\beta}\int(1-s(g)-t)^2dg.$$
Taking infimum over $t$ and using total variance gives
$$v_{a,V}=\operatorname{Var}(B_p)\ge e^{-12\beta}\sigma_G^2>0.$$
This passes to spatial plaquette marginals of increasing periodic Euclidean time at fixed spatial cutoff when the ground-state transfer limit identifies those marginals, by bounded continuity of the plaquette and square. It is not uniform as $\beta\to\infty$. Center and normalize under the spatial ground marginal: $F=(B_p-\mathbb E B_p)/\sqrt v$, a physical mean-zero unit vector. For $k\ge2$,
$$\mathbb E|F|^k\le2^{k-2}v^{1-k/2}\le2^{k-2}(e^{-12\beta}\sigma_G^2)^{1-k/2}.$$
This deteriorates for $k>2$. Point normalization is not a continuum renormalization or uniform-integrability proof. A candidate smeared field needs consistent smearing, normalization, covariance and suitable test seminorm bounds.

## Numbered hypotheses / proof targets

- [R1.H90](hypotheses/R1.H90.md)
- [R1.H101](hypotheses/R1.H101.md)
