# YM-55-W4.R3 — 4. Conditional rotation-defect theorem

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/06-relativistic-reconstruction/lemmas/YM-55-W4/packet/manuscript.md) (Git blob `f79593a1fb23d3aa6499aba8934fdecc643852aa`).

## Original mathematical argument (verbatim)

Let $S_{a,n}(\psi)=\mathbb EF_{a,n}(\psi)$ be the lattice correlation functional linear in its test argument, and assume $|S_{a,n}(\psi)|\le C_np_N(\psi)$ for a uniform Schwartz seminorm. For rotation generator $L$ (including tensor action as applicable), the centered finite-difference approximation $L^a$ satisfies $p_N((L-L^a)\psi)\le C_{\psi}a^2$ by Taylor on smooth compact support, or on Schwartz tests with weighted derivative control.

Assume gauge-compatible coefficients as in Section 3 satisfy the actual matching premise
$$|\mathbb E[F_{a,n}(L^a\psi)-\sum_{e,k}c_e\phi_{e,k}D_{e,k}F_{a,n}(\psi)]|\le\eta_a(\psi)\to0,$$
and $\|F_{a,n}(\psi)\|_2\le M_\psi$. Add and subtract the finite-difference derivative, apply the seminorm bound, integration by parts, Cauchy–Schwarz and the local score theorem:
$$|S_{a,n}(L\psi)|\le C_{n,\psi}a^2+\eta_a(\psi)+M_\psi O(a^2(1+\beta)).$$
Thus a distributional limit annihilates each rotation generator. Along one-parameter rotation subgroups on a rotation-stable test domain the derivative is zero; these generate connected $SO(4)$, yielding rotational covariance. Reflections and translations need their own compatibility. The matching premise is not implied by link Ward identities or hypercubic symmetry.

## Numbered hypotheses / proof targets

- [R3.H90](hypotheses/R3.H90.md)
- [R3.H101](hypotheses/R3.H101.md)
