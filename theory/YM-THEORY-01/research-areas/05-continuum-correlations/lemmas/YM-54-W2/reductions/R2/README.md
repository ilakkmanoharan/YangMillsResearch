# YM-54-W2.R2 — 3. Spectral nonvanishing

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/05-continuum-correlations/lemmas/YM-54-W2/packet/manuscript.md) (Git blob `3704d1a774f243cc88b6337b0e38752c942e3051`).

## Original mathematical argument (verbatim)

Let $P_a$ be the positive self-adjoint ground transfer, $F_a$ a centered physical unit vector. The spectral theorem gives $C_a(n)=\langle F_a,P_a^nF_a\rangle=\int_{[0,1]}\lambda^n d\eta_a(\lambda)$ for probability $\eta_a$. Nonnegative, nonincreasing, and log-convex by Cauchy–Schwarz, $C_a(n)^2\le C_a(n-1)C_a(n+1)$ for $n\ge1$. If for $n_a=\lceil\tau/a\rceil$ one proves $C_a(n_a)\ge c>0$, then for $m\ge n_a$, Jensen on $x^{m/n_a}$ gives $C_a(m)\ge C_a(n_a)^{m/n_a}\ge c^{m/n_a}$. For smaller $m$, monotonicity gives at least $c$. Thus for $m_a=\lceil t/a\rceil$, fixed $t>0$,
$$\liminf C_a(m_a)\ge c^{\max(1,t/\tau)}.$$
A witness prevents total disappearance of the normalized mode. Mass gap instead requires uniform upper decay of all centered modes; the witness does not prove it.

## Numbered hypotheses / proof targets

- [R2.H90](hypotheses/R2.H90.md)
- [R2.H101](hypotheses/R2.H101.md)
