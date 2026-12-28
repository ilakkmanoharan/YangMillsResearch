# ym-gr-04.R4 — 5. Discrete energy and formal interface

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/EYM-THEORY-01/research-areas/02-feedback-and-gap/lemmas/ym-gr-04/packet/manuscript.md) (Git blob `5d51c274d14d7cd020af76d297ecea49c828a8ed`).

## Original mathematical argument (verbatim)

Split exact discrete changes as $X_{n+1}-X_n\le-d_n-a_n+b_n+u_n$, $Y_{n+1}-Y_n\le-e_n+a_n-b_n+v_n$. Internal exchange cancels, yielding $E_{n+1}+d_n+e_n\le E_n+u_n+v_n$ for $E=X+Y$. Summing gives $E_N+\sum_{n<N}(d_n+e_n)\le E_0+\sum_{n<N}(u_n+v_n)$. If loss terms are nonnegative, the energy is bounded by initial energy plus total input. This is a precise finite conservation/dissipation reduction independent of step-size claims. Feedback.lean proves five exact integer statements including telescoping and induction on an invariant barrier; no pretending that these constitute a PDE formalization.

## Numbered hypotheses / proof targets

- [R4.H90](hypotheses/R4.H90.md)
