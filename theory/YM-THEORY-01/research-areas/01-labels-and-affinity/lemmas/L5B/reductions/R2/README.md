# L5B.R2 — 2. Exact Z2 factorization (B2)

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/01-labels-and-affinity/lemmas/L5B/packet/manuscript.md) (Git blob `39537903368f9bf76464c4af7f0962b650860793`).

## Original mathematical argument (verbatim)

For $Z=\{e,z\}$ with $z^2=e$, write $s(u,v)=w(u,v,e)+w(u,v,z)$ and $p(u,v)=w(u,v,e)/s(u,v)$. For the complete observable $O_J=(u,v,r)$,
$$A(w,w^z)=2\sum_{u,v}s(u,v)\sqrt{p(u,v)(1-p(u,v))}.$$
Also the overlap $M=\sum\min(w,w^z)=2\mathbb E_s\min(p,1-p)$. Both identities follow by adding the two terms in each fiber. Put $t=\min(p,1-p)\in[0,1/2]$. Since $t\le\sqrt{t(1-t)}\le\sqrt t$, $M\le A\le\sqrt{2 M}$ by Jensen. Consequently $A\ge\kappa>0$ implies $M\ge\kappa^2/2$. Conversely a uniform overlap is sufficient for an affinity bound.

**Theorem B2 (positive-mass conditional uncertainty).** If $\Pr_s(p\in[\delta,1-\delta])\ge\eta$ with $\delta\in(0,1/2]$, then $A\ge2\eta\sqrt{\delta(1-\delta)}$ and $M\ge2\eta\delta$. Conversely, if $M\ge m>0$, then $\Pr_s(t\ge m/4)\ge m/2$.

*Proof.* The first two bounds follow from the pointwise minima on the event. Conversely $E_s t=M/2$ and $t\le1/2$. Splitting at $m/4$ gives $M/2\le m/4+\Pr(t\ge m/4)/2$. QED.

This is a potentially useful weaker target than a uniform pointwise ratio bound. The weights are the actual orbit-pair law, not the untwisted product Haar law or a selected conditional distribution.

## Numbered hypotheses / proof targets

- [R2.H90](hypotheses/R2.H90.md)
- [R2.H101](hypotheses/R2.H101.md)
- [R2.H102](hypotheses/R2.H102.md)
- [R2.H103](hypotheses/R2.H103.md)
