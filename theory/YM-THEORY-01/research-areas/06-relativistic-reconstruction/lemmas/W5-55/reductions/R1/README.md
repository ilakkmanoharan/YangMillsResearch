# W5-55.R1 — 1. Gauge-covariant coefficient fields (R1)

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/06-relativistic-reconstruction/lemmas/W5-55/packet/manuscript.md) (Git blob `99adffba845d1329f533e98a15f055f7eadc56a5`).

## Original mathematical argument (verbatim)

Use a finite four-dimensional Wilson lattice with normalized Haar reference, $G=SU(N)$ and density $Z^{-1}e^{\beta\mathcal A(U)}$, $\mathcal A=\sum_p\mathrm{ReTr}(U_p)/N$. A link $e=(x,\mu)$ transforms as $U_e\mapsto h_xU_eh_{x+a\hat\mu}^{-1}$. A plaquette $V_{\mu\nu}(x)$ based at $x$ transforms by conjugation at $x$. For $V\in SU(N)$ define
$$A(V)=\tfrac12(V-V^*)-\tfrac1{2N}\mathrm{Tr}(V-V^*)I\in\mathfrak{su}(N).$$
Then $A(hVh^{-1})=hA(V)h^{-1}$ for unitary $h$. For a bounded smooth compactly supported coordinate vector field $v$ (a rotation field on the test support), set
$$\Phi_e(U)=a^{-1}\sum_{\nu\ne\mu}v^\nu(x)A(V_{\mu\nu}(x)).$$
These actual lattice fields are smooth and local. With an orthonormal basis $X_k$ of the real Lie algebra, write components $\phi_{e,k}$. The link directional derivative $\sum_k\phi_{e,k}D_{e,k}$ transforms covariantly because both the vector field and the left derivative transform by the adjoint representation at the source. Applied to gauge-invariant smooth $F$, the contraction is gauge invariant. It includes only finitely many plaquettes per link. Compactness and differentiating finite products of unitary matrices give $|\phi|+|D\phi|\le C/a$ at fixed $N$ and bounded $v$, with $C$ independent of the box size. This is a nonperturbative bound, not a typical-field estimate.

For $B_e=\sum_k(D_{e,k}\phi_{e,k}+\beta\phi_{e,k}D_{e,k}\mathcal A)$, Haar integration of a total derivative yields
$$E[B_e\mid U_{\ne e}]=0,\qquad E[\sum_k\phi_{e,k}D_{e,k}F]=-E[FB_e].$$
The conditional normalization is finite and positive. Each $B_e$ depends on a uniformly bounded neighborhood. Thus $E[B_e B_f]=0$ whenever neither score depends on the other's link, by conditioning on all links except $e$. At fixed $N$, $\|B_e\|_2\le C(1+\beta)/a$.

For deterministic weights $c_e$ supported on a fixed physical region and satisfying $|c_e|\le C'a^4$, the dependency graph has finite maximum degree $D$, and $\#\{e:c_e\ne0\}\le C''a^{-4}$ for regular boxes. Expanding the square, using Cauchy--Schwarz on edges, and collecting terms proves
$$\|\sum_e c_eB_e\|_2^2\le(D+1)\sum_e c_e^2\|B_e\|_2^2\le C_3a^2(1+\beta)^2.$$

This establishes a uniform averaged Ward estimate at $a(1+\beta(a))\to0$ for $F$ with bounded $L^2$ norm, with the specified weights. No independence or perturbation approximation was used.

## Numbered hypotheses / proof targets

- [R1.H90](hypotheses/R1.H90.md)
- [R1.H101](hypotheses/R1.H101.md)
