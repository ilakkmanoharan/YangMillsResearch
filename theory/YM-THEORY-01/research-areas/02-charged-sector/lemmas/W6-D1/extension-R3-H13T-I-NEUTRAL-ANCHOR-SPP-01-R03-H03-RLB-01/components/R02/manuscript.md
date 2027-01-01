---
title: "Uniform quadratic likelihood in a Wilson high-field shell"
author: "Ilakkuvaselvi Manoharan (research owner); AI-assisted mathematical draft"
date: "31 December 2026 | RLB-01.R02 companion | v0.1"
---
# Abstract

The actual finite SU(2) Wilson one-link heat-bath law admits a cutoff-uniform pairwise quadratic likelihood envelope on a precise common-frame shell. Shell membership for the surviving physical law is an additional hypothesis.

# R02.H01: exact conditional law and radial bounds

For frozen neighboring links, $h=\beta\sum_i S_i$. With unit-quaternion Haar measure $\nu$, let $f_h(u)=e^{h\cdot u}/Z(\|h\|)$. For $r=\|h\|$, $s=\|k\|$, $w=\|2h-k\|$, direct integration gives
$$\int f_h^2/f_k\,d\nu=Z(w)Z(s)/Z(r)^2.$$
A coordinate of uniform $S^3$ has density $(2/\pi)\sqrt{1-t^2}$. With $x=1-t$,
$$Z(r)=e^r(2/\pi)\int_0^2e^{-rx}\sqrt{x(2-x)}\,dx.$$
For $r\ge1$, integrate over $[0,1/r]$ for the lower bound, where $e^{-rx}\ge e^{-1}$ and $\sqrt{2-x}\ge1$. Bound above by the integral over $[0,\infty)$ with $\sqrt{2-x}$ replaced by $\sqrt2$:
$$C_-e^r r^{-3/2}\le Z(r)\le C_+e^r r^{-3/2},\quad C_-=4/(3\pi e),\ C_+=\sqrt{2/\pi}.$$

# R02.H02: shell inequality

For $b\ge2$, $r,s\in[3b/4,b]$, axes $a,c$ in a common frame with $\delta=\|a-c\|^2\le T/b$, the exact square identity is $w^2=(2r-s)^2+2rs\delta$. The reverse triangle inequality gives $w\ge2r-s\ge b/2$. Thus
$$w+s-2r=2rs\delta/(w+2r-s)\le2b\delta\le2T.$$
The radial bounds yield
$$\int f_h^2/f_k\,d\nu\le(C_+/C_-)^2(8/3)^{3/2}e^{2T}.$$
This constant is independent of cutoff and field magnitude in the stipulated shell. The scalar drift inequality is the exact statement targeted by the integrated Lean declaration; it is not a formalization of Haar measure. For opposed fields, $k=-h$, the exact ratio is $Z(3r)/Z(r)$, which diverges exponentially. Thus an unrestricted all-boundary claim fails.

# Next objective

Show a relevant physical refresh remains inside this shell or prove an integrable quadratic-likelihood budget across exceptions. A one-link conditional shell result does not settle the actual two-history survival propensity.

# References

Wilson, Phys. Rev. D 10 (1974), 2445–2459, doi:10.1103/PhysRevD.10.2445; Kennedy–Pendleton, Phys. Lett. B 156 (1985), 393–399, doi:10.1016/0370-2693(85)91632-6. YangMillsResearch PR 152, predecessor PR 149. This companion is part of one integrated RLB-01 batch.
