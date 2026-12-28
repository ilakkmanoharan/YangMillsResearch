# L5E3-W2.R2 — 3. Multiscale recursion

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/03-neutral-sector/lemmas/L5E3-W2/packet/manuscript.md) (Git blob `d97d8a2cfe47f0b389952174ed5c91200d113d12`).

## Original mathematical argument (verbatim)

Define $\mathcal D_B(f)=\mathbb E_\nu\operatorname{Var}(f\mid B^c)$. Condition on $B^c$, assume the bound $r_B$ uniformly (essentially) over boundary, and average:
$$\mathcal D_B\le(1-r_B)^{-1}(\mathcal D_{A_1}+\mathcal D_{A_2}).$$
Iterate along a finite covering tree, allowing repeated block labels. If root is the full variable set,
$$\operatorname{Var}_\nu(f)\le\sum_{\ell\text{ leaf}}\left(\prod_{B\text{ ancestor of }\ell}(1-r_B)^{-1}\right)\mathcal D_\ell(f).$$
Suppose each level $j$ has $r_B\le r_j\le r_*<1$ and $\sum_j r_j\le R$. Since $-\log(1-r)\le r/(1-r_*)$, the products are bounded by $e^{R/(1-r_*)}$. If each leaf label appears at most $M$ times and the terminal inequality $\sum_{\ell\text{ distinct}}\mathcal D_\ell\le K\mathcal B$ holds for a nonnegative form $\mathcal B$, then
$$\operatorname{Var}_\nu(f)\le MK e^{R/(1-r_*)}\mathcal B(f).$$
Exact overlap accounting is required. Random covers also work if path weights and leaf loads are bounded after averaging; linearity gives the same integrated inequality. For physical time $\tau$, separately assume a variance-preserving correspondence between the neutral transfer functions $g$ and Gibbs observables $f$, and $\langle g,(I-P^b)g\rangle_\pi\ge k\mathcal B(f)$ for $b=\lceil\tau/a\rceil$. Then physical gap is at least $k/[MK e^{R/(1-r_*)}]$. The correspondence and comparison are indispensable, not automatic. Alternatively run the projection estimate directly under the ground-state measure, controlling its conditional laws.

## Numbered hypotheses / proof targets

- [R2.H90](hypotheses/R2.H90.md)
- [R2.H101](hypotheses/R2.H101.md)
- [R2.H102](hypotheses/R2.H102.md)
- [R2.H103](hypotheses/R2.H103.md)
