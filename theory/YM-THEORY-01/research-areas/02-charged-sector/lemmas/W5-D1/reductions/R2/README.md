# W5-D1.R2 — 3. R2: common terminal mass and charged coercivity

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/02-charged-sector/lemmas/W5-D1/packet/manuscript.md) (Git blob `d49bd67d18b193c1ad55885bec02fde64aec97cf`).

## Original mathematical argument (verbatim)

Let $C$ be the positive common measure with density $\min_g dQ_g/dM$ relative to $M$. It is invariant under each endpoint twist and dominated by $Q$. Disintegrate $C=\pi_a(dx)C_x(dy)$, where $C_x$ is a subprobability dominated by the conditional kernel $K_x=P_a^b(x,dy)$. For a nontrivial character $\chi$ and $f(R_g y)=\chi(g)f(y)$, $\int f dC_x=0$ almost everywhere: equivariance of the finite group and uniqueness of disintegration give invariance of $C_x$, and character averaging annihilates $f$.

Writing $D_x=K_x-C_x$, Cauchy--Schwarz yields

$$|P_a^bf(x)|^2=|\int f\,dD_x|^2\le D_x(1)\int |f|^2\,dD_x\le\int |f|^2\,dD_x.$$

Integrate over $x$ and use stationarity. With terminal marginal $C_Y$,
$$\|P_a^b f\|_2^2\le\|f\|_2^2-\int |f|^2\,dC_Y.$$

Hence, if $C_Y\ge\delta\pi_a$ (or only the corresponding quadratic-form inequality on the charged sector), then $\|P_a^b f\|\le\sqrt{1-\delta}\|f\|$. This is a fixed-physical-time operator estimate. For $0\le P_a\le I$ it implies $\langle f,(I-P_a)f\rangle\ge(1-\sqrt{1-\delta})\|f\|^2/b$, by the spectral inequality $1-\lambda^b\le b(1-\lambda)$. The constant is uniform only if $\delta$ is.

By Jensen, R1 ensures $C(1)=E_M[m\min w_g]\ge e^{-E_M X}>0$ uniformly. This is **not** terminal domination. Indeed a disjoint union of two invariant components, one well mixed and the other having a binary twist posterior $(1-\epsilon,\epsilon)$ and its swap, has common mass at least the good component's weight while its common terminal density on the bad component approaches zero. The obstruction concerns inference from total mass, not a counterexample to Wilson theory.

## Numbered hypotheses / proof targets

- [R2.H90](hypotheses/R2.H90.md)
- [R2.H1](hypotheses/R2.H1.md)
- [R2.H101](hypotheses/R2.H101.md)
