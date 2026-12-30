---
title: "R2: Winding and cut bounds for all finite time-block rows"
author: "Ilakkuvaselvi Manoharan (Independent Researcher, Naperville, Illinois, USA; ORCID 0009-0008-8073-5416)"
date: "29 December 2026 CT; v0.1"
geometry: margin=0.86in
fontsize: 11pt
---

**ID:** W6-D1.R3.H13T-D.R2. Depends on R1 in this packet, with exact source and stack registration recorded at integration. Substantial AI-assisted derivation and writing.

## Abstract and background

A negative cycle for a longitudinal center seam must wind around the torus. We bound its independent-bond probability both by simple-cycle counting and by the necessity of crossing every longitudinal cut. The resulting common-good-mass estimate holds for arbitrary fixed endpoints of the finite transfer kernel, then for every temporal block. Related percolative control methods are longstanding [2,3]. We use the finite transfer representation of [4], not a continuum limit.

## R2.H1. Winding cycle probability

Assume a periodic $d$-dimensional rectangular nearest-neighbor simple graph with each side at least three; longitudinal length $L$, cross-section $A$, $N=AL$. The twist signs are minus on edges crossing the longitudinal seam. Traversing a cycle on the torus lifts the longitudinal coordinate to integers, incrementing by $+1,-1,0$ according to the step, with the convention of periodic wrap. Its net displacement is $wL$ for some integer $w$. The parity of the number of seam crossings equals the parity of $w$: the signed seam crossing number equals $w$, and sign is immaterial modulo two. Therefore a negative cycle has odd $w$, hence at least $L$ edges.

For independent active bonds of probability $p$, a particular simple cycle of length $k$ is fully active with probability $p^k$. For each length, the number of possible oriented cycles is bounded above by the number of nonbacktracking directed walks: at most $N(2d)(2d-1)^{k-1}$, since the first direction has $2d$ options and later steps exclude the previous reverse edge. This overcounts paths and cycles, which is harmless for an upper bound. The event of a negative cycle is a union over these cycles, all lengths $k\ge L$. With $\rho=(2d-1)p<1$, union bound and geometric sum give

$$ \Pr(\mathrm{bad})\le \sum_{k\ge L}N(2d)(2d-1)^{k-1}p^k=\frac{2dN}{2d-1}\frac{\rho^L}{1-\rho}. $$

No independence between cycles is needed; only independence among distinct edges of a given simple cycle.

## R2.H2. All-coupling longitudinal cut bound

The $L$ cuts between successive longitudinal slices each contain $A$ distinct edges. For any cut, the signed crossing number of a closed lifted cycle is the same winding number: shifting the origin of the longitudinal coordinate to that cut leaves the total displacement unchanged. Thus every odd-winding cycle crosses every cut. The edge sets of these cuts are disjoint, including for $L=3$. Under the product bond law, independence across cut edge sets implies

$$ \Pr(\mathrm{bad})\le [1-(1-p)^A]^L. $$

R1 has $p=1-e^{-2\beta}$, so this bound is $[1-e^{-2\beta A}]^L\le e^{-L e^{-2\beta A}}$ for finite $\beta\ge0$. It is strictly below one. Take $\epsilon$ as the minimum of this bound and the finite cycle bound when $\rho<1$; otherwise retain the cut bound. R1 gives $1-\epsilon\le Z_s/Z_1\le (1-\epsilon)^{-1}$ for *all* fixed endpoints. On cubes for fixed $\rho<1$ the cycle term vanishes exponentially up to the polynomial $N$. On long thin tori, if $L e^{-2\beta A}\to\infty$, the cut term vanishes even for some increasing $\beta$ (e.g. fixed $A$ and $\beta=(\log L)/(4A)$). Neither regime controls increasing $\beta$ on a growing cube.

## R2.H3. Actual transfer rows and inverse moments

The positive stationary Wilson kernel in [4] uses $h(RV)=h(V)$ and the spatial plaquette action is invariant under the center cocycle $R$. Consequently for one step $r_1(U,V)=k_1(U,RV)/k_1(U,V)=Z_s(U,V)/Z_1(U,V)$. Write $a=1-\epsilon$. Then $a k_1(U,V)\le k_1(U,RV)\le a^{-1} k_1(U,V)$ pointwise.

For $m>1$ multiply this last-step bound at $(W,V)$ by $k_{m-1}(U,W)\ge0$ and integrate in $W$ relative to $\pi$, the stationary ground-state law. The semigroup property yields $a k_m(U,V)\le k_m(U,RV)\le a^{-1} k_m(U,V)$. This establishes the same ratio bound for all integer $m\ge1$. No step-count penalty occurs, and all rows are positive. The center invariance of $\pi$ implies $\mathbb E_{Q_U}r_m=\int k_m(U,RV)\,d\pi(V)=1$, where $Q_U(dV)=k_m(U,V)d\pi(V)$. Thus $\mathbb E_{Q_U}r_m^{-q}\le a^{-q}$ for $q\ge0$.

For order one, $(r-a)(a^{-1}-r)\ge0$ yields $r^2-(a+a^{-1})r+1\le0$. Because $r>0$, division gives $r^{-1}\le a+a^{-1}-r$. Integrating and using mean one gives

$$ \mathbb E_{Q_U}r_m^{-1}\le a+a^{-1}-1=1+\frac{(1-a)^2}{a}. $$

That is $1+\epsilon^2/(1-\epsilon)$; the chord step is elementary and may be reused from bounded-likelihood analysis, not independent novelty. The actual geometric input is the common bond mass and winding estimate.

The entire derivation concerns finite endpoint row marginals. It makes no assertion about pathwise fine-history conditioning, cutoff-uniform row range in physical weak coupling, or a continuum mass gap. Strong-coupling cubic screening and thin-torus asymptotics are the explicit regimes. Run `python3 experiments/check.py` for exact graph/subgroup regressions and illustrative scalar tests; no SU(2) Gibbs data are generated. The scalar chord WilsonWinding.inverse_chord passed the exact [Lean audit](https://github.com/ilakkmanoharan/YangMillsResearch/actions/runs/52681769819/job/163037311919) with permitted axioms; full formalization of topology, Haar integration, semigroup and expectations remains open.

## References

[1] K. G. Wilson (1974), [DOI](https://doi.org/10.1103/PhysRevD.10.2445).

[2] R. G. Edwards and A. D. Sokal (1988), [DOI](https://doi.org/10.1103/PhysRevD.38.2009).

[3] J. van den Berg and C. Maes (1994), [DOI](https://doi.org/10.1214/aop/1176988728).

[4] I. Manoharan, [H13T #92](https://github.com/ilakkmanoharan/YangMillsResearch/pull/92), [H13T-B #98](https://github.com/ilakkmanoharan/YangMillsResearch/pull/98), [H13T-C #101](https://github.com/ilakkmanoharan/YangMillsResearch/pull/101), owner research dependencies in review.

CC BY 4.0; substantial AI assistance disclosed. Independent scientific review not recorded.
