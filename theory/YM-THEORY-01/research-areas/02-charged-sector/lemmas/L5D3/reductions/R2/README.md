# L5D3.R2 — 3. A second route: Fourier domination (D3-F)

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/02-charged-sector/lemmas/L5D3/packet/manuscript.md) (Git blob `321a4110582f21a4925845009fccb256b91dcd6b`).

## Original mathematical argument (verbatim)

Write $K_0(u,v)=\sum_r w(u,v,r)/\bar\pi(u)$ and $K_\chi(u,v)=\sum_r w(u,v,r)\chi(r)/\bar\pi(u)$. Let $T(u,v)=|K_\chi(u,v)|$. Reversibility implies $\bar\pi(u)T(u,v)=\bar\pi(v)T(v,u)$. If the row sums of $T$ are at most $1-\kappa$ for $\kappa>0$, Cauchy-Schwarz yields
$$\|K_\chi F\|^2\le (1-\kappa)\sum_{u,v}\bar\pi(u)T(u,v)|F(v)|^2\le(1-\kappa)^2\|F\|^2.$$
Thus $D_\chi\ge\kappa\|F\|^2$. The uniform cancellation requirement is local to each conditioned endpoint pair; it is sufficient, not necessary.

## Numbered hypotheses / proof targets

- [R2.H90](hypotheses/R2.H90.md)
