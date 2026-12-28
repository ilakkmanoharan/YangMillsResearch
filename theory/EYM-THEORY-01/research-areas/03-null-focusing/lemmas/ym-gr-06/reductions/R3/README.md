# ym-gr-06.R3 — 4. Compactness margin, counterexamples and numerical target

**Scope:** Analytical obstruction / scope limitation.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/EYM-THEORY-01/research-areas/03-null-focusing/lemmas/ym-gr-06/packet/manuscript.md) (Git blob `d6f5a4cf6227d9da9735f586a6c00016572c745f`).

## Original mathematical argument (verbatim)

In spherical symmetry define $m$ by $1-2m/r=g^{ab}\partial_a r\partial_b r$. With $g(k,l)=-2$, $g^{ab}\partial_a r\partial_b r=-(kr)(lr)$ and $\theta_+\theta_-=4(kr)(lr)/r^2$, so

$$1-2m/r=-r^2\theta_+\theta_-/4.$$

If $\theta_-<0$, $2m>r$ is equivalent to negative $\theta_+$. If approximations satisfy $|m-\widehat m|\le e_m$ and $|r-\widehat r|\le e_r$, $2\widehat m-\widehat r>2e_m+e_r$ certifies $2m>r$. This margin theorem is verified in an exact discretized integer analogue. The flow criterion uses strict inequalities: meeting an integrated scalar flux threshold at equality can yield zero outgoing expansion in the linear comparison model. The Raychaudhuri quadratic term may provide additional focusing, so equality alone is not a general counterexample to the full PDE.

## Numbered hypotheses / proof targets

- [R3.H90](hypotheses/R3.H90.md)
