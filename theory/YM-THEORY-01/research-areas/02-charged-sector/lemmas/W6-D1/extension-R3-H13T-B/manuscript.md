---
title: "All-order coarse endpoint bounds and the tail barrier for finite Wilson transfer likelihoods"
author: "Ilakkuvaselvi Manoharan — Independent Researcher, Naperville, Illinois, USA; ORCID 0009-0008-8073-5416; substantial AI-assisted research"
date: "29 December 2026 CT"
---


## Abstract

We extend the coarse finite H13T-A endpoint estimate beyond order one using conditional bounded-increment Laplace control, and prove a strict abstract obstruction to obtaining such higher moments from second moments alone. The original refined physical Wilson history and the continuum mass gap remain open.



## Question and context

W6-D1.R3.H13T-B investigates the explicit $p>1$ gap in [H13T-A review PR #95](https://github.com/ilakkmanoharan/YangMillsResearch/pull/95), exact head 1c1326ac7609de862a168b519f5aa7e5a01b4aab. The previous result projects deterministic disjoint-block scores onto their two endpoints. The present two modular component proofs use classical bounded-increment martingale reasoning (Freedman [1]) and elementary density changes; Wilson's gauge-theoretic model [3] is context. No independent comprehensive novelty review has been performed.

## Reduction R1: conditioning, not independence

For disjoint deterministic blocks, require $E[S_i\mid\mathcal F_{i,\mathrm{start}}]=1$, $S_i-1\le B_i$, and conditional centered second moment at most $u_i$. For deterministic nonnegative weights $a_i$ summing to one, exact block projection $E[S_i\mid X_0,X_b]=r_b$ permits application of the Taylor exponential remainder and iterated conditioning:


$$\log E e^{t(r_b-1)}\le\sum_{i:B_i>0}\frac{u_i}{B_i^2}(e^{ta_i B_i}-1-ta_i B_i).$$


R1 establishes this inequality including $B_i=0$, arbitrary gaps, and the equal-block simplification $t^2u e^{tB/n}/(2n)$.

## Reduction R2: change of measure and obstruction

For the uniform central-twist mixture $M_x$ of fixed-start endpoint laws $Q_{g,x}$, $L=dQ_{g,x}/dM_x$ satisfies


$$E_{M_x}L^{-p}=E_{Q_{g,x}}(1/L)^{p+1}.$$


Using $z^{p+1}\le e^{(p+1)(z-1)}$ for $z>0$, convexity over relative twists, and R1 gives all fixed $p>0$ coarse bounds whenever each relative twist has bounded $u/n$ and $B/n$ (or the corresponding group-average exponential is bounded). In the finite H13T-A Wilson setting a sufficient single-step condition is $2\beta d_g\le \log b+C$. It is not a demonstrated physical scaling law.
R2 also constructs a strictly positive reversible four-state translation-invariant kernel, with ratios $1,1,m,1/m$ and rare weight $m^{-2}$. Its chi-square stays at most $1+1/m$, whereas its mixture inverse moment exceeds $2^{-(p+1)}m^{p-1}$, unbounded for $p>1$. This proves that a second-moment-only inference cannot replace a higher-tail estimate in general.

## Evidence, scope and next work

The two companions contain independent reviewable proofs; the parent is their integrated scientific record, not a second claim of novelty. Run `python3 experiments/check.py` to reproduce finite synthetic comparisons. The checker status includes the immutable Lean and Mathlib pins; the scoped scalar candidates are unexecuted. Finite conditional analytic research; independent scientific review and manuscript-specific human approval not recorded. No physical continuum-uniform bound or mass-gap proof. The scalar Lean candidates are unexecuted, with no kernel or axiom verdict. Synthetic tests are not Wilson lattice data.
The next decisive task is tighter physically localized range or conditional tail control beyond the sufficient logarithmic-cut regime, with the required local common-history filtration preserved. In particular no result here establishes the W6-D1 physical uniform budget or the continuum mass gap.


## References

[1] D. A. Freedman, On tail probabilities for martingales, Ann. Probab. 3 (1975), 100–118. [Paper](https://gwern.net/doc/statistics/probability/1975-freedman.pdf).

[2] I. Manoharan, Conditional temporal-block likelihood estimates for finite Wilson transfer chains (2026), [H13T-A review PR #95](https://github.com/ilakkmanoharan/YangMillsResearch/pull/95), exact head 1c1326ac7609de862a168b519f5aa7e5a01b4aab. Owner research in review, not independent corroboration.

[3] K. G. Wilson, Confinement of quarks, Phys. Rev. D 10 (1974), 2445–2459. [DOI](https://doi.org/10.1103/PhysRevD.10.2445).
