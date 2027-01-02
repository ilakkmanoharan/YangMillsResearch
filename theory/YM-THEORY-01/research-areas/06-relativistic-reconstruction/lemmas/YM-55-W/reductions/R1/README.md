# YM-55-W.R1 — 2. Constructing the Hilbert space and the semigroup

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/06-relativistic-reconstruction/lemmas/YM-55-W/packet/manuscript.md) (Git blob `620eb9134cf95f031f58595a0c692470863e927e`).

## Original mathematical argument (verbatim)

By H1, $K$ is positive semidefinite; Cauchy–Schwarz follows from positivity of every two-vector Gram matrix. Quotient by the null space $\mathcal N=\{F:K(F,F)=0\}$ and complete to a Hilbert space $\mathcal H$. The vacuum vector is $\Omega=[1]$. Lattice contractions and H2 give
$$K(\sigma_t F,\sigma_t F)\le K(F,F).$$
Therefore $\sigma_t$ preserves null vectors and induces a contraction $T(t)$ on the dense quotient, extending uniquely to $\mathcal H$. The formal shift identities show the semigroup law and $T(0)=I$ by density. The limits of the lattice quadratic forms imply $T(t)$ is self-adjoint and positive for each $t$; this follows by polarization, with positivity inherited for all quotient vectors. H3 yields at the dense vectors
$$\|T(t)[F]-[F]\|^2\le2(K(F,F)-\operatorname{Re}K(F,\sigma_t F))\longrightarrow0.$$
Contraction and density extend this convergence to every Hilbert vector; the semigroup law gives strong continuity at all $t\ge0$. By the self-adjoint contraction semigroup theorem there is a positive self-adjoint generator $H$ with $T(t)=e^{-tH}$. The preservation of 1 gives $H\Omega=0$. This constructs time evolution without *assuming* a continuum Hamiltonian. Actual verification of H1–H3 for renormalized fields remains necessary.

## Numbered hypotheses / proof targets

- [R1.H90](hypotheses/R1.H90.md)
- [R1.H101](hypotheses/R1.H101.md)
- [R1.H102](hypotheses/R1.H102.md)
