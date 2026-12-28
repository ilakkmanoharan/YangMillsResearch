# L5D3-W.R1 — 2. Exact center action and temporal cut bound

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/02-charged-sector/lemmas/L5D3-W/packet/manuscript.md) (Git blob `7a1c8185b3d19d7d5b21196267f1ccd091df1ece`).

## Original mathematical argument (verbatim)

Fix a direction $j$ and the sheet $C$ of positively oriented $j$-links crossing one periodic boundary plane. It has $m=\prod_{i\ne j} N_i$ links. For $z\in Z$ define $R_zU$ by multiplying links in $C$ by $z$ (inverse multiplier on reversed orientations). A spatial plaquette has zero signed intersections with the sheet. Centrality shows the plaquette holonomy, hence $D$, is unchanged. $R_z$ commutes with every gauge transformation and preserves product Haar. The simultaneous action on $U,V$ leaves each temporal trace unchanged: on twisted edges the central factors cancel. Thus $T(R_zU,R_zV)=T(U,V)$. Simplicity and positivity of the top eigenfunction yield $h(R_zU)=h(U)$ and hence $P$ is equivariant. A winding Wilson loop through the sheet transforms by the induced center representation, so this is a global symmetry, not necessarily a periodic gauge redundancy; no claim is made that it creates every possible charged sector.

For the action on the final endpoint alone each untwisted temporal term is unchanged and each twisted term changes by at most 2. Pointwise in the integrating gauge variable,
$$ e^{-2\beta m}\le\frac{\exp(\beta\sum_e s(U_e((R_zV)^k_e)^{-1}))}
{\exp(\beta\sum_e s(U_e(V^k_e)^{-1}))}\le e^{2\beta m}.$$
Integrating preserves the inequalities; the endpoint factors $D$ and $h$ cancel identically. Therefore for $\epsilon=e^{-2\beta m}$,
$$P(U,R_z A)\ge\epsilon P(U,A)\quad\text{for every Borel }A,z.$$
The inequality is valid before quotienting by gauge, so it remains valid for physical functions without selecting representatives or assuming a free quotient action.

## Numbered hypotheses / proof targets

- [R1.H90](hypotheses/R1.H90.md)
- [R1.H101](hypotheses/R1.H101.md)
- [R1.H102](hypotheses/R1.H102.md)
- [R1.H103](hypotheses/R1.H103.md)
