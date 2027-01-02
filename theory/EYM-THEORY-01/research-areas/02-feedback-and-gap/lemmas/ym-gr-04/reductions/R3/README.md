# ym-gr-04.R3 — 4. Theorem B: nonlinear bootstrap

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/EYM-THEORY-01/research-areas/02-feedback-and-gap/lemmas/ym-gr-04/packet/manuscript.md) (Git blob `5d51c274d14d7cd020af76d297ecea49c828a8ed`).

## Original mathematical argument (verbatim)

Suppose the weighted energy is continuous, absolutely continuous in time, satisfies

$$W'\le-\delta W+C W^{3/2}+f(t),$$

where $C\ge0$. If $C>0$, choose $0<R\le(\delta/(2C))^2$ (if $C=0$, any $R>0$). Assume $W(0)<R$ and a.e. $f(t)\le f_*<\delta R/2$. On every interval with $W\le R$, $C\sqrt W\le\delta/2$; hence

$$W(t)\le e^{-\delta t/2}W(0)+(2f_*/\delta)(1-e^{-\delta t/2})<R.$$

A first-exit argument excludes crossing $R$ on the whole interval of regular existence. With zero forcing, obtain rate $\delta/2$. This controls energy while the solution exists, but extending the interval requires a PDE continuation theorem from the controlled norm. If damping coefficients are time-dependent, replace the constant integrating factor by the integrated positive margin; integrability and coercivity must be shown.

## Numbered hypotheses / proof targets

- [R3.H90](hypotheses/R3.H90.md)
