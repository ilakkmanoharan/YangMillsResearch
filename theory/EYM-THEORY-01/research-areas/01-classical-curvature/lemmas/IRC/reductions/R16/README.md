# interaction-rotation-curvature.R16 — 17. YM-GR-04 — Curvature–energy feedback

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/EYM-THEORY-01/research-areas/01-classical-curvature/lemmas/IRC/packet/manuscript.md) (Git blob `ae4aad533f58d8ffd1b77fc9916dc5e24f5689f4`).

## Original mathematical argument (verbatim)

**C:** For a nonnegative energy functional $\mathcal E'(t)\le K\mathcal E(t)+f(t)$, multiply by $e^{-Kt}$ and integrate to obtain $\mathcal E(t)\le e^{Kt}\mathcal E(0)+\int_0^t e^{K(t-s)}f(s)\,ds$. Negative $K$ with zero forcing implies decay; positive $K$ merely allows an upper bound on growth and is not an instability proof. Coupled energies can use weighted sums if cross terms are controlled.

**O:** Derive a gauge-compatible energy for coupled curvature/gauge derivatives near a chosen EYM reference and establish a coercive bound with integrable or dissipative coefficients and boundary flux. If there is an unstable linear mode, separately prove nonlinear relevance. Reduction: commute covariant equations, estimate nonlinear coupling, bootstrap continuity, compare against colored-black-hole instabilities. Lean: two_step_loss is a discrete budget.

## Numbered hypotheses / proof targets

- [R16.H90](hypotheses/R16.H90.md)
