# interaction-rotation-curvature.R3 — 4. IRC-03 — Torque-driven inward transport

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/EYM-THEORY-01/research-areas/01-classical-curvature/lemmas/IRC/packet/manuscript.md) (Git blob `ae4aad533f58d8ffd1b77fc9916dc5e24f5689f4`).

## Original mathematical argument (verbatim)

**A:** Let annular angular momentum $J_i$ change by $J_i'=J_i+\Phi_{i-1}-\Phi_i+T_i$. Summation telescopes to boundary flux and external torque. For circular Keplerian orbits, specific angular momentum $\ell(r)=\sqrt{GMr}$ increases with radius, so loss of $\ell$ while remaining on that family gives $r'=r(\ell'/\ell)^2<r$. This does not apply directly to eccentric or pressure-supported orbits. An inward spiral requires radial and angular motion.

**O:** For a finite annular viscous or magnetohydrodynamic disk, prove positivity-preserving flux updates and a discrete energy/entropy inequality implying mean inward drift of selected parcels under specified boundary conditions. Extend to stress flux on Kerr. Reduction: separate mass, torque, energy; derive timestep criterion and conservation; compare no-viscosity/zero-torque baselines. Accept real flux laws and stability estimates. Lean: transfer_conserves, spin_flux (bookkeeping only).

## Numbered hypotheses / proof targets

- [R3.H90](hypotheses/R3.H90.md)
