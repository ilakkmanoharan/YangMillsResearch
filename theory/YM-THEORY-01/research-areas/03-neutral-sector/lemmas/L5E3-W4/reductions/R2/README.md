# L5E3-W4.R2 — 3. Actual Wilson local estimate

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/03-neutral-sector/lemmas/L5E3-W4/packet/manuscript.md) (Git blob `6d59ab8cfab3f35a657efe1a5d29f73fb4111401`).

## Original mathematical argument (verbatim)

Use temporal-kernel convention
$$K(x,y)=\int \exp\{\beta\sum_\ell\operatorname{ReTr}(x_\ell V_{\ell^+}y_\ell^{-1}V_{\ell^-}^{-1})/N\}\,dV.$$
Changing terminal links in $A$ changes at most $|A|$ temporal factors; normalized traces lie in $[-1,1]$. The pointwise ratio before integration lies in $[e^{-2\beta|A|},e^{2\beta|A|}]$; positivity preserves this bound through integration and the multiplication defining $T^b(x,y)/D(y)$. The terminal spatial and ground-state factors cancel in the reverse conditional density $X\mid Y=y$ after normalization. Two terminal configurations with equal complement therefore have normalized reverse density ratio bounded below by $e^{-4\beta|A|}$. Averaging over $Y_A\mid C$ yields
$$Q(dx\mid Y=y)\ge\epsilon_A Q(dx\mid C=c),\qquad \epsilon_A=e^{-4\beta|A|}.$$
Subtracting the independent component leaves a Markov kernel with the same conditional marginal on average; its conditional expectation is an $L^2$ contraction. Consequently $r_A(c)\le1-\epsilon_A$ and
$$D_A\ge(2\epsilon_A-\epsilon_A^2)d_A.$$
This is an actual finite-cutoff inequality for the stated ungauge-fixed kernel convention. It deteriorates as beta or block size grows and is not a continuum-uniform influence estimate.

## Numbered hypotheses / proof targets

- [R2.H90](hypotheses/R2.H90.md)
