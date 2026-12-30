---
title: "R1: Closed-edge deletion and a nontrivial cocycle surface"
author: "Ilakkuvaselvi Manoharan (Independent Researcher, Naperville, Illinois, USA; ORCID 0009-0008-8073-5416)"
date: "29 December 2026 Central; v0.1"
geometry: margin=0.85in
fontsize: 11pt
---

**Component of W6-D1.R3.H13T-E.** Parent integrates once. Independent review pending.

**Review PR:** [#106](https://github.com/ilakkmanoharan/YangMillsResearch/pull/106); [parent integration #108](https://github.com/ilakkmanoharan/YangMillsResearch/pull/108), [R1 #106](https://github.com/ilakkmanoharan/YangMillsResearch/pull/106), [R2 #107](https://github.com/ilakkmanoharan/YangMillsResearch/pull/107).

## Abstract

Derive a closed-set probability bound in the actual untwisted ferromagnetic spin-bond law and a connected closed witness of transverse area from the seam cocycle.

## 1. Model and provenance

On the three-dimensional periodic cubic spatial lattice $V=(\mathbb Z/L\mathbb Z)^3$, $L\ge3$, let $E$ contain the $3L^3$ positively oriented nearest-neighbor edges (each uniquely represents an undirected edge). The longitudinal direction is coordinate one; the sign $s_e$ equals $-1$ only for an edge wrapping that coordinate from $L-1$ to 0. Its product around each elementary plaquette is $+1$, and along each longitudinal circle is $-1$.

At flat endpoints $U_e=V_e=I$, the SU(2) temporal spin is a unit quaternion $g_x$, uniformly Haar distributed on $S^3$. Its edge interaction is $f_e(g)=\frac{1}{2}\mathrm{ReTr}(g_y g_x^{-1})=g_x\cdot g_y$. For $t=1,s$, put $Z_t=\int\prod_e e^{\beta t_e g_x\cdot g_y}\,d\mu$ with product normalized sphere measure. The prior H13T-D batch [1] defines active bonds $B$ by the positive factors $e^{\beta(1+t_e f_e)}-1$. The good event is that $s$ becomes a vertex coboundary on $B$: $s_{xy}=\eta_x\eta_y$ on $B$ for some vertex signs $\eta_x\in\{\pm1\}$. This is equivalent to absence of an odd seam cycle by spanning tree propagation [1]. We investigate the untwisted joint law $\Pr_1$. Generalized spin-bond representations, nonnegative expansion of sphere spins, and Peierls contour methods are established tools [2--4]; this note isolates their consequence for the specific H13T-D good-mass strategy, not a general novelty claim.

## 2. R1: Closed-edge deletion and topological witness

**H1 (deletion identity and monotonicity).** Let $F\subseteq E$ and $Z_{E\setminus F}$ denote the untwisted partition sum with the interactions on $F$ deleted. Under the actual joint law, given spins the absence probabilities are $e^{-\beta(1+f_e)}$, independently across edges. Integrating after cancellation with the Gibbs density gives the exact identity

$$\Pr_1(F\cap B=\varnothing)=e^{-\beta |F|}\frac{Z_{E\setminus F}}{Z_1}\le e^{-\beta |F|}. $$

To justify monotonicity, expand each exponential for the untwisted model in multidegrees and each dot-product power into coordinate monomials. The series can be integrated termwise, since the absolute series of coordinate monomials is bounded by $\prod_e\exp(\beta\sum_{j=1}^4|g_{x,j}g_{y,j}|)\le e^{\beta|E|}$ by Cauchy--Schwarz and the unit norm. Coefficients are nonnegative. A product sphere moment is zero if any coordinate at a vertex has odd exponent, by reflection symmetry, and nonnegative otherwise. Thus every integrated coefficient is nonnegative. Deleting edges sets their degrees to zero and removes only nonnegative terms, giving $Z_{E\setminus F}\le Z_1$. This step needs flat ferromagnetic endpoints; arbitrary fixed Wilson endpoints can have signed coordinate coefficients.

**H2 (connected closed witness).** Suppose $B$ is good and choose signs $\eta$ as above. Let $F=\{e=(x,y):s_e\eta_x\eta_y=-1\}$, a subset of closed edges. Every elementary primal plaquette has an even number of edges of $F$: multiply its seam signs (product +1) and its vertex factors (each appears twice). Every longitudinal circle contains an odd number of edges of $F$: its seam product is -1 and vertex factors cancel.

Connect two distinct edges of $F$ if they belong to one elementary primal plaquette. These are dual plaquettes sharing a dual edge, but the proof needs no dual-complex formalism. Each component $C$ of this adjacency graph has even intersection with the four edges of each elementary primal plaquette: if a plaquette touches $F$, all its $F$ edges are in the same component. Every longitudinal circle at a fixed transverse coordinate is homologous modulo two to its neighbor: take the strip of $L$ elementary plaquettes between them. The boundaries of the strip cancel the transverse edges in pairs, leaving exactly the two circles. Even local intersection implies equal component intersection parity on neighboring circles, hence on all $L^2$ longitudinal circles. Since $F$ has odd intersection on each, at least one component $C$ has odd intersection on a chosen circle, and therefore on every circle. These circles have pairwise disjoint edges; hence $|C|\ge L^2$. The component consists entirely of closed edges.

## Scope and reproduction

R1.H1 needs flat ferromagnetic endpoints; R1.H2 holds for every good bond graph on the cubic torus. The checked scalar deletion lemma proves the implication given partition monotonicity. Run `python3 experiments/check.py` from the parent packet. The check is a regression only. The [exact scoped Lean audit](https://github.com/ilakkmanoharan/YangMillsResearch/actions/runs/52685819640/job/163050555279) passed; see parent checker receipt; no full geometric or Haar formalization is claimed.

## References

[1] I. Manoharan, H13T-D, [W6-D1 batch PR #105](https://github.com/ilakkmanoharan/YangMillsResearch/pull/105), predecessor owner research in review, exact head 021c5e10edf4b7bf64bd1a6837d0387d6ea0c62b. See also [H13T-C #101](https://github.com/ilakkmanoharan/YangMillsResearch/pull/101). Neither is independent confirmation.

[2] R. G. Edwards and A. D. Sokal, Generalization of the Fortuin-Kasteleyn-Swendsen-Wang representation and Monte Carlo algorithm, Phys. Rev. D 38 (1988), 2009, [doi:10.1103/PhysRevD.38.2009](https://doi.org/10.1103/PhysRevD.38.2009).

[3] C. Benassi and D. Ueltschi, Loop Correlations in Random Wire Models, Commun. Math. Phys., [doi:10.1007/s00220-019-03474-9](https://doi.org/10.1007/s00220-019-03474-9), in particular Section 6 on classical O(N) models.

[4] K. G. Wilson, Confinement of quarks, Phys. Rev. D 10 (1974), 2445, [doi:10.1103/PhysRevD.10.2445](https://doi.org/10.1103/PhysRevD.10.2445).

CC BY 4.0; substantial AI assistance disclosed. No independent review, official upstream acceptance, DOI, or full mass-gap proof claimed.
