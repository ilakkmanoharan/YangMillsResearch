---
title: "R1: A common positive bond mass under a center cocycle"
author: "Ilakkuvaselvi Manoharan (Independent Researcher, Naperville, Illinois, USA; ORCID 0009-0008-8073-5416)"
date: "29 December 2026 CT; v0.1"
geometry: margin=0.86in
fontsize: 11pt
---

**ID:** W6-D1.R3.H13T-D.R1. Substantial AI-assisted derivation and writing. Finite analytical review component; parent integrates once, not a separate external submission.

## Abstract and related work

We isolate an exact shared positive part of the two finite temporal Wilson partition sums. The result is a center-coboundary criterion on each active graph; it does not require the spatial boundaries to be flat or the temporal spin law to factorize. We use a positive-bond expansion, related to the joint spin-bond representation of Edwards and Sokal [2], applied to the actual Wilson temporal integral [1,3].

## R1.H1. Good-subgraph equality

Let $G=(X,E)$ be any finite graph, $s:E\to\{\pm1\}$, and $f_e(g)$ bounded by one in absolute value on $SU(2)^X$ with $f_{xy}(\eta g)=\eta_x\eta_y f_{xy}(g)$. In the Wilson strip, $f_{xy}(g)=(1/2)\operatorname{ReTr}(U_e g_y V_e^{-1}g_x^{-1})$ has these properties for **arbitrary fixed** $U,V$. Product normalized Haar is invariant under every vertex sign change. For $t=1,s$ and $\beta\ge0$, set

$$ Z_t=\int \prod_e e^{\beta t_e f_e(g)}d\mu,\qquad w_e^t=e^{\beta(1+t_e f_e)}-1. $$

Then $w_e^t\ge0$ and $e^{\beta|E|}Z_t=\sum_{B\subset E}W_t(B)$ with $W_t(B)=\int\prod_{e\in B}w_e^t d\mu$. Here and below $B\subset E$ includes $E$ itself. This is a finite distributive identity, no interchange of infinite series.

A subset $B$ is called good if the product of the signs $s$ on every simple cycle of $B$ equals $+1$. We claim this is equivalent to the existence of signs $\eta:X\to\{\pm1\}$ with $s_{xy}=\eta_x\eta_y$ on $B$. The necessity follows by multiplying around a cycle; each vertex sign appears twice. For sufficiency, choose a spanning tree in each connected component and fix the root sign to $+1$. Define the sign of each other vertex as the product of edge signs on its unique tree path from the root. Tree-edge equalities hold by construction. Each nontree edge closes a unique simple cycle with the tree path, so its cycle consistency gives the required equality; isolated vertices are arbitrary. Thus a vertex-sign Haar change of variables transforms $\prod_{e\in B}w_e^s$ exactly to $\prod_{e\in B}w_e^1$. We obtain $W_1(B)=W_s(B)$ for every good subset. In particular the common good mass $C$ is strictly positive because the empty subset has weight one.

For genuinely nontrivial seam cocycles the twist is not a sign change on the whole lattice. The argument deliberately restricts the change of variables to the **active graph**; it does not claim equality on bad subsets.

## R1.H2. Common mass and product domination

Give $(g,B)$ density proportional to $\prod_{e\in B} w_e^t(g)$ relative to product Haar and counting measure on subsets. Summing over $B$ gives the correct temporal law, with normalization $M_t=e^{\beta|E|}Z_t$. Conditional on the spins, subset probabilities factor exactly:

$$ \mathbb P_t(e\in B\mid g)=\frac{w_e^t(g)}{1+w_e^t(g)}=1-e^{-\beta(1+t_e f_e(g))}\le 1-e^{-2\beta}=:p. $$

The denominator is always positive including $\beta=0$. After sampling $g$ from its actual marginal, sample independent $u_e\sim U[0,1]$; let $B$ consist of those with $u_e$ below the conditional activation probability and $B_p$ those with $u_e<p$. This couples $B\subseteq B_p$ without assuming independence of the unconditional active graph. $B_p$ is the ordinary independent bond model. Badness (existence of a negative cycle) is increasing. If $\mathbb P(B_p\text{ bad})\le\epsilon<1$, then $C/M_t=\mathbb P_t(B\text{ good})\ge1-\epsilon=a$, for both twists. Since $C\le M_t$, $aM_1\le C\le M_s$ and $aM_s\le C\le M_1$. Division yields $a\le Z_s/Z_1\le a^{-1}$. These inequalities do not need an order $Z_s\le Z_1$, which would generally be unjustified for arbitrary spatial endpoints.

The proof of R1.H2 is exact and finite; the numerical checks merely exercise special cases. R2 uses the geometric seam to estimate the bad probability and reinsert the spectral normalization. A formal proof of the graph and Haar components is still open. The scalar consequence WilsonWinding.shared_mass_ratio passed the exact [Lean audit](https://github.com/ilakkmanoharan/YangMillsResearch/actions/runs/52681769819/job/163037311919) with permitted axioms; it is transparently narrower than R1.H2. Run `python3 experiments/check.py` from the packet root; the finite Q8 subgroup analogue is not Haar SU(2).

## References

[1] K. G. Wilson (1974), [DOI](https://doi.org/10.1103/PhysRevD.10.2445).

[2] R. G. Edwards and A. D. Sokal (1988), [DOI](https://doi.org/10.1103/PhysRevD.38.2009).

[3] I. Manoharan, [H13T #92](https://github.com/ilakkmanoharan/YangMillsResearch/pull/92) and [H13T-C #101](https://github.com/ilakkmanoharan/YangMillsResearch/pull/101), owner predecessors in review. These are dependencies, not independent verification.

CC BY 4.0; substantial AI assistance disclosed. Independent mathematical review not recorded.
