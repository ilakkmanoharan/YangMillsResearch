# L5D3-W3.R2 — 3. Exact stationary path entropy

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/02-charged-sector/lemmas/L5D3-W3/packet/manuscript.md) (Git blob `0da9f388545794c5b6f2063b9ab4c27aa1d2a67a`).

## Original mathematical argument (verbatim)

**Theorem 3 (central defect schedule).** Pick nested row-major prefixes $\varnothing=C_0\subseteq\cdots\subseteq C_b$ equal to the full sheet at $b$ (multi-edge increments allowed). Enlarge the stationary path law to include the temporal gauge integration variables $k_i$. Its density relative to product Haar is
$$
\Lambda^{-b} h(U_0)h(U_b)
\prod_{i=0}^{b-1}D(U_i)D(U_{i+1})
\exp[\beta\sum_{i,e}s(U_{i,e}(U_{i+1,e}^{k_i})^{-1})].
$$
Let $\mathbb P$ be this law and $\mathbb P^S$ its push-forward by $U_i\mapsto S_{C_i}U_i$ with $k_i$ unchanged. Write $\mathcal A$ for the sum of spatial traces (weight one at interior times, half at endpoints) and temporal traces. Haar translations preserve the reference measure; both endpoint ground-state factors are unchanged. Taking the log-density ratio yields the exact identity
$$D(\mathbb P\Vert\mathbb P^S)
=\beta\mathbb E_{\mathbb P}[\mathcal A(U,k)-\mathcal A(S^{-1}U,k)].$$
At intermediate slices only boundary plaquettes change. The temporal trace changes by a central multiplier precisely for edges in $C_i\triangle C_{i+1}$ because central factors commute with $k_i$. Nesting telescopes the total increments to $mn$. Since $s\in[-1,1]$,
$$D(\mathbb P\Vert\mathbb P^S)\le2\beta[mn+\sum_{0<i<b}B(C_i)].$$
Let $Q=\pi(dU)P^b(U,dV)$ and $Q^z=(\mathrm{id},R_z)_*Q$ be endpoint laws. The entropy chain rule on compact standard Borel spaces gives
$$\begin{split}
D(Q\Vert Q^z)&=D(\mathbb P\Vert\mathbb P^S)\\
&\quad-\int D(\mathbb P(\cdot|U,V)\Vert\mathbb P^S(\cdot|U,V))\,dQ.
\end{split}$$
Thus endpoint entropy is at most path entropy. A single abrupt jump gives upper cost $2\beta mn$; spreading the sheet controls instantaneous defects but retains the area term in the absolute-cost estimate. No lower bound on the true entropy follows from this upper bound. To get uniform endpoint KL by this route one needs cancellation from the bridge conditional KL, or a different coupling. Noncentral schedules require a separate temporal/gauge comparison; Theorem 2 does not prove this.

## Numbered hypotheses / proof targets

- [R2.H90](hypotheses/R2.H90.md)
