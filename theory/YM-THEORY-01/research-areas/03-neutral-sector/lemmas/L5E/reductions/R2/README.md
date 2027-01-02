# L5E.R2 — 2. A directly estimable relative boundary condition (E2)

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/03-neutral-sector/lemmas/L5E/packet/manuscript.md) (Git blob `610435a5405d7c26338fd36e0e96e0beb610f588`).

## Original mathematical argument (verbatim)

Define $e(x)=\sum_{y\notin S(x)}K(x,y)$, $e_* = \max_x e(x)$. By $|h(x)-h(y)|^2\le2(|h(x)|^2+|h(y)|^2)$ and detailed balance,
$$D_{out}(h)\le2\sum_x\nu(x)e(x)|h(x)|^2\le 2e_*\|h\|^2.$$
Thus $C\le 2e_*/\alpha$ is sufficient. The bound can be tightened by a weighted relative exit inequality in place of the sup. For $\alpha\ge u a$, $\gamma\ge v a$ and $e_*\le w a$ at microscopic duration, E1 gives
$$B_0\ge a\,[u^{-1}+(1+2w/u)v^{-1}]^{-1}.$$
At physical duration instead seek fixed positive $\alpha,\gamma$ and bounded $C$, then E1 gives a strictly positive constant. The partition must capture true slow collective modes. It cannot rely only on small plaquette deviations: flat periodic holonomies can have identical action but differing winding observables.

## Numbered hypotheses / proof targets

- [R2.H90](hypotheses/R2.H90.md)
- [R2.H101](hypotheses/R2.H101.md)
- [R2.H102](hypotheses/R2.H102.md)
