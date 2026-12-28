# ym-gr-06.R2 — 3. Theorem B: spherical areal focusing

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/EYM-THEORY-01/research-areas/03-null-focusing/lemmas/ym-gr-06/packet/manuscript.md) (Git blob `d6f5a4cf6227d9da9735f586a6c00016572c745f`).

## Original mathematical argument (verbatim)

On a shear-free spherical radial congruence with positive areal radius $r(s)$, $\theta_+=2r'/r$. Substitution into Raychaudhuri cancels the $r'^2$ terms:

$$r''=-4\pi r\,T(k,k).$$

Suppose $r\ge r_{min}>0$ on $[0,L]$. Then

$$r'(L)\le r'(0)-4\pi r_{min}\int_0^L T(k,k)ds.$$

Strict flux surplus over $r'(0)$ makes $r'(L)<0$ and hence $\theta_+<0$. In ingoing-negative geometry, this yields the trapped-sphere condition. Unlike a prescribed pressure analogy, the inequality follows from exact classical field equations on a regular solution.

The radius lower bound is an actual bootstrap requirement. Since $r''\le0$, $r(s)$ is concave and can fall to zero; one cannot assert a nondegenerate final sphere merely from large flux.

## Numbered hypotheses / proof targets

- [R2.H90](hypotheses/R2.H90.md)
