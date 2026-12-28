# YM-55-W2.R1 — 2. Dense rotations

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/06-relativistic-reconstruction/lemmas/YM-55-W2/packet/manuscript.md) (Git blob `894327d498adbf1439dbc61fb82f52c3d80b6267`).

## Original mathematical argument (verbatim)

Take $\theta/\pi$ irrational and rotations $R_{ij}(\theta)$ in each of six coordinate planes, and inverses. The closure of each powers subgroup is its full plane rotation circle by density of irrational multiples modulo one. Every $SO(4)$ element is a finite product of plane rotations: successively eliminate subdiagonal entries of an orthogonal matrix, and realize determinant-one diagonal signs with plane rotations of $\pi$. Thus the generators produce a dense subgroup.

Assume $S_{a,n}\to S_n$ on every Schwartz test, and for every test $\varphi$ and generator $g$, $S_{a,n}(\rho(g)\varphi)-S_{a,n}(\varphi)\to0$. The limit is invariant under generators and inverses, hence all finite words. For $R$ in the closure choose words $w_j\to R$. The action on Schwartz space is continuous (chain rule, orthogonality, decay and one extra derivative of a fixed test). Thus $\rho(w_j)\varphi\to\rho(R)\varphi$ in all seminorms, and continuity of $S_n$ proves its invariance. Reflections or full $O(4)$ can separately be included if needed.

Quantitative form: choose invariant seminorm $p_N$ using Euclidean norms of derivative tensors and radial weights $(1+|x|)^N$ on the product space. Suppose $|S_{a,n}(\psi)|\le M p_N(\psi)$ and generator defects are bounded by $\epsilon_a p_N(\psi)$ uniformly in tests. Telescoping words of length $\ell$ yields defect at most $\ell\epsilon_a p_N(\varphi)$. A short path between nearby rotations and the mean value theorem give
$$p_N(\rho(w)\varphi-\rho(R)\varphi)\le C_N d(w,R)p_{N+2}(\varphi),$$
since the infinitesimal action differentiates with a linear coefficient, requiring one derivative and radial weight. Hence total defect is bounded by $\ell\epsilon_a p_N(\varphi)+MC_Nd(w,R)p_{N+2}(\varphi)$. For fixed target and tolerance pick a finite word first, then take $a\to0$. Density alone supplies no polynomial rate or actual Wilson defect bounds.

## Numbered hypotheses / proof targets

- [R1.H90](hypotheses/R1.H90.md)
- [R1.H101](hypotheses/R1.H101.md)
