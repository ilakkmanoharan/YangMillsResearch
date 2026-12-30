---
title: "W6-D1.R3.H13T-B.R1: Conditional Bennett control of projected temporal block scores"
author: "Ilakkuvaselvi Manoharan — Independent Researcher, Naperville, Illinois, USA; ORCID 0009-0008-8073-5416; substantial AI-assisted research"
date: "29 December 2026 CT"
---


## Abstract

A deterministic disjoint-block likelihood average obeys a one-sided exponential bound from conditional variances and upper ranges. Conditional projection preserves the bound; no independence is required.



## Context

The finite stationary transfer construction and row-score projection are inherited from [H13T-A review PR #95](https://github.com/ilakkmanoharan/YangMillsResearch/pull/95), exact head 1c1326ac7609de862a168b519f5aa7e5a01b4aab. Conditional bounded-increment Laplace methods are classical (Freedman [1]); we make no novelty claim for Bennett's inequality itself.

## Exact statement and proof

Under a fixed starting slice, let $S_i$ be the positive likelihood for a deterministic disjoint block, measurable at its end and with $E[S_i\mid\mathcal F_{i,\mathrm{start}}]=1$. Write $X_i=S_i-1\le B_i$, $B_i\ge0$, and suppose $E[X_i^2\mid\mathcal F_{i,\mathrm{start}}]\le u_i$. Assume $a_i\ge0$, $\sum_i a_i=1$ are deterministic and $E[S_i\mid X_0,X_b]=r_b$ for each $i$ (the central commuting transfer projection in the predecessor).
For $t\ge0$, $\phi(z)=e^z-1-z$ and $B>0$,


$$e^{tx}-1-tx=t^2 x^2\int_0^1(1-s)e^{stx}\,ds
\le \frac{x^2}{B^2}\phi(tB)\quad (x\le B).$$


The inequality follows from monotonicity in $x$ of the integrand after factoring $x^2$. Taking conditional expectations with $t a_i$ in place of $t$ gives the upper bound $1+u_i\phi(t a_iB_i)/B_i^2$, hence its exponential. If $B_i=0$, the nonpositive conditional mean-zero variable is identically zero, and its contribution is defined as zero.
Since each earlier block ends before the next starts, repeated conditioning eliminates the last factor first, with the same deterministic bound at every step. Conditional Jensen for the projection onto the endpoints yields


$$\log E[e^{t(r_b-1)}]\le
\sum_{i:B_i>0}\frac{u_i}{B_i^2}\phi(t a_i B_i).$$


For $n$ equal complete blocks, $a_i=1/n$, common $u,B$, the right side is $nu\phi(tB/n)/B^2\le (t^2u/2n)e^{tB/n}$. The last inequality follows from the same remainder integral. All statements are for finite positive transfer laws with the specified conditional projections, not independent increments.

## Reproduction and scope

At packet root, run `python3 experiments/check.py` and compare its JSON with `evidence/synthetic-check.json`. Exact finite group projection checks and numerical log-MGF tests supplement, not replace, the derivation. Finite conditional analytic research; independent scientific review and manuscript-specific human approval not recorded. No physical continuum-uniform bound or mass-gap proof. The scalar Lean candidates are unexecuted, with no kernel or axiom verdict. Synthetic tests are not Wilson lattice data.


## References

[1] D. A. Freedman, On tail probabilities for martingales, Ann. Probab. 3 (1975), 100–118. [Paper](https://gwern.net/doc/statistics/probability/1975-freedman.pdf).

[2] I. Manoharan, Conditional temporal-block likelihood estimates for finite Wilson transfer chains (2026), [H13T-A review PR #95](https://github.com/ilakkmanoharan/YangMillsResearch/pull/95), exact head 1c1326ac7609de862a168b519f5aa7e5a01b4aab. Owner research in review, not independent corroboration.

[3] K. G. Wilson, Confinement of quarks, Phys. Rev. D 10 (1974), 2445–2459. [DOI](https://doi.org/10.1103/PhysRevD.10.2445).
