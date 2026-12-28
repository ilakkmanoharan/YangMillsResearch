# YM-54-W.R3 — 4. Positive action measure tightness

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/05-continuum-correlations/lemmas/YM-54-W/packet/manuscript.md) (Git blob `042e307d264b9b4b2fdd83f8bd7060a0b9da603c`).

## Original mathematical argument (verbatim)

Define locally finite positive measures
$$\xi_a=\frac{\beta(a)}{1+\log\beta(a)}a^4\sum_{x}s_{p(x)}\delta_x\qquad(\beta(a)\ge1).$$
For every compact $K$, $\sup_a\mathbb E\xi_a(K)<\infty$. To prove tightness of the laws on nonnegative Radon measures in the vague topology, choose an exhaustion $K_n$ with interiors exhausting $\mathbb R^4$, and nonnegative compactly supported continuous functions $\varphi_n\ge1$ on $K_n$. For any $\varepsilon>0$, choose $B_n$ so the probability of $\xi_a(\varphi_n)>B_n$ is at most $\varepsilon 2^{-n}$. Markov's inequality and the union bound give simultaneous bounds with probability at least $1-\varepsilon$. The closed set of Radon measures satisfying all these bounds is vaguely compact by the local mass compactness theorem (diagonal weak compactness on compact supports). Thus the laws are tight; subsequential distributional limits exist. These limits might be zero, deterministic or otherwise fail field identities. The expectation bound alone gives no uniform $k$th moments at this normalization for $k\ge2$ and no uniform integrability of moments. The same reasoning gives local boundedness in probability of centered signed measures by subtracting deterministic mean measures. This is a restricted random-measure compactness theorem, *not* OS Schwinger moment convergence.

## Numbered hypotheses / proof targets

- [R3.H90](hypotheses/R3.H90.md)
