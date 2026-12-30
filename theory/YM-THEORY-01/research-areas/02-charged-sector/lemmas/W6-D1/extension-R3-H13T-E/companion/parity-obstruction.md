---
title: "R2: Area-counting obstruction and signed current parity"
author: "Ilakkuvaselvi Manoharan (Independent Researcher, Naperville, Illinois, USA; ORCID 0009-0008-8073-5416)"
date: "29 December 2026 Central; v0.1"
geometry: margin=0.85in
fontsize: 11pt
---

**Component of W6-D1.R3.H13T-E.** Parent integrates once. Independent review pending.

**Review PR:** [#107](https://github.com/ilakkmanoharan/YangMillsResearch/pull/107); [parent integration #108](https://github.com/ilakkmanoharan/YangMillsResearch/pull/108), [R1 #106](https://github.com/ilakkmanoharan/YangMillsResearch/pull/106), [R2 #107](https://github.com/ilakkmanoharan/YangMillsResearch/pull/107).

## Abstract

Count connected closed witnesses to show common-good-mass screening fails at flat endpoints as coupling and cubic volume increase; isolate a different exact signed parity representation.

## 1. Model and provenance

On the three-dimensional periodic cubic spatial lattice $V=(\mathbb Z/L\mathbb Z)^3$, $L\ge3$, let $E$ contain the $3L^3$ positively oriented nearest-neighbor edges (each uniquely represents an undirected edge). The longitudinal direction is coordinate one; the sign $s_e$ equals $-1$ only for an edge wrapping that coordinate from $L-1$ to 0. Its product around each elementary plaquette is $+1$, and along each longitudinal circle is $-1$.

At flat endpoints $U_e=V_e=I$, the SU(2) temporal spin is a unit quaternion $g_x$, uniformly Haar distributed on $S^3$. Its edge interaction is $f_e(g)=\frac{1}{2}\mathrm{ReTr}(g_y g_x^{-1})=g_x\cdot g_y$. For $t=1,s$, put $Z_t=\int\prod_e e^{\beta t_e g_x\cdot g_y}\,d\mu$ with product normalized sphere measure. The prior H13T-D batch [1] defines active bonds $B$ by the positive factors $e^{\beta(1+t_e f_e)}-1$. The good event is that $s$ becomes a vertex coboundary on $B$: $s_{xy}=\eta_x\eta_y$ on $B$ for some vertex signs $\eta_x\in\{\pm1\}$. This is equivalent to absence of an odd seam cycle by spanning tree propagation [1]. We investigate the untwisted joint law $\Pr_1$. Generalized spin-bond representations, nonnegative expansion of sphere spins, and Peierls contour methods are established tools [2--4]; this note isolates their consequence for the specific H13T-D good-mass strategy, not a general novelty claim.

## 3. R2: Weak-coupling obstruction and alternative parity target

**H1 (connected-set counting).** In the graph of all primal edges with adjacency given by sharing a plaquette, each edge lies in four plaquettes, each with three other edges. The degree is at most $D=12$. A connected set of $m\ge1$ vertices containing a fixed root admits a rooted spanning tree. Deterministically choose one tree and order its branches; a depth-first traversal is a walk of exactly $2(m-1)$ steps. Its visited set recovers the connected set. Thus at most $D^{2(m-1)}$ sets of size $m$ contain a specified root. Any connected set of size at least $m$ has a connected subset of exactly $m$ (take a rooted tree and remove leaves until the desired size).

Put $m=L^2$. The good event is covered by the existence of such a connected all-closed set of exactly $m$ edges. There are at most $3L^3 D^{2(m-1)}$ witness sets, counting each at least once by a root. The finite union bound with R1.H1 and R1.H2 yields

$$\boxed{\Pr_1(\mathrm{good})\le\min\{1,\ 3L^3\,12^{2(L^2-1)}e^{-\beta L^2}\}.}$$

For any $L\to\infty$ and $\beta(L)\to\infty$, the logarithm of the nontrivial bound is $\log(3L^3)-2\log12-(\beta-2\log12)L^2\to-\infty$. Therefore $\Pr_1(\mathrm{bad})\to1$ in the actual joint law. Even fixed $\beta>2\log12$ suffices. In the notation of H13T-D, $C/M_1=\Pr_1(\mathrm{good})\to0$; in particular, a uniform lower bound $a>0$ on both $C/M_t$ for all endpoint pairs and this scaling is impossible. The obstruction applies to that **specific common-good-mass approach**, not to the sought likelihood budget itself, nor to the mass gap. It provides neither a lower free-energy gap nor a positive measure of a neighborhood of flat endpoints uniform in cutoff. No estimate of $C/M_s$ follows here.

**H2 (signed parity representation).** Use instead the nonnegative integrated coordinate expansion of R1.H1, with nonnegative weights $a_\nu$ indexed by all edge-coordinate powers $\nu=(n_{e,j})$. Set $n_e=\sum_j n_{e,j}$. Their absolute sum is finite and $\sum_\nu a_\nu=Z_1>0$. In the twisted integral the same term acquires factor $\prod_e s_e^{n_e}$. With $P(\nu)=a_\nu/Z_1$, let $p_{\mathrm{odd}}=P(\sum_{e\text{ on seam}} n_e\equiv1\pmod 2)$. Exact cancellation gives

$$\frac{Z_s}{Z_1}=1-2p_{\mathrm{odd}}>0,\qquad 0\le p_{\mathrm{odd}}<\tfrac{1}{2}.$$

The positivity is from the original exponential integral, not a quantitative lower bound on parity imbalance. Each nonzero term has even incident multiplicity for each coordinate at every vertex, by reflection symmetry. The total mod-two current is consequently an even subgraph; its seam parity records winding. This is a distinct representation from the positive Bernoulli-like auxiliary bond law. The fact that almost all active bond graphs are bad cannot be substituted for $p_{\mathrm{odd}}$, and does not imply $Z_s/Z_1\to0$.

A precise follow-up is to bound the parity imbalance $1-2p_{\mathrm{odd}}$ along joint weak-coupling scaling without assuming the desired mass gap. Another is to bound actual row-weighted likelihood tails beyond the flat endpoints. The refined physical filtration and final gauge reveal remain separate obligations.

## Scope and reproduction

This component assumes R1.H1 and R1.H2 of the same packet (closed event probability at most exp(-beta times cardinality), good event forces a connected witness of size at least L squared). The finite weighted union bound and scalar parity identity passed the exact scoped Lean audit; the physical ratio remains open. Run `python3 experiments/check.py` from the parent packet. The check is a regression only. The [exact scoped Lean audit](https://github.com/ilakkmanoharan/YangMillsResearch/actions/runs/52685819640/job/163050555279) passed; see parent checker receipt; no full geometric or Haar formalization is claimed.

## References

[1] I. Manoharan, H13T-D, [W6-D1 batch PR #105](https://github.com/ilakkmanoharan/YangMillsResearch/pull/105), predecessor owner research in review, exact head 021c5e10edf4b7bf64bd1a6837d0387d6ea0c62b. See also [H13T-C #101](https://github.com/ilakkmanoharan/YangMillsResearch/pull/101). Neither is independent confirmation.

[2] R. G. Edwards and A. D. Sokal, Generalization of the Fortuin-Kasteleyn-Swendsen-Wang representation and Monte Carlo algorithm, Phys. Rev. D 38 (1988), 2009, [doi:10.1103/PhysRevD.38.2009](https://doi.org/10.1103/PhysRevD.38.2009).

[3] C. Benassi and D. Ueltschi, Loop Correlations in Random Wire Models, Commun. Math. Phys., [doi:10.1007/s00220-019-03474-9](https://doi.org/10.1007/s00220-019-03474-9), in particular Section 6 on classical O(N) models.

[4] K. G. Wilson, Confinement of quarks, Phys. Rev. D 10 (1974), 2445, [doi:10.1103/PhysRevD.10.2445](https://doi.org/10.1103/PhysRevD.10.2445).

CC BY 4.0; substantial AI assistance disclosed. No independent review, official upstream acceptance, DOI, or full mass-gap proof claimed.
