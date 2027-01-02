# L5C2.R1 — 2. Obstruction theorem (C2-O)

**Scope:** Analytical obstruction / scope limitation.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/01-labels-and-affinity/lemmas/L5C2/packet/manuscript.md) (Git blob `4be95d6c7fe9781ce25c86725dda9b514c745a88`).

## Original mathematical argument (verbatim)

On $X_n=(\mathbb Z/2\mathbb Z)^n$ let $\pi$ be uniform and take independent flips of each coordinate with probability $p=1/5$. The transition on a coordinate has eigenvalues $1,3/5$. Tensor products of the functions $1$ and $(-1)^x$ diagonalize the full positive kernel; a nonempty subset of $k$ coordinates has eigenvalue $(3/5)^k$. Hence its centered spectral gap is exactly $2/5$ for every $n$.

Let $z=(1,\ldots,1)$ act by addition on states. Define pair law $w(x,y)=\pi(x)P(x,y)$ and terminal-twisted law $q(x,y)=w(x,y+z)$. Both have identical pushforwards to the pair of endpoint orbits under $z$, hence seed affinity one. In complete pair coordinates, relative increments are independent Bernoulli$(p)$ under $w$ and Bernoulli$(1-p)$ under $q$. Multiplication of the finite sums yields
$$A_n=\sum_{x,y}\sqrt{w(x,y)q(x,y)}=[2\sqrt{p(1-p)}]^n=(4/5)^n.$$
Thus $A_n\to0$ despite the uniform gap. All transition entries are positive, the global center action is free, and the operator commutes with it. Every charged function under the global flip is a linear combination of odd-degree characters and therefore itself has a gap at least $2/5$. Since $\min(w,q)\le\sqrt{wq}$ pointwise, matched overlap also tends to zero. This is a genuine obstruction to an abstract implication, not evidence that the same failure occurs for Wilson gauge theory.

## Numbered hypotheses / proof targets

- [R1.H90](hypotheses/R1.H90.md)
- [R1.H101](hypotheses/R1.H101.md)
- [R1.H102](hypotheses/R1.H102.md)
- [R1.H103](hypotheses/R1.H103.md)
