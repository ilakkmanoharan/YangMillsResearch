---
title: "Temporal block averaging of central-twist likelihoods"
author: "Ilakkuvaselvi Manoharan — AI-assisted research"
date: "29 December 2026"
version: "v0.2 review repair"
---

## Abstract

For the finite stationary Wilson transfer lift of H13T, exact temporal Haar integration identifies the projected strip likelihood. Deterministic disjoint intervals yield centered row scores with zero mixed moments and a common outer-endpoint conditional expectation. This provides a harmonic-budget bound on the projected variance; it does not bound the original raw score or prove physical uniformity.

## Background and relationship to prior work

Wilson [1] provides the gauge-invariant Euclidean lattice setting. We use the finite stationary ground-state transfer lift of H13T [3], specifically its center-symmetry preservation of the ground-state law, strip-wise Haar integration, and exact cut pushforward. That owner research is a dependency rather than independent corroboration. The variance and reversible-chain arguments use standard conditional expectation, Jensen, Cauchy–Schwarz, and Markov mixing ideas; see [2] for the general finite Markov-chain framework. We do not assert novelty for those tools or for the conventional Wilson action. The contribution here is the particular finite projected block-likelihood comparison and its stated conditional application; novelty beyond the identified predecessor is not independently established.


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

## Reproducibility

From the root of this packet run `python3 experiments/block_score_check.py > /tmp/h13ta-replay.json` and `cmp /tmp/h13ta-replay.json evidence/block-score-check.json`. Standard-library Python fractions, no data download. The existing output is exact synthetic finite Markov matrix evidence (7 models, 1,075 row projections, 493 conditional orthogonality identities, 153 weighted bounds, 63 stationary bounds, 102 minorization checks, 204 coarse inverse checks, 5 abstract obstruction checks). These are not simulated or observed SU(2) lattice data. The replay was reproduced byte-for-byte on 29 December 2026 CT. Run the supplied renderer with `sh render.sh` (Python, Matplotlib, Pillow, ReportLab, DejaVu Serif fonts); the pinned Lean command is documented separately in CHECKER_STATUS.md and has not run.


## References

[1] K. G. Wilson, Confinement of quarks, Physical Review D 10 (1974), 2445–2459. [DOI and publisher abstract](https://doi.org/10.1103/PhysRevD.10.2445).

[2] D. A. Levin and Y. Peres, with contributions by E. L. Wilmer, Markov Chains and Mixing Times, second edition (2017). [Author's book page](https://pages.uoregon.edu/dlevin/MARKOV/).

[3] I. Manoharan, W6-D1.R3.H13T, Relocatable center twists and exact cut-score decorrelation for the finite Wilson transfer law (2026), [pinned source](https://github.com/ilakkmanoharan/YangMillsResearch/blob/a48bed67a810ac62bc3e7af4a0d0f06347f5e005/theory/YM-THEORY-01/research-areas/02-charged-sector/lemmas/W6-D1/extension-R3-H13T/manuscript.md), [review PR #92](https://github.com/ilakkmanoharan/YangMillsResearch/pull/92). Owner research in review; not an independent published result.

Research direction: Ilakkuvaselvi Manoharan, Independent Researcher, Naperville, Illinois, USA; ORCID 0009-0008-8073-5416. Substantial AI-assisted derivation, coding and manuscript. Independent scientific review and manuscript-specific human approval not recorded. CC BY 4.0 manuscript; prepared for review.
