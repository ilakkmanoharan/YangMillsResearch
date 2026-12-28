# L5C2.R2 — 3. Entropy-chain sufficient criterion (C2-R)

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/01-labels-and-affinity/lemmas/L5C2/packet/manuscript.md) (Git blob `4be95d6c7fe9781ce25c86725dda9b514c745a88`).

## Original mathematical argument (verbatim)

For positive finite nested projections $p_j,q_j$ of the actual pair laws, define $D_j=\sum_x p_j(x)\log[p_j(x)/q_j(x)]$. On a parent cell $x$, let $D_j^{\rm child}(x)$ be the relative entropy of conditional child laws. Directly expand the logarithm of the parent marginal times conditional likelihood; summing gives
$$D_{j+1}=D_j+\sum_x p_j(x)D_j^{\rm child}(x).$$
If the level-zero laws coincide then $D_0=0$. Write $L=\log(p_J/q_J)$. Jensen's inequality for the exponential gives
$$A_J=E_{p_J}e^{-L/2}\ge e^{-D_J/2}.$$
Consequently a uniform bound $\sum_j E_{p_j}D_j^{\rm child}\le K$ implies $A_J\ge e^{-K/2}$. The entropy weight is the current untwisted parent, unlike the midpoint budget in L5C1. This criterion is only sufficient; high entropy can coexist with positive affinity.

If a finite prefix has affinity $\eta>0$, then for remaining levels it suffices to control $\sum_j E_{\omega_j}(1-r_j)\le1-\delta$ using the exact midpoint factors of L5C1. The final lower bound is $\eta\delta$. Neither small marginal variances nor fixed-mesh positivity supplies the required tail bound. In particular in C2-O the per-coordinate entropy equals $(3/5)\log4$, which accumulates linearly despite uniformly gapped dynamics.

## Numbered hypotheses / proof targets

- [R2.H90](hypotheses/R2.H90.md)
- [R2.H101](hypotheses/R2.H101.md)
