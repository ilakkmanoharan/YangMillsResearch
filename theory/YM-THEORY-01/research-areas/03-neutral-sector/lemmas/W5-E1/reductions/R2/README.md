# W5-E1.R2 — 3. R2: conditional diagonal, physical energy, and obstruction

**Scope:** Analytical obstruction / scope limitation.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/03-neutral-sector/lemmas/W5-E1/packet/manuscript.md) (Git blob `685aaf6d1c51c93e11f651b8e93a786c7c301af9`).

## Original mathematical argument (verbatim)

For $u\in H_i$, $E[u\mid\mathcal F_{i-1}]=0$. If the conditional maximal correlation between $X$ and $\mathcal F_i$ given $\mathcal F_{i-1}$ is bounded by $r_i$, then
$$\|E[u\mid X,\mathcal F_{i-1}]\|^2\le r_i^2\|u\|^2.$$
Project further onto $X$ to obtain $d_i\le r_i^2$. This uses the conditional law, not an unconditional approximation. Cross-influence is not inferred from the diagonal bounds. Cross entries are the actual transported conditional correlations, and all constants must apply on the common innovation spaces.

If $R\le1-\kappa$ with $0<\kappa\le1$, then for $f\in H$,
$$\langle f,(I-P_a^b)f\rangle\ge(1-\sqrt{1-\kappa})\|f\|^2,$$
by Cauchy--Schwarz. The spectral inequality $1-\lambda^b\le b(1-\lambda)$ ($0\le\lambda\le1$) implies a one-step lower bound divided by $b$. Since $a b\to t$, the physical spectral bound survives refinement if the row loss is uniform. This reasoning does not assume independence, does not average $1/J$ single-site Dirichlet forms, and does not establish the needed row losses.

Counterexample to diagonal-only reasoning: in $\mathbb R^2$ take orthogonal coordinate innovations and $T$ the orthogonal projection onto $(1,1)/\sqrt2$. Both diagonal squared operator norms are $1/2$, but the cross entry is $1/2$ and $T$ has norm one. A uniform diagonal bound by itself is insufficient. This finite operator example is not the Wilson operator.

## Numbered hypotheses / proof targets

- [R2.H90](hypotheses/R2.H90.md)
- [R2.H1](hypotheses/R2.H1.md)
- [R2.H101](hypotheses/R2.H101.md)
- [R2.H102](hypotheses/R2.H102.md)
