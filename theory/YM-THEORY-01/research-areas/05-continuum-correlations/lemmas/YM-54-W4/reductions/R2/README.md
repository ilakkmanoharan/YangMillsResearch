# YM-54-W4.R2 — 3. Exact spectral obstruction and correlation

**Scope:** Analytical obstruction / scope limitation.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/05-continuum-correlations/lemmas/YM-54-W4/packet/manuscript.md) (Git blob `099c8d7eb0117081221dce49be77fd9f627cd0f8`).

## Original mathematical argument (verbatim)

Normalize $\mu_{F_a}$ to a probability measure when $F_a\ne0$. If its mass on $x\le La$ is at least $\rho>0$, then the multiplier in the norm formula is at least $(1+L)^{-2}$ on that band, giving $\|G_a\|^2/\|F_a\|^2\ge\rho/(1+L)^2$. Conversely if this ratio is at least $\delta$, split the integral into $x\le La$ and its complement. The multiplier is at most one inside and $(1+L)^{-2}$ outside. Thus the band mass is at least $\delta-(1+L)^{-2}$. Choose fixed $L$ large enough for positivity. Uniform norm ratio and finite physical-energy spectral mass are equivalent up to constants.

Under the two norm bounds, $P_a\ge0$ and $Ma\le1$, Jensen applied to the normalized spectral measure of $G_a$ gives for integer $b=\lfloor t/a\rfloor\ge1$
$$\langle G_a,P_a^bG_a\rangle\ge \|G_a\|^2(1-Ma)^b.$$
Hence the liminf at every fixed positive physical time is at least $v e^{-Mt}>0$. A convergent subsequence has nonzero correlation; moment inheritance supports uniform integrability if input higher-moment bounds have separately been proved.

## Numbered hypotheses / proof targets

- [R2.H90](hypotheses/R2.H90.md)
- [R2.H101](hypotheses/R2.H101.md)
- [R2.H102](hypotheses/R2.H102.md)
- [R2.H103](hypotheses/R2.H103.md)
