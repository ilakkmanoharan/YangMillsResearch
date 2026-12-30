---
title: "R2: Finite Haar free-energy comparison and a row log-range obstruction"
author: "Ilakkuvaselvi Manoharan (Independent Researcher, Naperville, Illinois, USA; ORCID 0009-0008-8073-5416); substantial AI-assisted derivation and writing"
date: "29 December 2026 CT"
geometry: margin=0.86in
fontsize: 11pt
---

**ID:** W6-D1.R3.H13T-C.R2. Depends on the exact R1 finite spin extremum in this packet.

## Abstract and background

We derive an all-coupling partition-function comparison with exact fixed-volume zero-temperature slope and deduce a lower bound for actual Wilson row log-oscillation at flat spatial boundaries. The key comparison uses two opposite distributed rotations, not an independence approximation. We assume the same finite Wilson transfer construction [1,2] and use classical positive-coordinate expansion and convexity. No independent comprehensive novelty review.

## R2.H1. Partition bracket

Use $Z_\pm,\Delta,E,N,L,A$ of R1. For each real coordinate of every edge, expand $\exp(\beta s_e v_{x,c}v_{y,c})$ in powers: the full product series is absolutely integrable since each factor's absolute series is at most $e^\beta$ and the product has $4E$ factors. For each vertex, a monomial integral is zero if any coordinate exponent is odd (reflection symmetry of $S^3$), and nonnegative otherwise. Consequently all integrated periodic coefficients are nonnegative, and their signed counterparts differ only by signs. Hence $0<Z_-\le Z_+$.

Let $q=\cos(\pi/L)+\mathbf i\sin(\pi/L)$. For either sign $\eta\in\{-1,+1\}$, substitute $v_x=q^{\eta j(x)}w_x$ into the twisted integral. Haar invariance gives the same $Z_-$ for both signs. On any ordinary longitudinal edge the resulting term is $\frac12\operatorname{ReTr}(w_x^{-1}q^\eta w_y)$. On the seam $-q^{-\eta(L-1)}=q^\eta$, so it is the same expression. Transverse terms remain $w_x\cdot w_y$. Averaging the two actions cancels the imaginary rotation terms because $(q+q^{-1})/2=\cos(\pi/L)\,1$. Denote the periodic action $S_+$; the mean of the two signed transformed actions is

$$S_+(w)-(1-\cos(\pi/L))\sum_{e\,\mathrm{longitudinal}}w_x\cdot w_y\ge S_+(w)-\Delta.$$

Convexity of $e^{\beta s}$, $\beta\ge0$, followed by integration gives $Z_-\ge e^{-\beta\Delta}Z_+$. Thus

$$0\le D_\beta:=\log(Z_+/Z_-)\le\beta\Delta.$$

This does not assert that the same rotation can be absorbed without cost for general noncentral spatial endpoints.

## R2.H2. Lower estimate and exact slope

For $0<\delta<\pi/2$, restrict every periodic temporal spin to the radius-$\delta$ geodesic ball about identity. Its Haar mass is $p(\delta)=(2/\pi)\int_0^\delta\sin^2 t\,dt>0$. Every adjacent dot product is at least $\cos(2\delta)$ by the angle triangle inequality. Thus

$$Z_+\ge p(\delta)^N e^{\beta E\cos(2\delta)},\qquad Z_-\le e^{\beta(E-\Delta)},$$

where the last bound is R1 and normalization of product Haar. Hence

$$D_\beta\ge\max\{0,\beta[\Delta-E(1-\cos(2\delta))]+N\log p(\delta)\}.$$

For fixed volume, divide by $\beta>0$, let $\beta\to\infty$ with fixed $\delta$, then $\delta\downarrow0$. Combining with the upper bound proves $D_\beta/\beta\to\Delta>0$.

For a quantitative illustration take $\delta=\sqrt{\Delta/(4E)}$; since $\Delta/E\le 1$ at $L\ge3$, this is at most $1/2$. The elementary inequality $1-\cos(2\delta)\le2\delta^2$ gives $D_\beta\ge\beta\Delta/2+N\log p(\delta)$. Since $p(\delta)\ge8\delta^3/(3\pi^3)$ for $\delta\le\pi/2$ (use $\sin t\ge2t/\pi$), the deficit is explicit. On cubic three-dimensional tori it incurs an entropy loss of order $L^3\log L$ and is not a useful physical running-coupling lower estimate without additional work.

## R2.H3. Actual row log-oscillation

In [2], the normalized stationary Markov transition density is $k_1(x,y)=K(x,y)/(\lambda h(x)h(y))$ relative to $\pi(dy)=h(y)^2dy$. The kernel is positive continuous, the top eigenfunction positive continuous, and $h(Ry)=h(y)$. On the special row $x=I$, the spatial plaquette action also satisfies $V(Ry)=V(y)$, so the ratios at $I,RI$ are

$$r(I)=Z_-/Z_+,\qquad r(RI)=Z_+/Z_-.$$

Here $r(y)=k_1(I,Ry)/k_1(I,y)$ and $R^2=1$. Both boundary configurations are distinct gauge orbits: a winding loop has holonomy $+1$ or $-1$. The quotient law has full support since product Haar does and the positive weights preserve this; continuity of the descended function therefore implies the essential supremum at least the larger endpoint log ratio and the essential infimum at most the smaller. Thus $\mathrm{ess\,osc}(\log r)\ge2D_\beta$. Joint continuity likewise supplies positive-measure neighborhoods of the identity starting row. The oscillation cannot stay bounded in $\beta$ at any fixed torus. It gives no positive lower bound on the mass of those extreme neighborhoods independent of volume or coupling, and no assertion about a fixed physical time with a growing number of steps.

## Reproducibility and limits

Run `python3 experiments/check.py` from the packet root for deterministic checks of the signed-action rotation identity and scalar inequalities; these are not a partition function computation or a Gibbs experiment. The exact bracket and slope above are analytic. The Lean candidate covers only an endpoint scalar log identity and has not been executed. Haar/shift/continuity formalization, full statement axiom audit, true physical cutoff bounds, and exact external target remain open.

## References

[1] K. G. Wilson (1974), [DOI](https://doi.org/10.1103/PhysRevD.10.2445).

[2] I. Manoharan, [H13T #92](https://github.com/ilakkmanoharan/YangMillsResearch/pull/92), finite transfer lift; [H13T-A #95](https://github.com/ilakkmanoharan/YangMillsResearch/pull/95) and [H13T-B #98](https://github.com/ilakkmanoharan/YangMillsResearch/pull/98), related owner research in review, not independent corroboration.

CC BY 4.0; substantial AI assistance disclosed; independent scientific review not recorded.
