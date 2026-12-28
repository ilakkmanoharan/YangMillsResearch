# W5-54.R1 — 2. R1: compact-time filter

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/05-continuum-correlations/lemmas/W5-54/packet/manuscript.md) (Git blob `a7ba9ff9db991cead89037018f51b9b7b64ae3b8`).

## Original mathematical argument (verbatim)

For a centered $F_a$ of nonzero variance in $L^2(\pi_a)$, let $n=\lceil T/a\rceil$ for fixed $T>0$, and define $G_a=n^{-1}\sum_{j=0}^{n-1}P_a^j F_a$. Gauge invariance, centering and $L^p$ contraction for $p\ge1$ hold by the Markov property and stationarity. The average involves only $0\le ja<T$, unlike an infinite resolvent tail. In Euclidean positive-time matrix elements it can be represented by insertions at these times; this alone does not identify it with a single-time local field.

Let $x=1-\lambda\in[0,1]$ and $g_n(\lambda)=n^{-1}\sum_{j=0}^{n-1}\lambda^j$. Since $0\le g_n\le1$ and $n x g_n=1-\lambda^n\le1$,
$$xg_n^2\le 1/n.$$
By spectral calculus
$$\langle G_a,(I-P_a)G_a\rangle\le\|F_a\|^2/n\le (a/T)\|F_a\|^2.$$
This is a genuine finite-cutoff energy bound, with no nonvanishing assumption other than defining the observable.

## Numbered hypotheses / proof targets

- [R1.H90](hypotheses/R1.H90.md)
- [R1.H1](hypotheses/R1.H1.md)
- [R1.H101](hypotheses/R1.H101.md)
