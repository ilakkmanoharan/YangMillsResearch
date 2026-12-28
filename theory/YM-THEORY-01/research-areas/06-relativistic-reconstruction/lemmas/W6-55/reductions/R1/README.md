# W6-55.R1 — 2. R1: covariant infinitesimal link deformation

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/06-relativistic-reconstruction/lemmas/W6-55/packet/manuscript.md) (Git blob `a93023ed9259881d9215720566e163e24a904c4a`).

## Original mathematical argument (verbatim)

By Cartan's identity applied componentwise and the definition of curvature,

$$\mathcal L_v A=i_vF+D_A(i_v A),\qquad D_A\omega=d\omega+[A,\omega].$$

Indeed $i_v(A\wedge A)=[i_v A,A]$ and the two bracket terms cancel. The D_A term is pure infinitesimal gauge and contributes zero to the trace of a closed holonomy: adjacent endpoint gauge factors cancel and the remaining commutator has trace zero. For $\delta A=i_vF$, differentiate the holonomy ODE, obtaining

$$\delta U_e U_e^{-1}=\int_0^a U(s)(i_vF)_\mu(x+s\hat\mu)U(s)^{-1}\,ds.$$

For coordinate link e=(x,x+a mu), smoothness and unitarity imply this equals $a\sum_\nu v^\nu(x)F_{\nu\mu}(x)+O(a^2)$ with constant uniform over a compact region and bounded C2 connection norm.

At x take the oriented based plaquette $V_{\nu\mu}=U_{x,\nu}U_{x+a\nu,\mu}U_{x+a\mu,\nu}^{-1}U_{x,\mu}^{-1}$. Set

$$\mathcal A(V)=\tfrac12(V-V^*)-\tfrac1{2N}\operatorname{Tr}(V-V^*)I.$$

The Taylor expansion of the four smooth link holonomies gives $V_{\nu\mu}=I+a^2F_{\nu\mu}(x)+O(a^3)$: expand each ordered integral through order two, cancel first-order terms, combine derivatives and the product commutator. Trace projection therefore gives $\mathcal A(V)=a^2F_{\nu\mu}(x)+O(a^3)$. So the consistent deformation is

$$\Phi_e=a^{-1}\sum_{\nu}v^\nu(x)\mathcal A(V_{\nu\mu})=\delta U_e U_e^{-1}+O(a^2).$$

It transforms by conjugation at x and thus defines a gauge-equivariant left tangent to U. The factor is a^{-1}, not a volume factor a^4. This is a smooth classical calculation, not a claim that unflowed Wilson configurations have uniformly bounded curvature.

## Numbered hypotheses / proof targets

- [R1.H90](hypotheses/R1.H90.md)
- [R1.H1](hypotheses/R1.H1.md)
