# L5E3.R2 — 3. Physical-time comparison (E3-C)

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/03-neutral-sector/lemmas/L5E3/packet/manuscript.md) (Git blob `0bd8ebc6338a11f44348d5c13b6ec9abb053a784`).

## Original mathematical argument (verbatim)

Let the actual neutral compressed Wilson operator be $Q_{b,0}$. If for every centered $f$,
$$\langle f,(I-Q_{b,0})f\rangle\ge\kappa\langle f,(I-S^*S)f\rangle,$$
where $\kappa>0$ is uniform, then
$$B_0\ge\frac{\kappa}{1+Ad^2}.$$
Indeed $\langle f,(I-S^*S)f\rangle=\|f\|^2-\|Sf\|^2$. This compares an entire physical-time sweep, not a single randomly selected local block. For a product law, conditional expectations for different coordinates commute, and the full sweep sends any centered function to zero. By contrast the random single-coordinate update of the same product law has gap $1/m$, because a function of one coordinate is untouched with probability $1-1/m$.

## Numbered hypotheses / proof targets

- [R2.H90](hypotheses/R2.H90.md)
- [R2.H101](hypotheses/R2.H101.md)
