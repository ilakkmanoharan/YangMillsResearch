# L5D.R3 — 3. Affinity versus overlap

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/02-charged-sector/lemmas/L5D/packet/manuscript.md) (Git blob `29b0ee1427829aed96d087d293d5ab348260e41a`).

## Original mathematical argument (verbatim)

For two probability vectors $p,q$, Cauchy-Schwarz applied to $(\sqrt p-\sqrt q)(\sqrt p+\sqrt q)$ gives $TV(p,q)\le\sqrt{1-A^2}$. Thus $M=1-TV(w,w^z)\ge A^2/2$. Combine C1 with D2, or try to directly prove $M\ge m>0$ without bounded likelihood. The estimate is sufficient, not necessary: a charged-sector gap may hold even if a particular global twist affinity vanishes. An alternative is to prove the first line of D2 via a direct charged Poincare inequality, avoiding the global overlap requirement.

## Numbered hypotheses / proof targets

- [R3.H90](hypotheses/R3.H90.md)
