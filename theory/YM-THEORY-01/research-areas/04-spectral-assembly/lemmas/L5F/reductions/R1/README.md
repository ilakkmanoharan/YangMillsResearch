# L5F.R1 — 1. Dependencies and quantitative assembly

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/04-spectral-assembly/lemmas/L5F/packet/manuscript.md) (Git blob `2ba1b800d0d2281c5155075c2138cefee04b0079`).

## Original mathematical argument (verbatim)

Let the finite action-budget comparison from the preceding actual finite-cutoff analysis hold with $\theta=e^{-4\eta}>0$:
$$\theta B_b\le g_b\le B_b,\quad g_b=1-\|P^b\|_0,\quad B_b=1-\|Q_b\|_0.$$
The preceding comparison must be audited on the exact gauge-projected Wilson transfer and the action-budget refinement; we use it as a stated hypothesis, not reprove it here. $P$ is self-adjoint and positive semidefinite, so $Q_b$ is also positive semidefinite. Norms refer to centered functions; on each nontrivial character the mean is zero. Choose $b=\lceil\tau/a\rceil$ with $a\le\tau$. Assume a neutral bound $B_0\ge n>0$ (E1 or a direct alternative). For each nontrivial center character assume averaged overlap $M_\chi\ge m_\chi>0$ from C1/D1 or a direct charged bound. Using the D2 bound, define
$$B=\min\left(n,\min_{\chi\ne1}[n^{-1}+(k_\chi^{-1/2}+n^{-1/2})^2/m_\chi]^{-1}\right)>0.$$
For a trivial center omit the inner minimum. If a direct charged estimate replaces overlap, use that lower bound. The decomposition into finitely many orthogonal character sectors follows from finite Fourier projection, and the transfer preserves these sectors by equivariance. Thus $B_b\ge B$; if constants are uniform in the ordered mesh/volume tails this is a uniform claim. It does not prove those constants.

## Numbered hypotheses / proof targets

- [R1.H90](hypotheses/R1.H90.md)
- [R1.H101](hypotheses/R1.H101.md)
