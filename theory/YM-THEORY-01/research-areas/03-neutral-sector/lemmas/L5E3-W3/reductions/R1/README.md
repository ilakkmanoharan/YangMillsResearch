# L5E3-W3.R1 — 2. Separator factorization

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/03-neutral-sector/lemmas/L5E3-W3/packet/manuscript.md) (Git blob `fe92050717e74a568f7337c6a7506e5dada06e0f`).

## Original mathematical argument (verbatim)

**Theorem 1.** If $X,Y$ are conditionally independent given $S$, then $r(X,Y)\le r(X,S)r(S,Y)$. Indeed the covariance of centered $f,g$ equals the inner product of their conditional expectations on $S$; Cauchy--Schwarz and their operator norms give the claim. Repeating for a Markov chain gives
$$r(X_0,X_k)\le\prod_{j=0}^{k-1}r(X_j,X_{j+1}).$$
The same proof works on centered invariant subspaces when the joint laws have compatible symmetry and conditional expectation intertwines it. This qualification cannot be dropped.

The Wilson layer density factors into single-layer and neighbor-layer potentials (any fixed exterior enters as parameters). Integrating the left and right factors proves independence given the intervening separator, hence Markov factorization. Marginalizing hidden separator variables or arbitrary gauge fixing may destroy this conditional independence. A full-law bound applies to gauge-invariant functions; a sharper invariant-space bound requires symmetry even with the fixed boundary.

## Numbered hypotheses / proof targets

- [R1.H90](hypotheses/R1.H90.md)
