# W6-D1.R2 — 3. R2: entropy alone gives common mass

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/02-charged-sector/lemmas/W6-D1/packet/manuscript.md) (Git blob `7b2fa668dc8112096ff93d726ee3ebf00c3e979c`).

## Original mathematical argument (verbatim)

Let $C$ have density $\min_g L_g$ relative to M, and $\alpha=C(1)$. Define $D_g=D(M\|Q_g)=E_M[-\log L_g]$. Suppose these are finite.

**Theorem 2.** $\alpha\ge m^{-(m-1)}\exp(-\sum_g D_g)$.

Proof. On every endpoint choose an index attaining the minimum. The remaining m-1 likelihoods are at most m, so $\prod_g L_g\le m^{m-1}\min_g L_g$. Integrate and apply Jensen to the exponential of $\sum_g\log L_g$. Also, under the stated integrability, the log likelihood telescopes and gives $D_g=\sum_j E_M[-\log r_{g,j}]$ with each summand nonnegative by conditional Jensen. Thus a uniform **expected** conditional entropy budget suffices for common mass, without uniform inverse moments. Combine with the independent neutral contraction theorem in W6-E1.

This weakening is strict: put M mass 1/n on A and 1-1/n outside A, and $L_1=e^{-n}$ on A, $L_1=(1-e^{-n}/n)/(1-1/n)$ otherwise; let $L_2=2-L_1$. For n at least 3 these are positive densities bounded by 2 and average to 1. Their mean entropies stay bounded while $E_M L_1^{-p}\ge e^{pn}/n$ diverges. The negative-log tails need not be uniformly integrable. This abstract mixture need not originate from a Wilson twist.

## Numbered hypotheses / proof targets

- [R2.H90](hypotheses/R2.H90.md)
- [R2.H1](hypotheses/R2.H1.md)
- [R2.H101](hypotheses/R2.H101.md)
- [R2.H102](hypotheses/R2.H102.md)
