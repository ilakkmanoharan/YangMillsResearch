# L5B.R1 — 1. The exact seed (B1)

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/01-labels-and-affinity/lemmas/L5B/packet/manuscript.md) (Git blob `39537903368f9bf76464c4af7f0962b650860793`).

## Original mathematical argument (verbatim)

Let $w$ be the normalized actual two-time relative-increment law from L5A. Let $w^z(u,v,r)=w(u,v,z^{-1}r)$. For probabilities $p,q$ on a finite space define Hellinger affinity $A(p,q)=\sum_x\sqrt{p(x)q(x)}\in[0,1]$. Zero marginal fibers are omitted. Choose the initial observation $O_0=(u,v)$, potentially already containing a large amount of center-blind information.

**Theorem B1 (unit seed).** $A(w_{O_0},w^z_{O_0})=1$ for every finite cutoff, $a,V$, every nonnegative coupling, every duration, and every $z$ in the twist group, under the equivariant labeling assumptions of A1-A2.

*Proof.* For each $(u,v)$, summing $w^z$ over $r$ merely permutes a finite sum, so the orbit pair probabilities are equal. Their affinity is the sum of that common probability law, exactly one. The same statement holds for any center-blind measurable sub-observation. QED.

There is no small-field approximation, comparison with Haar, or use of a volume-dependent bound here. This resolves the **seed** gate, not the full affinity gate. It purposely hides all relative-charge information at the initial stage, which must be revealed under a quantitative bound in L5C/L5D.

## Numbered hypotheses / proof targets

- [R1.H90](hypotheses/R1.H90.md)
- [R1.H101](hypotheses/R1.H101.md)
