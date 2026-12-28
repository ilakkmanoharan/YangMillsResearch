# interaction-rotation-curvature.R4 — 5. IRC-04 — Vortex depression geometry

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/EYM-THEORY-01/research-areas/01-classical-curvature/lemmas/IRC/packet/manuscript.md) (Git blob `ae4aad533f58d8ffd1b77fc9916dc5e24f5689f4`).

## Original mathematical argument (verbatim)

**A:** In stationary inviscid circular flow, $\partial_r p=\rho v_\theta^2/r$ and $\partial_z p=-\rho g$. Constant-pressure free surface $z=h(r)$ implies $h'(r)=v_\theta^2/(gr)\ge0$. Forced vortex $v_\theta=\omega r$ gives $h(r)-h(0)=\omega^2r^2/(2g)$. Free vortex outside a core, $v_\theta=K/r$, gives $h(r)=h_\infty-K^2/(2gr^2)$. The ideal central singularity is nonphysical. The depression arises from existing gravity and motion, not newly generated gravity [R1].

**O:** For a finite core with $v_\theta=\omega r$ inside $R_c$ and $\omega R_c^2/r$ outside, derive a matched finite-depth equilibrium and prove perturbative stability under small draining radial flow satisfying free-boundary equations. The unperturbed surface is $C^1$ at the join because velocities agree; generally not $C^2$. Reduction: match integration constants, enforce volume and boundary conditions, bound radial acceleration and viscous error; compare with measured tank profiles. Lean: height_monotone checks finite increments only.

## Numbered hypotheses / proof targets

- [R4.H90](hypotheses/R4.H90.md)
