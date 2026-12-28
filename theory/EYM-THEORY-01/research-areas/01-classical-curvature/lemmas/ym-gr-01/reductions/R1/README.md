# ym-gr-01.R1 — 2. Theorem A: positive energy, flux, and component bound

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/EYM-THEORY-01/research-areas/01-classical-curvature/lemmas/ym-gr-01/packet/manuscript.md) (Git blob `19c72528fcb514393349d6b888d74b8eabea593b`).

## Original mathematical argument (verbatim)

For any such $F$, $\rho\ge0$, $|S|\le\rho$, and $|T_{ij}|\le\rho$ for every spatial component. Proof: use $|a\times b|\le |a||b|\le (|a|^2+|b|^2)/2$ and sum over colors. For diagonal stress, $K(\|E_i\|^2+\|B_i\|^2)$ lies in $[0,2\rho]$. For $i\ne j$, Cauchy–Schwarz and $2ab\le a^2+b^2$ bound the cross contraction by $K\|X\|^2/2$. Since the argument holds for every orthonormal observer frame, it proves the dominant-energy flux bound; for null $k$, $T(k,k)\ge0$ follows either by continuity or the screen-space formula in YM-GR-06.

Sharpness witnesses: $F=0$ yields equality at zero; a single-color crossed electric and magnetic field of equal magnitudes gives $|S|=\rho$. Pure electric fields can have zero flux with positive energy. Thus high field energy does not force momentum transport or rotation.

## Numbered hypotheses / proof targets

- [R1.H90](hypotheses/R1.H90.md)
