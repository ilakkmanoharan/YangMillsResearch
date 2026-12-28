# L5C.R2 — 2. New good/exceptions split (C1)

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/01-labels-and-affinity/lemmas/L5C/packet/manuscript.md) (Git blob `74a851256ac12d3d69d5984cda2f411f2080ea22`).

## Original mathematical argument (verbatim)

Assume a measurable good event $G_j$ in the parent fibers and an upper bound $b_j(x)$ on the essential oscillation of the log unnormalized child likelihood ratio on $G_j$. The normalized log ratio lies in $[-b_j,b_j]$, since its density ratio has mean one. In the finite case the chord of $\sqrt r$ between $e^{-b_j}$ and $e^{b_j}$ lies below the graph and evaluates at 1 to $\operatorname{sech}(b_j/2)$. Hence $r_j\ge\operatorname{sech}(b_j/2)$ on the good event. For $y\ge0$, $\log\cosh(y)\le y^2/2$ by integration of $\tanh y\le y$, and $1-e^{-u}\le u$. Therefore
$$d_j\le\epsilon_j+\tfrac18 E_{\omega_j}[b_j^2\mathbf1_{G_j}] =: c_j,$$
where $\epsilon_j=\omega_j(G_j^c)$. The bad fibers can have arbitrarily large log-likelihood oscillation; only their midpoint mass is charged.

**Theorem C1 (uniform exceptional budget).** Given $A_0\ge\eta_0>0$, $d_j\le d_*<1$ for all refinements, and $\sum_j c_j\le C$, then
$$A_J\ge\eta_0\exp[-C/(1-d_*)].$$
If instead $\sum c_j\le1-\delta$ with $\delta>0$, no separate per-level slack is necessary and $A_J\ge\eta_0\delta$.

*Proof.* For the first result take logarithms of the exact product, using $-\log(1-d)\le d/(1-d_*)$. For the second, $\prod(1-d_j)\ge1-\sum d_j$ by induction with nonnegative factors (or a union bound). Positive partial products are guaranteed by the strict budgets. QED.

A dyadic sufficient target: $\epsilon_j\le E2^{-\gamma j}$ and $b_j\le B2^{-\gamma j/2}$ on $G_j$, $\gamma>0$. The total cost is at most $(E+B^2/8)/(1-2^{-\gamma})$. If smallness fails, a nonvanishing *finite prefix* affinity and a strict tail budget suffice: start C1 at that prefix, not at a zero-affinity stage.

## Numbered hypotheses / proof targets

- [R2.H90](hypotheses/R2.H90.md)
- [R2.H101](hypotheses/R2.H101.md)
- [R2.H102](hypotheses/R2.H102.md)
- [R2.H103](hypotheses/R2.H103.md)
- [R2.H104](hypotheses/R2.H104.md)
