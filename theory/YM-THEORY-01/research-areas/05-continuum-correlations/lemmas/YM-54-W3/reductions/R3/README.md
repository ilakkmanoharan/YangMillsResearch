# YM-54-W3.R3 — 4. Physical-time nonzero witness

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/05-continuum-correlations/lemmas/YM-54-W3/packet/manuscript.md) (Git blob `af4e00becf7d9beba87d27b8d2d8f0b0b20d2667`).

## Original mathematical argument (verbatim)

For $d=3$ let $F_a=X_a(f)$ in the spatial ground marginal and $v_a=\|F_a\|^2>0$. Suppose one proves $v_a\ge v_*>0$ and
$$\langle F_a,(I-P_a)F_a\rangle\le M a\,v_a$$
with $M<\infty$ uniform and $a$ sufficiently small. The normalized spectral measure of the positive transfer $P_a$ has average eigenvalue at least $1-Ma$. Jensen for the power $n\ge1$ gives
$$\langle F_a,P_a^nF_a\rangle\ge v_a(1-Ma)^n.$$
At $n=\lceil t/a\rceil$, $\liminf\langle F_a,P_a^nF_a\rangle\ge v_*e^{-Mt}>0$. A positive temporal smearing supported in a fixed compact interval of positive separations retains a positive lower bound if the cutoff discretizations and covariance limits agree (the bound is uniform over that interval). Together with the scaled cumulant hypotheses even just through order four and joint finite-test convergence, this gives a nonzero limiting connected physical-time witness. The energy condition is an upper bound on one mode, not the lower bound on all modes needed for a mass gap. It and the uniform variance bound are open for the actual renormalized Wilson variables.

## Numbered hypotheses / proof targets

- [R3.H90](hypotheses/R3.H90.md)
