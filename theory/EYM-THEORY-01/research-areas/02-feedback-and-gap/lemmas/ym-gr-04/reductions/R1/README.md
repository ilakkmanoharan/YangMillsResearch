# ym-gr-04.R1 — 2. Theorem A: exact small-gain criterion

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/EYM-THEORY-01/research-areas/02-feedback-and-gap/lemmas/ym-gr-04/packet/manuscript.md) (Git blob `5d51c274d14d7cd020af76d297ecea49c828a8ed`).

## Original mathematical argument (verbatim)

If $bc<\alpha\beta$, select $\lambda>0$ so $b/\beta<\lambda<\alpha/c$ when $c>0$; when $c=0$, select any $\lambda>b/\beta$. Define $W=x+\lambda y$ and

$$\delta=\min(\alpha-\lambda c,\ \beta-b/\lambda)>0.$$

Then $W'\le-\delta W+f_x+\lambda f_y$. Proof: add the two inequalities after multiplying the second by $\lambda$, group the $x,y$ coefficients, and use $x,y\ge0$. The integrating-factor estimate holds:

$$W(t)\le e^{-\delta t}W(0)+\int_0^t e^{-\delta(t-s)}(f_x(s)+\lambda f_y(s))\,ds.$$

With zero forcing, decay in the weighted energy follows. The weights need not describe a conserved physical mass; this is a Lyapunov comparison.

At $bc=\alpha\beta$, $b,c>0$, set $\lambda=b/\beta=\alpha/c$. The comparison system gives $W'\le f_x+\lambda f_y$, a nonincreasing bound without forcing, not strict decay. At $bc>\alpha\beta$, no such strictly dissipative positive weighting exists.

## Numbered hypotheses / proof targets

- [R1.H90](hypotheses/R1.H90.md)
