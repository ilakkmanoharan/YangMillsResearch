# CCGV-11A.R1 — 2. Null contraction theorem

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/EYM-THEORY-01/research-areas/03-null-focusing/lemmas/CCGV-11A/packet/manuscript.md) (Git blob `08df07999d3c6afbb4f54b8c43da2ebcd6219c15`).

## Original mathematical argument (verbatim)

For curvature $F$,
$$T^{YM}_{\mu\nu}=g_{YM}^{-2}\left(\langle F_{\mu\rho},F_\nu{}^\rho\rangle-\tfrac14g_{\mu\nu}\langle F_{\rho\sigma},F^{\rho\sigma}\rangle\right).$$
Choose null tetrad $k,\ell,e_1,e_2$, with $k\cdot\ell=-1$ and transverse orthonormal $e_i$. Since $F(k,k)=0$, the contraction of $F(k,\cdot)$ with itself is the sum of transverse squared norms:
$$T^{YM}_{kk}=g_{YM}^{-2}\sum_{i=1}^2\|F(k,e_i)\|^2\ge0.$$
Null contraction of Einstein's equation kills trace and cosmological terms, so $R_{kk}=8\pi G T_{kk}$. Nonzero fields can have zero contraction along a given direction. Interaction count alone is not the tensor.

## Numbered hypotheses / proof targets

- [R1.H90](hypotheses/R1.H90.md)
