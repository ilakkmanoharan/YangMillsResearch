# L5E3-W4.R1 — 2. Conditional influence theorem

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/03-neutral-sector/lemmas/L5E3-W4/packet/manuscript.md) (Git blob `6d59ab8cfab3f35a657efe1a5d29f73fb4111401`).

## Original mathematical argument (verbatim)

If $r_A(c)\le r_*\le1$ a.e., then
$$D_A\ge(1-r_*^2)d_A.$$
For fixed $c$, total variance separates the conditional residual variance and variance of the conditional expectation given $X$. The latter is at most $r_*^2$ times the total variance by maximal correlation. Integrate. Also, for real $f$,
$$D_A\le\|f\|^2-\|P_a^bf\|^2\le2\langle f,(I-P_a^b)f\rangle,$$
using self-adjointness and spectrum in $[-1,1]$. A nonnegative weighted average of the $D_A$ with weights summing to one satisfies the same upper bound.

## Numbered hypotheses / proof targets

- [R1.H90](hypotheses/R1.H90.md)
- [R1.H101](hypotheses/R1.H101.md)
