# L5D3-W4.R1 — 2. Exact endpoint reduction

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/02-charged-sector/lemmas/L5D3-W4/packet/manuscript.md) (Git blob `8c76291d233eeeaca4dc9a4d33eb9b32344d06fc`).

## Original mathematical argument (verbatim)

For path laws $M,N$ with endpoint laws $Q,Q_z$, disintegrate bridges $M_e,N_e$. The chain rule for relative entropy gives
$$D(M\Vert N)=D(Q\Vert Q_z)+\int D(M_e\Vert N_e)\,Q(de).$$
Indeed the density derivative factors into an endpoint ratio and a conditional bridge ratio; integrate their logarithms. When both path and bridge entropies are finite, the difference is precisely endpoint entropy. Subtraction of two infinite quantities is invalid.

**Theorem 1.** Equivariance and invariance give $D(Q_g\Vert Q_{gz})=D(Q\Vert Q_z)$ for each $g$. Averaging these identities and substituting densities yields
$$D(Q\Vert Q_z)=\int\sum_gw_g\log(w_g/w_{gz})\,d\bar Q.$$
The common overlap of all twisted endpoint laws is exactly
$$\mu=\int\min_g p_g\,d\nu=\mathbb E_{\bar Q}[m\min_g w_g].$$
Both are finite-cutoff identities; neither asserts cutoff-uniform estimates.

## Numbered hypotheses / proof targets

- [R1.H90](hypotheses/R1.H90.md)
- [R1.H101](hypotheses/R1.H101.md)
