# L5D3-W.R2 — 3. All-character comparison by explicit stationary paths

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/02-charged-sector/lemmas/L5D3-W/packet/manuscript.md) (Git blob `7a1c8185b3d19d7d5b21196267f1ccd091df1ece`).

## Original mathematical argument (verbatim)

Let $M=|Z|^{-1}\sum_{z\in Z} R_z^*$ be the orthogonal averaging operator on $L^2(\pi)$. Average the above endpoint domination to obtain the operator kernel inequality $P\ge\epsilon PM$ (entrywise, not operator order). In the nondegenerate case $\epsilon<1$, the remainder
$$R=(P-\epsilon PM)/(1-\epsilon)$$
is a Markov kernel, stationary for $\pi$, and a contraction on $L^2(\pi)$ by Jensen. It is also self-adjoint by equivariance. On every nontrivial character subspace $H_\chi$, $Mf=0$, hence $Pf=(1-\epsilon)Rf$. Consequently
$$\|P^b|_{H_\chi}\|\le(1-\epsilon)^b,\quad
\langle f,(I-P^b)f\rangle\ge[1-(1-\epsilon)^b]\|f\|^2.$$
For $\epsilon=1$, $P=PM$ and the conclusion holds with zero charged norm. The bound also holds on all of the orthogonal complement of the invariant sector. For a center-equivariant finite observation projection $E_o$, $E_oP^bE_o$ satisfies the same restricted quadratic-form estimate.

There is a direct path interpretation. Sample a stationary edge $(U,V)$ from $\pi(dU)P(U,dV)$ and choose $z$. The partner edge $(U,R_zV)$ has stationary density at least $\epsilon$ times that of the first edge. For $f(R_zV)=\chi(z)f(V)$, the two edge differences bound a difference of the phases. In detail,
$$|1-\chi(z)|^2|f(V)|^2\le 2|f(U)-f(V)|^2+2|f(U)-f(R_zV)|^2.$$
After integrating and applying the density domination, the directed-energy comparison gives
$$\mathcal E_P(f)\ge\frac{|1-\chi(z)|^2}{4(1+\epsilon^{-1})}\|f\|^2.$$
This two-edge walk is a legal gauge-compatible path from $V$ to $U$ to $R_zV$, equivalently a cycle on the central quotient with holonomy $z$. Its first leg is sampled in reverse and reversibility supplies its weight. The second leg has bounded stationary congestion as just calculated. The averaging result above is stronger and does not require choosing $z$ depending on $\chi$. All constants in this section are exact at fixed cutoff.

## Numbered hypotheses / proof targets

- [R2.H90](hypotheses/R2.H90.md)
- [R2.H101](hypotheses/R2.H101.md)
