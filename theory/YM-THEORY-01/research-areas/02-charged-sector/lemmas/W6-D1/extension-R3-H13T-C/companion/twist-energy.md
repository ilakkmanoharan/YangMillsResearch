---
title: "R1: Exact antiperiodic temporal-spin energy at flat Wilson endpoints"
author: "Ilakkuvaselvi Manoharan (Independent Researcher, Naperville, Illinois, USA; ORCID 0009-0008-8073-5416); substantial AI-assisted derivation and writing"
date: "29 December 2026 CT"
geometry: margin=0.86in
fontsize: 11pt
---

**ID:** W6-D1.R3.H13T-C.R1. Modular proof associated with the parent paper.

## Abstract and background

For the SU(2) Wilson temporal Haar kernel between identity or seam-twisted central spatial links, we prove the exact maximal signed spin-action defect on a rectangular periodic spatial lattice. This is a finite extremal statement, not a physical continuum result. We use the conventional Wilson action [1] and the finite transfer setup of [2], with classical discrete Fourier linear algebra. Independent novelty review not established.

## R1.H1. Actual boundary integral

A unit quaternion $u$ represents an SU(2) matrix, and $\frac12\operatorname{ReTr}(u^{-1}v)$ is the Euclidean dot product of its four coordinates with those of $v$. Normalized Haar is uniform probability on $S^3$. Fix the spatial start to identity and the endpoint to identity or its central seam twist. For a time-like plaquette attached to oriented spatial link $(x,y)$, the trace becomes $s_{xy} v_x\cdot v_y$ (the order may be inverted without changing the real trace). Here $s_{xy}$ is $-1$ at the longitudinal seam in the twisted state and $+1$ otherwise. The cocycle flips two or zero longitudinal links in each spatial plaquette, preserving its action. Thus the temporal integrals are precisely the signed spin partition functions in the parent paper.

## R1.H2. Extremal signed energy

Let $j=0,\ldots,L-1$ index a longitudinal cycle, $L\ge3$. For each real coordinate sequence $f$, define $Sf$ by $(Sf)_j=f_{j+1}$ for $j<L-1$ and $(Sf)_{L-1}=-f_0$. The matrix $S$ is orthogonal and normal over $\mathbb C$; $S^L=-I$. The vectors with entries $z^j$, where $z^L=-1$, are eigenvectors of $S$ with eigenvalue $z$ and form an orthogonal basis, since the $L$ roots are distinct and $S$ is normal. The self-adjoint part $(S+S^*)/2$ has eigenvalues $\operatorname{Re}z$, largest $\cos(\pi/L)$. For real $f$ the quadratic form of $S$ equals that of its self-adjoint part. Summing the four coordinate inequalities yields

$$\sum_{j=0}^{L-2}v_j\cdot v_{j+1}-v_{L-1}\cdot v_0\le\cos(\pi/L)\sum_{j=0}^{L-1}\|v_j\|^2=L\cos(\pi/L).$$

There are $A$ disjoint longitudinal cycles and $E-AL$ transverse edges. Since each transverse term is at most one, the complete signed energy is at most $E-AL(1-\cos(\pi/L))$.

Equality is explicit: at longitudinal coordinate $j$ take $v_j=(\cos(j\pi/L),\sin(j\pi/L),0,0)$, identical in every transverse copy. Every ordinary longitudinal dot product is $\cos(\pi/L)$; the signed seam term is also $\cos(\pi/L)$, and transverse terms are 1. All spins equal attains periodic energy $E$. The exact deficit is therefore $\Delta=AL(1-\cos(\pi/L))$. No nonspecified temporal gauge, background field, or physical running-coupling limit is used.

## Reproducibility and limits

Run `python3 experiments/check.py` from the packet root. The check compares the numerical eigenspectrum of the signed shift with the formula, evaluates explicit equality states and probes random unit-vector configurations. The proof above does not depend on floating arithmetic. This is only a test of the finite geometric identities; no SU(2) Gibbs sampling, fully formalized theorem, or Lean axiom verdict. R2 uses this finite energy result and analyzes the measure and positive transfer row, not covered here. Joint scaling and typical row likelihoods remain open.

## References

[1] K. G. Wilson, Confinement of quarks (1974), [DOI](https://doi.org/10.1103/PhysRevD.10.2445).

[2] I. Manoharan, finite stationary transfer lift, [H13T #92](https://github.com/ilakkmanoharan/YangMillsResearch/pull/92), owner predecessor, review pending. Also see [H13T-B #98](https://github.com/ilakkmanoharan/YangMillsResearch/pull/98) for the distinct endpoint-tail problem.

CC BY 4.0, substantial AI assistance; not an independently reviewed preprint.
