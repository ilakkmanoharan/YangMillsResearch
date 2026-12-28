# YM-54-W.R1 — 2. Uniform weak-coupling action-density bound

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/05-continuum-correlations/lemmas/YM-54-W/packet/manuscript.md) (Git blob `042e307d264b9b4b2fdd83f8bd7060a0b9da603c`).

## Original mathematical argument (verbatim)

Choose a fixed bi-invariant Riemannian metric on $G$. There exist $r_0>0,c>0,C>0$ such that, for $0<r\le r_0$, normalized Haar measure of $B(e,r)$ is at least $cr^{d_G}$, and $1-\operatorname{Re}\operatorname{tr}\rho(g)/d_\rho\le C d(g,e)^2$ when $d(g,e)\le4r_0$. The first follows from smooth nonvanishing volume density in an exponential chart; the second from smoothness of the unitary representation and the vanishing first derivative at the identity, equivalently $1-\operatorname{Re}\operatorname{tr}V/d_\rho=\|V-I\|_{HS}^2/(2d_\rho)$. Reduce $r_0$ if needed.

For $\beta\ge1$, restrict each link to $B(e,r_0/\sqrt\beta)$. The product and inverse preserve the distance-to-identity triangle bound, so every plaquette lies in $B(e,4r_0/\sqrt\beta)$ and $\beta s_p\le 16Cr_0^2=:C_1$. Therefore
$$Z(\beta)\ge\big(c r_0^{d_G}\beta^{-d_G/2}\big)^M e^{-C_1N_p}.$$
Put $c_0=\min(1,c r_0^{d_G})>0$ to obtain a simpler bound. It yields
$$0\le F(\beta)/N_p\le C_1+\tfrac23\log(1/c_0)+\tfrac{d_G}{3}\log\beta.$$
Differentiation under the finite compact integral gives $F'=\mathbb E_\beta S$ and $F''=-\operatorname{Var}_\beta S\le0$. Since $F(0)=0$, concavity implies $\beta F'(\beta)\le F(\beta)$. Hence
$$\frac1{N_p}\mathbb E_\beta S\le\frac{C_2+(d_G/3)\log\beta}{\beta}.$$
For arbitrary rectangular periods translation invariance still holds separately for each orientation. Nonnegativity and six orientations imply each $\mathbb E s_p$ is bounded by six times the right-hand side, independent of volume. On symmetric boxes all orientations agree and no factor six is needed. The same bounds pass to any compatible local weak infinite-volume limit, because $s_p$ is continuous and bounded at fixed lattice spacing. This is an elementary entropy bound and does not replace precise renormalized asymptotics.

## Numbered hypotheses / proof targets

- [R1.H90](hypotheses/R1.H90.md)
- [R1.H101](hypotheses/R1.H101.md)
- [R1.H102](hypotheses/R1.H102.md)
- [R1.H103](hypotheses/R1.H103.md)
