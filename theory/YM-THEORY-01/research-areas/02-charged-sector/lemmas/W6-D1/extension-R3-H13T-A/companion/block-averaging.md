---
title: "Temporal block averaging of central-twist likelihoods"
author: "Ilakkuvaselvi Manoharan — AI-assisted research"
---

## R1. Exact endpoint likelihood and conditional orthogonality

Assume a finite stationary Wilson transfer chain with strictly positive symmetric transfer kernel K, positive normalized ground state h, eigenvalue lambda, and invariant law pi with density h squared. Let R be a spatial central cocycle action commuting with the transfer operator and preserving h and pi. The ground-state transition has density k relative to pi. Let b be a positive integer. Denote the density of its ell-step transition by k_ell. The row likelihood of a central twist g is

$$r_{\ell,g}(x,y)=k_\ell(x,R_g^{-1}y)/k_\ell(x,y).$$

Its centered conditional variance is

$$U_{\ell,g}(x)=\int k_\ell(x,y)(r_{\ell,g}(x,y)-1)^2\,d\pi(y).$$

Write u_ell for its essential supremum over x, and v_ell for its stationary average. These quantities are for projected likelihoods, not the raw H13T cut score.

## H1. Temporal Haar integration

On one Wilson time strip, write the transfer kernel as K(x,y)=w(x)w(y)A(x,y), where w is the spatial Wilson half-weight and A is the Haar integral over temporal links of the temporal Wilson weight. The raw center-cut factor F multiplies this temporal weight by the twist of precisely the affected plaquettes. Since the spatial factors and ground state are invariant under R, dividing the twisted integral by the untwisted integral gives exactly r_1. In detail:

$$E[F\mid x,y]=A(x,R_g^{-1}y)/A(x,y)=r_{1,g}(x,y).$$

This also holds conditioned on the full spatial slice skeleton because temporal links in different strips are conditionally independent. Integrating all intermediate spatial slices in an ell-step interval yields r_ell: a cut can be placed at any internal transition since the twist and transfer commute. This is exact, with no expansion in beta and no discarded residual temporal variables.

## H2. Disjoint temporal block estimate

Choose disjoint positive-length time intervals of lengths ell_i inside b steps (gaps allowed). On each interval let S_i be the block likelihood r_ell_i at its endpoints. Its conditional expectation given the Markov history through the block start is one: the twisted transition is a probability. Thus the centered S_i are pairwise orthogonal, including under the law started at any fixed x. Integrating a single twisted transition across the remaining intervals and gaps gives

$$E[S_i\mid X_0,X_b]=r_{b,g}(X_0,X_b).$$

This follows from the convolution identity P^s P^ell R P^t=P^b R, for s+ell+t=b. It is valid under the fixed-start law as well as stationarity. For deterministic weights w_i summing to one, conditional Jensen and orthogonality give

$$v_{b,g}\leq\sum_i w_i^2 v_{\ell_i,g},\qquad u_{b,g}\leq\sum_i w_i^2 u_{\ell_i,g}.$$

For positive upper budgets C_i, minimizing the quadratic by Cauchy-Schwarz gives weights proportional to inverse C_i, and upper bound the reciprocal of the sum of reciprocals. A zero budget can be used alone and forces zero endpoint variance. With n equal blocks of length ell, the bound is u_b at most u_ell/n, and the corresponding v bound holds with v_ell. The remainder need not be revealed. In particular the stationary or row variance decreases with block length, and u_b is at most u_1/b. These estimates hold even when row conditional variances differ between starts; only the supremum is used in the row version.

## H3. What the block estimator does not show

Temporal integration is Rao-Blackwellization. A small projected score variance does not imply a small raw score variance. Consequently even a future uniform bound on u_b would not prove the original raw v_g(a)/b(a) condition. It could instead prove a coarser conditional inverse-moment criterion. The separate Wilson-budget companion gives that implication and its limitations.

## Scope

Finite analytic proof subject to the specified stationary transfer assumptions; no continuum-uniform Wilson estimate, no mass-gap claim. The exact synthetic tests exercise reversible finite matrices, not the physical SU(2) transfer integral. Lean candidates are scalar reductions only and are unexecuted.
