# YM-54-W.R2 — 3. Bare moments and triviality

**Scope:** Analytical obstruction / scope limitation.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/05-continuum-correlations/lemmas/YM-54-W/packet/manuscript.md) (Git blob `042e307d264b9b4b2fdd83f8bd7060a0b9da603c`).

## Original mathematical argument (verbatim)

Fix one plaquette orientation and a smooth compactly supported test $f$ on $\mathbb R^4$. Let
$$A_{a,\beta}(f)=a^4\sum_{x} f(x)s_{p(x)}.$$
For $0<a\le1$ and support inside the modeled box, $a^4\sum_x|f(x)|\le C_K\|f\|_\infty$ for a compact support $K$ enlarged by a unit neighborhood. Alternatively for Schwartz tests, on the infinite lattice the bound follows from a seminorm $\sup_x(1+|x|)^6|f(x)|$ and uniform comparison to integrable lattice cubes; use cutoff tests before an ordered infinite-volume limit. Thus $|A(f)|\le2C_K\|f\|_\infty$ deterministically and
$$\mathbb E|A(f)|\le C_K\|f\|_\infty\frac{6C_2+2d_G\log\beta}{\beta}.$$
For integer $k\ge1$, $\mathbb E|A(f)|^k\le(2C_K\|f\|_\infty)^{k-1}\mathbb E|A(f)|$. Along any $\beta(a)\to\infty$, every such smeared bare action converges to zero in all fixed finite $L^k$. The same holds after centering by the expectation, by Jensen and the triangle inequality. Mixed moments tend to zero (Hölder); they obey uniform product seminorm bounds even before taking the limit. This is a rigorously constructed, but *trivial*, correlation limit for this bare observable. It is not the desired nonzero curvature distribution.

If a deterministic multiplier $z(a)$ satisfies $|z(a)|(1+\log\beta(a))/\beta(a)\to0$, then the rescaled smeared action tends to zero in $L^1$ and probability. This is a sufficient triviality condition, not a sharp lower bound on the physical renormalization. It does not exclude nontrivial behavior for larger normalizations.

## Numbered hypotheses / proof targets

- [R2.H90](hypotheses/R2.H90.md)
- [R2.H101](hypotheses/R2.H101.md)
- [R2.H102](hypotheses/R2.H102.md)
