# L5D3-W.R3 — 4. Physical-scale obstruction and an improved target

**Scope:** Analytical obstruction / scope limitation.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/02-charged-sector/lemmas/L5D3-W/packet/manuscript.md) (Git blob `7a1c8185b3d19d7d5b21196267f1ccd091df1ece`).

## Original mathematical argument (verbatim)

With physical duration $\tau$, $b=\lceil\tau/a\rceil$. The desired lower bound is independent of $a$ and volume. At fixed physical transverse lengths, $m=L_{\perp,1}L_{\perp,2}/a^2$. The certified lower bound is at most $b\exp(-2\beta m)$ by Bernoulli's inequality; this tends to zero as $a\to0$ along $\beta(a)\to\infty$. This concerns the *lower-bound certificate*, not an upper bound on the actual spectral gap. It does not show that Yang–Mills is gapless.

A sharper endpoint certificate can be measured on any fixed physical-duration transfer $P^b$. Let $p_b(U,V)$ denote its density relative to $\pi(dV)$ (strictly positive at finite cutoff), and set
$$c_b(U)=\int\min_{z\in Z}p_b(U,R_zV)\,\pi(dV).$$
The minimum defines a nonnegative center-invariant subkernel $J\le P^b$, with row mass $c_b(U)$. Both kernels are symmetric in $\pi$, since equivariance and taking all $z$ give $j(U,V)=j(V,U)$. The operator $J$ annihilates $H_\chi$ for $\chi\ne1$. If $\inf_U c_b(U)\ge\kappa>0$, then the symmetric remainder $P^b-J$ has row and column sums at most $1-\kappa$, so its $L^2$ norm is at most $1-\kappa$ by Schur's test. The charged gap is at least $\kappa$. This is an integrated overlap condition on actual time-block kernels; it can be strictly weaker than uniform pointwise density ratios. A direct holonomy path estimate with uniformly bounded weighted congestion from the predecessor is an alternative. Neither a uniform $\kappa$ nor uniform congestion is proved on the running-coupling trajectory.

## Numbered hypotheses / proof targets

- [R3.H90](hypotheses/R3.H90.md)
- [R3.H101](hypotheses/R3.H101.md)
