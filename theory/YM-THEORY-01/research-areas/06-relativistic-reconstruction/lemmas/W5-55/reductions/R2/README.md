# W5-55.R2 — 2. R2: actual rotation matching is an additional theorem

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/06-relativistic-reconstruction/lemmas/W5-55/packet/manuscript.md) (Git blob `99adffba845d1329f533e98a15f055f7eadc56a5`).

## Original mathematical argument (verbatim)

A smooth classical connection has $A(V_{\mu\nu})=O(a^2)$ (indeed the leading term is $a^2F_{\mu\nu}$ up to orientation convention), so the link variation constructed above has the scale $a v^\nu F_{\mu\nu}$. This classical motivation is not a uniform probabilistic estimate for quantum configurations. The unweighted link variation $\sum_e\Phi_e D_e$ is the natural candidate for a simultaneous link deformation; its score is **not** the volume-weighted average bounded in Section 1. With $c_e=1$ on order $a^{-4}$ links the same crude variance estimate is $O(a^{-6}(1+\beta)^2)$, not vanishing. Renormalized observable derivatives, smearing and cancellations must be controlled to justify the actual normalization.

For a distributional functional $S_{a,n}(\psi)=E F_{a,n}(\psi)$, let $L$ be a coordinate rotation generator (including tensor action where relevant), and $L^a$ its centered-difference approximation on compactly supported tests. Suppose uniform test-seminorm control and consistency $|S_{a,n}((L-L^a)\psi)|\le C_\psi a^2$. Assume separately the actual matching inequality
$$|E[F_{a,n}(L^a\psi)-\sum_{e,k}c_e\phi_{e,k}D_{e,k}F_{a,n}(\psi)]|\le\eta_a(\psi)$$
with $\eta_a\to0$, the stated coefficient scaling, and $\sup_a\|F_{a,n}(\psi)\|_2<\infty$. Then integration by parts bounds the rotation defect by $C_\psi a^2+\eta_a+C_{\psi}'a(1+\beta)$. A distributional limit annihilating all rotation generators is invariant under connected $SO(4)$ on a rotation-stable test domain, by integrating along one-parameter subgroups. The conditional proof does not establish matching.

At finite cutoff on a symmetric box/torus, Wilson action and Haar measure are invariant under permitted signed permutations of axes (orientation reversal uses inverse links and real traces); this does not imply full rotations. The polynomial $x_1^4+\cdots+x_4^4$ has that finite symmetry but is not rotationally invariant: compare $(1,0,0,0)$ with $(3/5,4/5,0,0)$.

## Numbered hypotheses / proof targets

- [R2.H90](hypotheses/R2.H90.md)
- [R2.H1](hypotheses/R2.H1.md)
- [R2.H101](hypotheses/R2.H101.md)
