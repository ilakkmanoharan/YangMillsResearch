# CCGV-11A.R2 — 3. Conditional integral focusing theorem

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/EYM-THEORY-01/research-areas/03-null-focusing/lemmas/CCGV-11A/packet/manuscript.md) (Git blob `08df07999d3c6afbb4f54b8c43da2ebcd6219c15`).

## Original mathematical argument (verbatim)

Let $\vartheta$ be expansion, $\sigma$ shear, $Q=8\pi GT^{YM}_{kk}$. Raychaudhuri gives
$$\vartheta'=-\tfrac12\vartheta^2-\sigma_{ab}\sigma^{ab}-R_{kk}\le-\tfrac12\vartheta^2-Q.$$
Integrating along a smooth interval $[0,L]$, $\vartheta(L)\le\vartheta(0)-\int_0^L Q(t)dt$. If $b=\int_0^L Q-\vartheta(0)>0$, then $\vartheta(L)\le-b$. While regular past $L$, $\vartheta'<0$ and $(1/\vartheta)'\ge1/2$, so a finite negative expansion cannot persist past $L+2/b$. Under affine extendibility and a regular background, a congruence focal point occurs by that bound; if hypotheses fail earlier only failure of regular propagation is concluded.

If $Q\ge q>0$ on a regular interval, differentiate $u=\arctan(\vartheta/\sqrt{2q})$ to get $u'\le-\sqrt{q/2}$. Finite expansion requires $u>-\pi/2$; hence regularity cannot persist beyond
$$\sqrt{2/q}\left[\arctan(\vartheta(0)/\sqrt{2q})+\pi/2\right].$$
The constant-$Q$, zero-shear Riccati solution saturates the scalar comparison. Caustics can occur even in flat spacetime for converging congruences: this is not an event horizon or trapped-surface theorem. Both future expansions on a compact surface must be negative to establish a trapped surface.

## Numbered hypotheses / proof targets

- [R2.H90](hypotheses/R2.H90.md)
- [R2.H101](hypotheses/R2.H101.md)
- [R2.H102](hypotheses/R2.H102.md)
