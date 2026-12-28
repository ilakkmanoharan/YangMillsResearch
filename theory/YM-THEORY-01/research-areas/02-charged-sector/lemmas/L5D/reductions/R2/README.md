# L5D.R2 — 2. Convert averaged overlap to gap (D2)

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/02-charged-sector/lemmas/L5D/packet/manuscript.md) (Git blob `29b0ee1427829aed96d087d293d5ab348260e41a`).

## Original mathematical argument (verbatim)

Assume the neutral quotient has gap $B_0>0$, so $\operatorname{Var}_{\bar\pi}(|F|)\le D_\chi/B_0$. Write $H=|F|$, $h=E H$. With $0\le d\le1$,
$$\sqrt M h\le \|\sqrt d H\|_2+\|\sqrt d(H-h)\|_2\le \sqrt{D_\chi}(k_\chi^{-1/2}+B_0^{-1/2}).$$
It follows by $EH^2=\operatorname{Var}(H)+h^2$ that
$$\boxed{B_\chi\ge [B_0^{-1}+(k_\chi^{-1/2}+B_0^{-1/2})^2/M]^{-1}.}$$
This works for any nonnegative overlap mass $M>0$ (no positive lower bound on each $d(v)$). Finite centers have finitely many nontrivial characters; choose a separating twist per character. For a uniform family, the resulting constants require uniform $B_0$ and $M$ and a fixed group.

## Numbered hypotheses / proof targets

- [R2.H90](hypotheses/R2.H90.md)
- [R2.H101](hypotheses/R2.H101.md)
