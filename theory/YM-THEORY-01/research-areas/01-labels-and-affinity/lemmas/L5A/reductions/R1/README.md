# L5A.R1 — 1. Objective and the finite label construction (A1)

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/01-labels-and-affinity/lemmas/L5A/packet/manuscript.md) (Git blob `a0ba140120748c66bf3294ed4a8c14c37f85ff99`).

## Original mathematical argument (verbatim)

Fix a periodic cut and a nontrivial finite cyclic central subgroup $Z$ acting by multiplication on a cut link (and on the other cut links as prescribed by the twist). In a faithful unitary representation put $d_R(x,y)=\|\rho(x)-\rho(y)\|_{op}$. For $z\ne e$, separation on any twisted link is $d_R(x,zx)=\|I-\rho(z)\|_{op}>0$. Since $Z$ is finite, its minimum $s_Z$ is positive. Compactness supplies a finite measurable product partition $\mathcal P$ such that each cell has projected diameter less than $s_Z$ on the selected link and $\beta\sum_i\operatorname{diam}(C_i)\le\eta$, for a fixed $\eta>0$ (refine the cells as necessary). Null cells are ignored. Define
$$\mathcal P^Z=\bigvee_{z\in Z} z\mathcal P.$$
A transformed cell is again a cell, because multiplication permutes the family of partitions. Every refined cell is contained in an original cell, so both the diameter and action-budget bounds are retained. The gauge-invariant ground measure is center-invariant; positive-mass cells are permuted by $Z$.

**Theorem A1 (exact freeness).** The $Z$ action on the positive-mass labels of $\mathcal P^Z$ is free.

*Proof.* If $zC=C$ and $x\in C$, then $x,zx\in C$. Their selected-link distance is at least $s_Z$ for nonidentity $z$, contradicting the strict diameter bound. Hence $z=e$. QED.

This uses raw link coordinates, not a claim that the action is free on the gauge-orbit quotient. For example an orbit may be fixed by a center transform after a gauge rotation; a character nontrivial on its stabilizer must vanish there. Do not silently use the free representation on such a quotient. Raw label functions are allowed for the positive gauge-projected extension of $P$; the projection kills nonphysical gauge-orthogonal directions. The earlier action-budget comparison, conditional on its stated finite-cutoff hypotheses, remains applicable to any refinement with the same cell-diameter budget.

## Numbered hypotheses / proof targets

- [R1.H90](hypotheses/R1.H90.md)
- [R1.H101](hypotheses/R1.H101.md)
- [R1.H102](hypotheses/R1.H102.md)
