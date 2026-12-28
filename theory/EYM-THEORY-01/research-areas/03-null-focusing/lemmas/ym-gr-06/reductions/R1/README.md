# ym-gr-06.R1 — 2. Theorem A: explicit integrated gauge threshold

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/EYM-THEORY-01/research-areas/03-null-focusing/lemmas/ym-gr-06/packet/manuscript.md) (Git blob `d6f5a4cf6227d9da9735f586a6c00016572c745f`).

## Original mathematical argument (verbatim)

For any null $k$, $F(k,k)=0$ and the covector $F(k,\cdot)$ is orthogonal to $k$ for each Lie-algebra component. Decomposing in the null frame, its squared Lorentzian norm therefore equals the screen sum. The trace term in stress vanishes under $g(k,k)=0$, so

$$T(k,k)=g_{YM}^{-2}\sum_{A=1}^2\|F(k,e_A)\|^2\ge0.$$

In the Einstein equation the cosmological term also drops for null contraction: $R(k,k)=8\pi T(k,k)$. Raychaudhuri gives

$$\theta_+'=-\theta_+^2/2-\|\sigma\|^2-8\pi g_{YM}^{-2}\sum_A\|F(k,e_A)\|^2.$$

Integrate on each generator, discarding the two nonnegative losses. For a uniform margin $\eta>0$, impose at every generator label $p$

$$8\pi g_{YM}^{-2}\int_0^L\sum_A\|F(k,e_A)\|^2 ds\ge \theta_+(0,p)+\eta.$$

Then $\theta_+(L,p)\le-\eta$ everywhere on the final section. Together with $\theta_-<0$ it is a future trapped surface by definition. This result is invariant under a constant positive affine rescaling when initial expansion, flux and margin are rescaled consistently. A total averaged flux over a nonspherical hypersurface cannot substitute for the pointwise-in-generator lower bound without further angular regularity.

## Numbered hypotheses / proof targets

- [R1.H90](hypotheses/R1.H90.md)
