# L5E3-W4.R3 — 4. Aggregate energy and physical time

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/03-neutral-sector/lemmas/L5E3-W4/packet/manuscript.md) (Git blob `6d59ab8cfab3f35a657efe1a5d29f73fb4111401`).

## Original mathematical argument (verbatim)

**Theorem 2.** For complementary blocks $A,B$, suppose maximal correlation of their sigma-algebras under $\pi_a$ is at most $r_\pi$. For mean-zero $f$, conditional expectations are orthogonal projections onto the two centered subspaces. The synthesis map $(g,h)\mapsto g+h$ obeys $\|g+h\|^2\le(1+r_\pi)(\|g\|^2+\|h\|^2)$. Its product with its adjoint equals the sum of projections, so the sum has norm at most $1+r_\pi$. Therefore $d_A+d_B\ge(1-r_\pi)\|f\|^2$. Average Theorem 1 for the two blocks:
$$\langle f,(I-P_a^b)f\rangle\ge\tfrac14(1-r_\pi)(1-r_*^2)\|f\|^2.$$
A general block family needs a uniform aggregate restriction $\sum_A\theta_A d_A\ge c\|f\|^2$, with $\theta_A\ge0$, sum one; the analogous coefficient is $c(1-r_*^2)/2$. If a common physical sector has $0\le P_a\le I$, then $1-\lambda^b\le b(1-\lambda)$, so a fixed-time coercivity constant yields a one-step constant divided by $b\sim t/a$.

If successive physical separator contractions have norms $r_j$ on the correctly transported centered spaces, their product has norm at most $\prod_j r_j\le \exp(-\sum_j(1-r_j))$ by $\log r\le r-1$ (a zero factor is immediate). The composition and domain compatibility must be proved; no claim of such a Wilson product is made here.

## Numbered hypotheses / proof targets

- [R3.H90](hypotheses/R3.H90.md)
- [R3.H101](hypotheses/R3.H101.md)
- [R3.H102](hypotheses/R3.H102.md)
- [R3.H103](hypotheses/R3.H103.md)
