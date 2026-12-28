# L5D3-W2.R2 — 3. Entropic and weighted-path certificates

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/02-charged-sector/lemmas/L5D3-W2/packet/manuscript.md) (Git blob `2d40f90830245fea17ebf19dee2197cda23a5f4b`).

## Original mathematical argument (verbatim)

Let $Q=p\,\pi\otimes\pi$, $Q_z=p(x,R_zy)\pi\otimes\pi$. At finite Wilson cutoff the densities are strictly positive. Put $L=\sum_z\int\log_+(p/p_z)dQ$. For each $z$, the negative logarithmic contribution is at most $1/e$, since $t\log(1/t)\le1/e$ for $0<t<1$ against $Q_z$. Thus $L\le\sum_z(D(Q\|Q_z)+1/e)$. Markov's inequality shows $\sum_z\log_+(p/p_z)\le2L$ on $Q$-mass at least $1/2$ if $L>0$. There $j/p\ge e^{-2L}$. If $L=0$, $j=p$ almost everywhere. Hence $\mu\ge\tfrac12e^{-2L}$ for $L>0$. Uniform averaged endpoint KL is sufficient but open, and may fail on some trajectories.

For weights $\omega_z\ge0$, $\sum_z\omega_z=1$, take measurable probability laws of finite paths from $x$ to $R_zx$, integrated against $\pi(dx)\omega_z$. Give each occurrence positive weight $w_i$ and let $R_\gamma=\sum_i w_i^{-1}$. Define the directed edge measure $M$ by summing $R_\gamma w_i$ over path occurrences. If $M\le C p\,\pi\otimes\pi$, weighted Cauchy–Schwarz on the telescoping $f$ differences and integration yield
$$\sum_z\omega_z|1-\chi(z)|^2\|f\|_2^2\le2C\mathcal E(f).$$
If supported twists generate $Z$, minimum $\lambda_Z$ of the left coefficient over nontrivial characters is positive. The bound $\lambda_Z/(2C)$ is uniform if $C$ is uniform. Gauge-compatible means paths descend to physical states or their law is gauge-equivariant. Singular deterministic paths need not satisfy edge domination. Uniform localized Wilson congestion remains unproved.

## Numbered hypotheses / proof targets

- [R2.H90](hypotheses/R2.H90.md)
- [R2.H101](hypotheses/R2.H101.md)
- [R2.H102](hypotheses/R2.H102.md)
