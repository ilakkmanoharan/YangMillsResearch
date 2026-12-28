# L5D3-W3.R1 — 2. Geometric transport with defects

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/02-charged-sector/lemmas/L5D3-W3/packet/manuscript.md) (Git blob `0da9f388545794c5b6f2063b9ab4c27aa1d2a67a`).

## Original mathematical argument (verbatim)

**Theorem 1 (sheet perimeter).** Put $m=\min(N_2,N_3)$ and $n=\max(N_2,N_3)$. Fill the transverse $m\times n$ torus row by row in the length-$n$ direction, each row in cyclic order. For every prefix $C$, the number $B(C)$ of transverse nearest-neighbor edges between $C$ and its complement is at most $2m+2$. Partial cut multiplication $S_C$ by $z$ changes spatial plaquettes only on these boundary edges.

**Proof.** Each of $m$ columns contains a cyclic interval of filled sites, possibly empty/full; hence at most two vertical boundary edges per column. Only a single partially filled row contributes horizontal boundary edges, at most two. Every transverse nearest-neighbor edge corresponds to one spatial plaquette containing the two parallel direction-1 cut links: the central multiplier is $z$ or $z^{-1}$ exactly when one is selected, identity otherwise. Other plaquettes are unchanged. Therefore
$$|\log D(S_C U)^2-\log D(U)^2|\le2\beta(2m+2).$$
This is a perimeter rather than area estimate, but is not uniform in physical volume or cutoff.

**Theorem 2 (noncentral interpolation).** Choose a continuous curve $k_t$ from identity to $z$ (connected Lie group). While growing the prefix by one edge $e$, replace $U_e$ by $r_e k_t r_e^{-1}U_e$ with one Haar-distributed $r_e$ per changed edge, keeping completed central links. A vertex gauge transform $g$ sends this construction to the same path law by $r_e\mapsto g_{s(e)}r_e$. The law therefore descends to gauge orbits. At intermediate times, at most four additional spatial plaquettes change, since a spatial link touches four spatial plaquettes. The action-change bound is $2\beta(2m+6)$. Endpoints are exactly $U$ and $R_zU$. An elementary path segment changes just one edge: its occurrence law is singular against the positive Haar-based joint transition law whenever other continuous link coordinates stay identical. Random conjugation alone does not imply the W2 edge domination. A genuine spreading construction or alternative certificate is necessary.

## Numbered hypotheses / proof targets

- [R1.H90](hypotheses/R1.H90.md)
