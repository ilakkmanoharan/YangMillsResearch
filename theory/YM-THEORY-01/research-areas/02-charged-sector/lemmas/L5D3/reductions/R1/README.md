# L5D3.R1 — 2. Exact phase-holonomy comparison (D3-P)

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/02-charged-sector/lemmas/L5D3/packet/manuscript.md) (Git blob `321a4110582f21a4925845009fccb256b91dcd6b`).

## Original mathematical argument (verbatim)

For character $\chi$ define
$$D_\chi(F)=\tfrac12\sum_{u,v,r} w(u,v,r)|F(u)-\chi(r)F(v)|^2.$$
All sums are finite. Fix $z$ with $\chi(z)\ne1$. For each $u$ with positive $\bar\pi(u)$, choose a finite probability distribution $\nu_u$ on cycles of directed labeled edges $e_i=(u_{i-1},u_i,r_i)$ with $u_0=u_\ell=u$ and $r_1\cdots r_\ell=z$. Each traversed edge must have positive $w$. Define $n_e(\gamma)$ as its number of occurrences and
$$C=\max_{e:w(e)>0}\frac{1}{w(e)}\sum_u\bar\pi(u)\,E_{\nu_u}[\ell(\gamma)n_e(\gamma)].$$
**Theorem.** If $C$ is finite and positive, then
$$D_\chi(F)\ge\frac{|1-\chi(z)|^2}{2C}\|F\|^2_{L^2(\bar\pi)}.$$

**Proof.** Let $s_i=r_1\cdots r_i$, $s_0=1$. Telescoping the successive phased differences gives
$$\sum_{i=1}^\ell\chi(s_{i-1})[F(u_{i-1})-\chi(r_i)F(u_i)]=(1-\chi(z))F(u).$$
The phases have unit modulus. Cauchy-Schwarz bounds the squared left side by $\ell\sum_i|F(u_{i-1})-\chi(r_i)F(u_i)|^2$. Average by $\nu_u$ and then $\bar\pi(u)$. Group by directed edge, including all repeated occurrences. By definition of $C$, the result is at most $2C D_\chi(F)$. Divide by $2C$. No neutral Poincare assumption is used. For a fixed finite center, pick a separating $z$ for each nontrivial character and take the finite minimum of the resulting constants. This argument permits random paths and does not require two competing increments on any individual edge.

## Numbered hypotheses / proof targets

- [R1.H90](hypotheses/R1.H90.md)
- [R1.H101](hypotheses/R1.H101.md)
- [R1.H102](hypotheses/R1.H102.md)
- [R1.H103](hypotheses/R1.H103.md)
- [R1.H104](hypotheses/R1.H104.md)
