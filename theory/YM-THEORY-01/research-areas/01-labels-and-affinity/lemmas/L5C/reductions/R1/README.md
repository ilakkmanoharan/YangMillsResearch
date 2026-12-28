# L5C.R1 — 1. Exact conditional refinement

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/01-labels-and-affinity/lemmas/L5C/packet/manuscript.md) (Git blob `74a851256ac12d3d69d5984cda2f411f2080ea22`).

## Original mathematical argument (verbatim)

Let $O_0,\ldots,O_J$ be nested observations of two actual pair laws, the last resolving the complete sector observable in L5A. At level $j$, denote the laws by $p_j,q_j$, their affinity by $A_j>0$, and the normalized geometric-mean marginal by $\omega_j(x)=\sqrt{p_j(x)q_j(x)}/A_j$. On a parent fiber let $r_j(x)$ be the conditional affinity of its children. By expanding the finite sums,
$$A_{j+1}=A_j E_{\omega_j}r_j=A_j(1-d_j),\quad d_j=E_{\omega_j}(1-r_j).$$
The formula uses the midpoint law of the **current projected pair**, not a fixed untwisted history law. From L5B, $A_0=1$ for a center-blind seed.

## Numbered hypotheses / proof targets

- [R1.H90](hypotheses/R1.H90.md)
