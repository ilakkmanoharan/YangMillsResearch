# YM-55-W4.R2 — 3. Local score theorem

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/06-relativistic-reconstruction/lemmas/YM-55-W4/packet/manuscript.md) (Git blob `f79593a1fb23d3aa6499aba8934fdecc643852aa`).

## Original mathematical argument (verbatim)

Assume each $B_e$ depends on a fixed-radius neighborhood. Join distinct indices $e,f$ if either score depends on the other's link, with maximum graph degree $d_*$. For nonadjacent scores conditional centering gives $\mathbb E B_eB_f=0$ (condition away the $e$ link). For deterministic real weights $c_e$,
$$\|\sum_ec_eB_e\|_2^2\le(d_*+1)\sum_ec_e^2\|B_e\|_2^2.$$
Expand the square and apply Cauchy–Schwarz and $2|uv|\le u^2+v^2$ to each graph edge; bounded degree gives the sum. The measure is interacting, not independent. At fixed $N$, uniform bounds on $\phi$ and its first link derivatives give $\|B_e\|_2\le C(1+\beta)$ since incident plaquette counts and derivatives are bounded. On a fixed physical support with at most $C_2 a^{-4}$ links and $|c_e|\le C_1 a^4$, the bound implies
$$\|\sum_ec_e B_e\|_2=O(a^2(1+\beta)).$$
This vanishes if $a^2\beta(a)\to0$. Boundary and uniform support conditions are essential.

## Numbered hypotheses / proof targets

- [R2.H90](hypotheses/R2.H90.md)
- [R2.H101](hypotheses/R2.H101.md)
- [R2.H102](hypotheses/R2.H102.md)
