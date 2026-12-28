# YM-54-W4.R1 — 2. Energy theorem

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/05-continuum-correlations/lemmas/YM-54-W4/packet/manuscript.md) (Git blob `099c8d7eb0117081221dce49be77fd9f627cd0f8`).

## Original mathematical argument (verbatim)

Let $x=1-\lambda$ for $\lambda\in[0,1]$ and let $\mu_{F_a}$ be the spectral measure of total mass $\|F_a\|^2$. Spectral calculus gives
$$\|G_a\|^2=\int\frac{a^2}{(a+x)^2}\,d\mu_{F_a},\qquad
\langle G_a,(I-P_a)G_a\rangle=\int\frac{xa^2}{(a+x)^2}\,d\mu_{F_a}.$$
Since $(a+x)^2\ge4ax$, we obtain the unconditional bound
$$\langle G_a,(I-P_a)G_a\rangle\le(a/4)\|F_a\|^2.$$
If $\|F_a\|^2\le V$ and $\|G_a\|^2\ge v>0$, this implies the requested energy estimate with $M=V/(4v)$:
$$\langle G_a,(I-P_a)G_a\rangle\le Ma\|G_a\|^2.$$

## Numbered hypotheses / proof targets

- [R1.H90](hypotheses/R1.H90.md)
- [R1.H101](hypotheses/R1.H101.md)
