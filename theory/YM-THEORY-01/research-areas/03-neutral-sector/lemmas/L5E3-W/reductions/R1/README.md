# L5E3-W.R1 — 2. Explicit influence estimate

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/03-neutral-sector/lemmas/L5E3-W/packet/manuscript.md) (Git blob `c879ae666c7abf96e2fe6aab500fdf5292303f9c`).

## Original mathematical argument (verbatim)

Write $n_{ij}$ for the number of plaquettes containing both distinct links $i,j$. If two environments differ only at link $j$, the log-density perturbation $h(v)$ of the conditional distribution for link $i$ has oscillation at most $4\beta n_{ij}$ (each affected plaquette term lies in $[-1,1]$). The interpolation $d\nu_t\propto e^{t h}d\nu_0$ satisfies
$$\frac{d}{dt}\nu_t(A)=\operatorname{Cov}_{\nu_t}(1_A,h),\quad
|\operatorname{Cov}_{\nu_t}(1_A,h)|\le\operatorname{osc}(h)\nu_t(A)(1-\nu_t(A))\le\operatorname{osc}(h)/4.$$
Here the middle inequality follows by writing the covariance as $\nu_t(A)(1-\nu_t(A))$ times the difference of the two conditional means of $h$. Integrating over $t\in[0,1]$ gives $d_{TV}(\nu_0,\nu_1)\le\beta n_{ij}$. This estimate works for a compact continuous gauge group and normalized Haar conditionals, without gauge fixing. Let $C_{ij}=\beta n_{ij}$ for distinct links and $C_{ii}=0$. Every link belongs to six plaquettes, each containing three other distinct links; the sum of shared multiplicities is 18. Symmetry of $n_{ij}$ gives both row and column sums at most
$$\rho_0=18\beta.$$
The submatrix for arbitrary fixed boundary links has the same bound. Write $\rho=\rho_0$ for $0\le\rho<1$.

## Numbered hypotheses / proof targets

- [R1.H90](hypotheses/R1.H90.md)
- [R1.H101](hypotheses/R1.H101.md)
- [R1.H102](hypotheses/R1.H102.md)
- [R1.H103](hypotheses/R1.H103.md)
