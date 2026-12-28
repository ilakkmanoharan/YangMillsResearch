# YM-55-W.R2 — 3. Transfer of the mass-gap bound

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/06-relativistic-reconstruction/lemmas/YM-55-W/packet/manuscript.md) (Git blob `620eb9134cf95f031f58595a0c692470863e927e`).

## Original mathematical argument (verbatim)

For $F^0=F-K(1,F)1$, subtract the corresponding lattice vacuum coefficient. H1/H2 make squared norms, vacuum coefficients and shifted forms converge. H4 therefore yields $\langle [F^0],T(\tau)[F^0]\rangle\le q\|[F^0]\|^2$. Centered quotient words are dense in $\Omega^\perp$, so this extends to all centered vectors. For $0<q<1$, applying the spectral theorem to $H$,
$$\operatorname{spec}(H|_{\Omega^\perp})\subset[-\log(q)/\tau,\infty).$$
Indeed for energies below the claimed threshold by any positive $\delta$, their spectral projection would have form $\ge q e^{\tau\delta}$ times squared norm, contradiction. H5 ensures this centered space is nonzero. Strong continuity gives a nonzero finite-energy spectral projection (spectral projections of $[0,R]$ increase strongly to identity), and for a normalized centered vector its positive-time autocorrelation is strictly positive at every finite time. The vacuum is unique by the gap. If $q=0$, $T(\tau)$ vanishes on the centered subspace, impossible for a nonzero vector since $e^{-\tau H}$ is injective for a self-adjoint $H\ge0$; H4 with $q=0$ contradicts H5. Thus no degenerate infinite-mass solution is admitted.

If the uniform actual weak-coupling sector estimates from D3-W/E3-W and the predecessor's physical full-space comparison hold, H4 follows for some strictly subunit $q$. Strong-coupling fixed-$\beta$ results alone do not suffice: in E3-W, $\|P_n^{\lceil t/a_n\rceil}\|_{1^\perp}\le\rho^{\lceil t/a_n\rceil}\to0$ for each $t>0$. Any compatible centered nonzero finite-norm limit would then contradict strong continuity at zero. In this scaling, H3 or H5 must fail; this identifies the divergence of energy in unrescaled physical units.

## Numbered hypotheses / proof targets

- [R2.H90](hypotheses/R2.H90.md)
- [R2.H101](hypotheses/R2.H101.md)
- [R2.H102](hypotheses/R2.H102.md)
