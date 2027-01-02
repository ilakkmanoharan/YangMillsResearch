# YM-CONDITIONAL-SPECTRAL.R1 — 2. Centered one-field reduction (YM-32)

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/04-spectral-assembly/lemmas/YM-CONDITIONAL-SPECTRAL/packet/manuscript.md) (Git blob `a52236bfead4e415559207758de0cccac853b020`).

## Original mathematical argument (verbatim)

Let $\mu_{l,f}$ be the diagonal energy–momentum spectral measure of a one-field vacuum vector, and write $u(p)=\operatorname{time}(p)$. The open physical hypothesis **H1-32** asserts that under the formal gauge, Wilson, hierarchy, curvature-field and stress-tensor assumptions, there are common $a,\tau>0$ and $0\le q<e^{-\tau a}$ such that for each label $l$ and test function $f$ there is a constant $A_{l,f}$ with

$$\int_{u>0}e^{-n\tau u}\,d\mu_{l,f}\le A_{l,f}q^n\qquad(n\in\mathbb N).$$

The scalar **H2-32** says that for any finite measure $\mu$ satisfying this inequality, $\mu(\{0<u<a\})=0$. Its mechanism is elementary: on $0<u<a$, $e^{-n\tau u}\ge e^{-n\tau a}$, hence

$$\mu(\{0<u<a\})\,e^{-n\tau a}\le A q^n.$$

Because $q e^{\tau a}<1$, the right-hand ratio tends to zero, proving band exclusion. The checked reduction uses H2-32 for every one-field generator, identifies vanishing diagonal band measure with vanishing spectral projection, extends this through the linear span, removes the vacuum contribution, and invokes the existing local real-time cosine-escape theorem. The resulting implication to the centered one-field parent criterion is [merged PR #333550](https://github.com/lefttosolve2/open-math-agents/pull/333550). H1-32 is not established by this argument.

The upstream H2-32 target was independently proved and merged in [PR #368505](https://github.com/lefttosolve2/open-math-agents/pull/368505), authored by a different contributor. The [author's exact H2-32 file and checker record](https://github.com/ilakkmanoharan/ilak-conjectures/blob/main/research/yang-mills-h2-verified-2026-12-25/README.md#ym-32--laplace-band-exclusion) are archived separately and were not that merged upstream file.

## Numbered hypotheses / proof targets

- [R1.H90](hypotheses/R1.H90.md)
- [R1.H1](hypotheses/R1.H1.md)
- [R1.H2](hypotheses/R1.H2.md)
