# ym-gr-01.R2 — 3. Theorem B: quantitative perturbation control

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/EYM-THEORY-01/research-areas/01-classical-curvature/lemmas/ym-gr-01/packet/manuscript.md) (Git blob `19c72528fcb514393349d6b888d74b8eabea593b`).

## Original mathematical argument (verbatim)

Compare $X$ and $Y$ on a common measured domain $\Omega$, using an isometric fiber identification and matched frames. Let $\|\cdot\|_2$ denote the $L^2$ field norm. Pointwise,

$$|\rho(X)-\rho(Y)|\le K(\|X\|+\|Y\|)\|X-Y\|/2.$$

Proof: polarize the squared norm as $\langle X+Y,X-Y\rangle$ and apply Cauchy–Schwarz. Integrating and applying integral Cauchy–Schwarz gives

$$\|\rho(X)-\rho(Y)\|_1\le K(\|X\|_2+\|Y\|_2)\|X-Y\|_2/2.$$

For each spatial bilinear contraction, expand $\langle X_i,X_j\rangle-\langle Y_i,Y_j\rangle=\langle X_i-Y_i,X_j\rangle+\langle Y_i,X_j-Y_j\rangle$. The same products bound the component error (a conservative constant $3K/2$ for $T_{ij}$, $2K$ for flux components). Thus strong $L^2$ convergence with uniformly bounded field norms implies $L^1$ component convergence of $T$, in the matched setting. Arbitrary changing metrics require separate frame, measure, and inverse-metric errors. Weak $L^2$ convergence alone is insufficient: oscillating fields may retain quadratic energy.

## Numbered hypotheses / proof targets

- [R2.H90](hypotheses/R2.H90.md)
