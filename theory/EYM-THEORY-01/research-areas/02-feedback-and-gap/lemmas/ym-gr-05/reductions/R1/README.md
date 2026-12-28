# ym-gr-05.R1 — 2. Theorem A: precise quadratic-form transfer

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/EYM-THEORY-01/research-areas/02-feedback-and-gap/lemmas/ym-gr-05/packet/manuscript.md) (Git blob `c785e8878102821ce9cc93524b105dfbc2ac515d`).

## Original mathematical argument (verbatim)

Let $q_0,q_1$ be densely defined closed nonnegative forms on one common Hilbert subspace $\mathcal H_*$ and common form core $\mathcal C$. Assume $q_0[v]\ge\Delta\|v\|^2$ on $\mathcal C$, $\Delta>0$, and

$$q_1[v]\ge(1-\eta)q_0[v]-\epsilon\|v\|^2,$$

where $0\le\eta<1$, $\epsilon\ge0$, and $(1-\eta)\Delta>\epsilon$. Substitution gives $q_1[v]\ge d\|v\|^2$ with $d=(1-\eta)\Delta-\epsilon>0$. By the form-core property and closed form convergence, the bound holds throughout the form domain; the representation theorem and spectral theorem imply $\inf\sigma(H_1)\ge d$, where $H_1$ is the associated generator on that subspace. For different vacua, a unitary identification or a proved comparison on the true excitation subspaces is essential. A bound on bare lattice energy does not guarantee these hypotheses.

If $H_1$ is instead the energy-squared operator, infer a frequency bound $\sqrt d$. Do not equate these two quantities. This proof is elementary and conditional; the difficulty is obtaining cutoff-uniform relative-form bounds for the interacting physical Hamiltonian.

## Numbered hypotheses / proof targets

- [R1.H90](hypotheses/R1.H90.md)
