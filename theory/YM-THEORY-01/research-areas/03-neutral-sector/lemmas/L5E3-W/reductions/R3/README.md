# L5E3-W.R3 — 4. Time-transfer decay without a randomized one-block loss

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/03-neutral-sector/lemmas/L5E3-W/packet/manuscript.md) (Git blob `c879ae666c7abf96e2fe6aab500fdf5292303f9c`).

## Original mathematical argument (verbatim)

Fix one temporal slice of spatial links, with values $x$ versus $x'$. In a periodic temporal box of length $N>2t$, condition the Gibbs measures on these two values. Couple heat-bath dynamics on the remaining links as above, starting each marginal in its stationary conditional Gibbs law. Let $p_i^{(n)}$ be mismatch probabilities after $n$ random link updates among $M'$ unfixed links. With $C'$ the submatrix and $b_i=\sum_{j\text{ fixed}} C_{ij}1_{x_j\ne x'_j}$,
$$p^{(n+1)}\le ((1-1/M')I+C'/M')p^{(n)}+b/M'.$$
The matrix on the right has row sum at most $1-(1-\rho)/M'$. Iteration gives a bound in the limit by $\sum_{k\ge0}(C')^k b$. Coupled marginals stay stationary; the bound holds for expectation differences by the coupling inequality. Every path from a spatial link at time $t$ to a fixed spatial link at time zero has at least $t$ shared-plaquette adjacency steps, since each such step changes the base time coordinate by at most one on the temporal circle. The contribution at a given path length $k$ is at most $\rho^k$ by the row bound. Hence every target-link mismatch bound is at most $\rho^t/(1-\rho)$. For bounded $f$ of a spatial slice with $M_s$ links,
$$\operatorname{osc}_{x}\mathbb E[f(U_t)\mid U_0=x]\le 2\|f\|_\infty M_s\rho^t/(1-\rho).$$
For complex functions interpret oscillation as maximum difference of expectations. This is uniform in temporal length; taking $N\to\infty$ at fixed spatial volume gives the ground-state transfer covariance bound
$$|\langle f,P^t f\rangle_\pi|\le 2\|f\|_\infty^2 M_s\rho^t/(1-\rho)$$
for bounded centered physical $f$. The prefactor can grow with spatial volume; the exponential rate need not. By the same spectral-band contradiction and density argument as Section 3, for every spatial volume
$$\|P|_{1^\perp}\|\le\rho,\qquad \langle f,(I-P^b)f\rangle_\pi\ge(1-\rho^b)\|f\|^2.$$
For $\beta=0$, the transfer resamples uniform links, and the conclusion follows directly. Neutral restrictions and center-equivariant compressions inherit this inequality. This elementary strong-coupling result gives a scale-independent physical-duration bound when $\beta$ stays strictly below $1/18$ (not the desired continuum trajectory). For any product $S$ of conditional projections, $I-S^*S\le I$, so physical form comparison holds with $\kappa=1-\rho^b$; no claim of exact conflict locality for the ground marginal is needed here.

## Numbered hypotheses / proof targets

- [R3.H90](hypotheses/R3.H90.md)
- [R3.H101](hypotheses/R3.H101.md)
