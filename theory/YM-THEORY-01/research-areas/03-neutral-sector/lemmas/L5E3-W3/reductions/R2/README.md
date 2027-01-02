# L5E3-W3.R2 — 3. Finite boundary-sensitive influence

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/03-neutral-sector/lemmas/L5E3-W3/packet/manuscript.md) (Git blob `fe92050717e74a568f7337c6a7506e5dada06e0f`).

## Original mathematical argument (verbatim)

**Theorem 2.** Let $m_j$ count plaquettes meeting both $X_j,X_{j+1}$, possibly also fixed exterior variables. The conditional distribution $K(x,dy)$ of $X_{j+1}$ given $X_j=x$ has density proportional to $w(y)\exp(\beta W(x,y))$ where $w$ includes the integrated right-side weight and $|W|\le m_j$. For any $x,x'$, the exponential ratios and normalizer ratios both lie in $[e^{-2\beta m_j},e^{2\beta m_j}]$. Therefore
$$K(x,dy)\ge e^{-4\beta m_j}K(x',dy).$$
Averaging $x'$ with its marginal gives $K(x,dy)\ge\epsilon_j\nu(dy)$, where $\epsilon_j=e^{-4\beta m_j}$ and $\nu$ is the output marginal.

**Minorization lemma.** If $K\ge\epsilon\nu$ and input marginal is $\lambda$, put $R=(K-\epsilon\nu)/(1-\epsilon)$ for $\epsilon<1$. Then $R$ is Markov and $\lambda R=\nu$. For centered $g$, $Kg=(1-\epsilon)Rg$. Jensen gives $\|Rg\|_{2,\lambda}\le\|g\|_{2,\nu}$. For $\epsilon=1$ the centered operator vanishes. Combining with Theorem 1,
$$r(X_0,X_k)\le\prod_{j=0}^{k-1}(1-e^{-4\beta m_j})
\le\exp[-\sum_{j=0}^{k-1}e^{-4\beta m_j}].$$
This holds for all fixed exterior values obeying the factorization. When separator areas grow like a power of $1/a$ and $\beta(a)$ increases, the certified accumulated loss can converge to zero even with $k=O(1/a)$; the bound then tends to one. That is failure of the sufficient estimate, not evidence of failure of the actual gap.

## Numbered hypotheses / proof targets

- [R2.H90](hypotheses/R2.H90.md)
