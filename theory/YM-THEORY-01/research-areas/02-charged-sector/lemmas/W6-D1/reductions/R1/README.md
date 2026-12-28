# W6-D1.R1 — 2. R1: quadratic conditional inverse-moment bound

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/02-charged-sector/lemmas/W6-D1/packet/manuscript.md) (Git blob `7b2fa668dc8112096ff93d726ee3ebf00c3e979c`).

## Original mathematical argument (verbatim)

Let $\mathcal F_0$ be trivial and $\mathcal F_J$ the full endpoint information, including residual gauge-invariant variables. Write $L_{g,j}=E_M[L_g\mid\mathcal F_j]$ and $r_{g,j}=L_{g,j}/L_{g,j-1}$. Then $E_M[r_{g,j}\mid\mathcal F_{j-1}]=1$.

**Theorem 1.** Suppose the conditional essential range of $X=\log r_{g,j}$ lies in an interval of length $\delta_{g,j}$, deterministic but possibly differently centered for each preceding history. For every $p>0$,

$$\log E_M[r_{g,j}^{-p}\mid\mathcal F_{j-1}]\le \frac{p(p+1)}8\delta_{g,j}^2.$$

Proof. Fix a preceding history. The cumulant function $f(s)=\log E e^{sX}$ satisfies $f(0)=f(1)=0$. Differentiate twice: $f''(s)=\operatorname{Var}_s X\le\delta^2/4$ by the range variance inequality, which follows by comparing to the midpoint of the interval. Thus $g(s)=f(s)-\delta^2 s^2/8$ is concave. The slope on [-p,0] is at least the slope on [0,1], so $-g(-p)/p\ge-\delta^2/8$. Rearrange to obtain the result.

With $K_g=p(p+1)\sum_j\delta_{g,j}^2/8$, the conditional tower identity gives $E_M L_g^{-p}\le e^{K_g}$. Union and Markov yield

$$M(-\log\min_g L_g>s)\le\min(1,m e^{\max K_g-ps}).$$

Consequently a uniform squared budget implies uniformly integrable negative logarithmic tails and W5-D1's inverse-moment target. For example, a bound $\delta_j\le Ca$ and at most $B/a$ stages would suffice, **only if the final residual stage is included**. This is a sufficient condition, not an estimate derived for Wilson. A divergent bound for that residual cannot be discarded.

## Numbered hypotheses / proof targets

- [R1.H90](hypotheses/R1.H90.md)
- [R1.H1](hypotheses/R1.H1.md)
