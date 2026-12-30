---
title: "W6-D1.R3.H13T-B.R2: Inverse moments beyond order one and a sharp tail obstruction"
author: "Ilakkuvaselvi Manoharan — Independent Researcher, Naperville, Illinois, USA; ORCID 0009-0008-8073-5416; substantial AI-assisted research"
date: "29 December 2026 CT"
---


## Abstract

The conditional block Laplace estimate yields inverse moments of any fixed positive order in a restricted coarse scaling. A four-state positive reversible chain shows why a uniform row chi-square bound alone cannot yield order $p>1$.



## Background and dependency

Use R1, conditional Bennett control, which derives the finite score MGF from the exact H13T-A block projection. Classical martingale bounds appear in Freedman [1]. The following application does not establish a physical refined filtration or novelty over all literature.

## Coarse moment theorem

For a central finite group $G$, fix a starting slice $x$ and $g\in G$. Let $Q_{h,x}$ denote the twisted endpoint laws and $M_x=|G|^{-1}\sum_hQ_{h,x}$. Put $T=dM_x/dQ_{g,x}>0$ and $L=1/T$. For $p>0$ and $q=p+1$, the change of measure gives


$$E_{M_x}L^{-p}=E_{Q_{g,x}}T^q\le E_{Q_{g,x}}e^{q(T-1)}.$$


Here $\log T\le T-1$. By convexity of the exponential and central symmetry transporting each relative law to the untwisted starting row, R1 gives


$$\log E_{M_x}L^{-p}\le
\log\frac1{|G|}\sum_{h\in G}\exp\left(
\sum_i\frac{u_{i,g^{-1}h}}{B_{i,g^{-1}h}^2}
\phi(q a_i B_{i,g^{-1}h})\right).$$


Zero ranges contribute zero as in R1. Thus a bound on $u_\ell/n$ and $B/n$ uniform over relative twists gives a uniform coarse endpoint budget for each fixed $p$. The group-average expression itself is a weaker sufficient condition. Under the finite Wilson H13T-A assumptions, single-cut likelihood projection bounds $B=e^{2\beta d}-1$ for all strip lengths and disjoint single steps give $u_\ell\le B/\ell$. Taking $\ell=1,n=b$ suffices if $2\beta d\le\log b+C$. This is a restrictive condition, not established along physical cutoffs.

## Counterexample to a chi-square-only implication

Let $m\ge2$ be an integer and $G_0=\mathbb Z_2^2$. The translation-invariant kernel $P(x,y)=w(y-x)$ has probabilities $w(0)=w(e_1)=(1-m^{-1}-m^{-2})/2$, $w(e_2)=m^{-2}$, $w(e_1+e_2)=m^{-1}$. It is strictly positive, reversible for the uniform law, and commutes with the twist $y\mapsto y+e_1$. In the untwisted row the likelihood ratios are $1,1,m,1/m$. The mean is one; its chi-square is


$$m^{-2}(m-1)^2 + m^{-1}(1-1/m)^2=(1-1/m)^2(1+1/m)\le 1+1/m.$$


But for the two-twist mixture, $T=(1+r)/2$ and


$$E_Q T^{p+1}\ge m^{-2}((1+m)/2)^{p+1}
\ge 2^{-(p+1)}m^{p-1}\to\infty\quad(p>1).$$


This is an exact abstract obstruction, not an SU(2) Wilson model or a counterexample to the mass gap.

## Reproduction and limitations

Run `python3 experiments/check.py` from the packet root. Exact rational tests cover $p=2,3,4$ and seven finite kernels. The two scalar Lean candidates in `formal/MomentObstruction.lean` are not executed; they do not formalize the measure-theoretic arguments. Finite conditional analytic research; independent scientific review and manuscript-specific human approval not recorded. No physical continuum-uniform bound or mass-gap proof. The scalar Lean candidates are unexecuted, with no kernel or axiom verdict. Synthetic tests are not Wilson lattice data.


## References

[1] D. A. Freedman, On tail probabilities for martingales, Ann. Probab. 3 (1975), 100–118. [Paper](https://gwern.net/doc/statistics/probability/1975-freedman.pdf).

[2] I. Manoharan, Conditional temporal-block likelihood estimates for finite Wilson transfer chains (2026), [H13T-A review PR #95](https://github.com/ilakkmanoharan/YangMillsResearch/pull/95), exact head 1c1326ac7609de862a168b519f5aa7e5a01b4aab. Owner research in review, not independent corroboration.

[3] K. G. Wilson, Confinement of quarks, Phys. Rev. D 10 (1974), 2445–2459. [DOI](https://doi.org/10.1103/PhysRevD.10.2445).
