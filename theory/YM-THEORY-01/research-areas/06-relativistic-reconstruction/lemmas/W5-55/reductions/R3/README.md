# W5-55.R3 — 3. R3: reconstruction stability, conditional only

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/06-relativistic-reconstruction/lemmas/W5-55/packet/manuscript.md) (Git blob `99adffba845d1329f533e98a15f055f7eadc56a5`).

## Original mathematical argument (verbatim)

For any finite set of positive-time test polynomials $F_i$, reflection positivity at the cutoff gives the positive semidefinite Hermitian matrix $G^a_{ij}=E[\overline{\Theta F_i}F_j]$ in the compatible convention. If all entries converge, then for every finite complex vector $z$, $z^*Gz=\lim_a z^*G^a z\ge0$. Thus reflection positivity passes to compatible limiting moments, provided test supports, reflections, and identification are controlled. It does not create a limit or the required nontriviality and regularity.

Given a reconstructed physical Hilbert space with dense centered domain, compatible positive-time norms and matrix elements, and uniform cutoff exponential fixed-time contraction estimates, the limit inherits the bound on that domain and by continuity on its closure. Spectral calculus then implies a gap for the limiting positive generator restricted to the vacuum complement. All corrected OS growth/regularity, complete Euclidean covariance, nontriviality, locality, vacuum/domain identifications and infinite-volume consistency must be proved before claiming reconstruction.

## Numbered hypotheses / proof targets

- [R3.H90](hypotheses/R3.H90.md)
- [R3.H1](hypotheses/R3.H1.md)
- [R3.H101](hypotheses/R3.H101.md)
