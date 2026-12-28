# ym-gr-04.R2 — 3. Genuine amplification witness and limitation

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/EYM-THEORY-01/research-areas/02-feedback-and-gap/lemmas/ym-gr-04/packet/manuscript.md) (Git blob `5d51c274d14d7cd020af76d297ecea49c828a8ed`).

## Original mathematical argument (verbatim)

For the equality system with constant matrix $M=[[-\alpha,b],[c,-\beta]]$, the larger eigenvalue is

$$r_+=-(\alpha+\beta)/2+\sqrt{(\alpha-\beta)^2/4+bc}.$$

It is positive exactly when $bc>\alpha\beta$. In this case $b,c>0$; the vector $(b,\alpha+r_+)$ is componentwise positive and evolves as $e^{r_+t}$ times itself. Example: $\alpha=\beta=1,b=c=2$ gives $x=y=e^t$. Conversely, the zero solution or a more strongly damped solution can satisfy the upper inequalities with the same constants. Hence a positive upper-bound coefficient is not proof of real instability. A physical instability claim demands an actual growing linear mode and nonlinear control.

## Numbered hypotheses / proof targets

- [R2.H90](hypotheses/R2.H90.md)
