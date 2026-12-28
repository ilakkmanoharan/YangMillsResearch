# L5A.R2 — 2. Constructing nested observations (A2)

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/01-labels-and-affinity/lemmas/L5A/packet/manuscript.md) (Git blob `a0ba140120748c66bf3294ed4a8c14c37f85ff99`).

## Original mathematical argument (verbatim)

Choose finitely many bounded gauge-invariant functions supported on spatial blocks, e.g. normalized traces of contractible loops, and center-blind functions of paths/winding observables. Quantize each into a finite Borel partition; define each level by the common refinement of the preceding level, new quantized observations, and all their $Z$ translates. The hierarchy is nested and equivariant. At the last level include $\mathcal P^Z$, and any chosen additional labels. This constructs a hierarchy of finite observations, not a scale-efficient Wilson renormalization action.

Let $U$ be the finite set of label orbits; select one representative per orbit. Freeness gives label coordinates $(u,z)\in U\times Z$. Center invariance implies $\pi(u,z)=\bar\pi(u)/|Z|$. The compression commutes with simultaneous center multiplication. For a stationary pair $(X_0,X_b)$ record endpoint labels $(u,g),(v,h)$ and relative increment $r=g^{-1}h$; hence the center-invariant pair data are $(u,v,r)$ (cyclic $Z$). Under a terminal twist $z$, the tuple becomes $(u,v,zr)$.

**Theorem A2 (exact reduced pair law).** Put $w(u,v,r)=\bar\pi(u)Q_b((u,e),(v,r))$. Its entries are nonnegative, sum to one, have initial and terminal orbit marginals $\bar\pi$, and satisfy $w(u,v,r)=w(v,u,r^{-1})$.

*Proof.* Sum out the initial orientation in the stationary pair law, using center invariance; stationarity gives the two marginals, and detailed balance reverses endpoint order and inverts the relative increment. The terminal twist simply permutes $r$. QED.

## Numbered hypotheses / proof targets

- [R2.H90](hypotheses/R2.H90.md)
- [R2.H101](hypotheses/R2.H101.md)
- [R2.H102](hypotheses/R2.H102.md)
