# YM-CONDITIONAL-SPECTRAL.R2 — 3. Orthogonal-sector bounded-time reduction (YM-33)

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/04-spectral-assembly/lemmas/YM-CONDITIONAL-SPECTRAL/packet/manuscript.md) (Git blob `a52236bfead4e415559207758de0cccac853b020`).

## Original mathematical argument (verbatim)

For a vector $v$ orthogonal to the one-field vacuum span and to the vacuum, let $\mu_v$ be its finite diagonal spectral measure and

$$F_v(n)=\int e^{-n\tau|u|}\,d\mu_v.$$

The open physical hypothesis **H1-33** asserts a common $\tau>0$ with $F_v(n+1)\le\tfrac12 F_v(n)$ for every eligible $v$ and every $n$. Induction gives $F_v(4)\le F_v(0)/16=\mu_v(X)/16$.

The scalar **H2-33** says that if a finite positive measure $\mu$ satisfies

$$\int e^{-s|u|}\,d\mu\le\mu(X)/16,$$

then some $t\in[0,8s]$ satisfies

$$\int\cos(tu)\,d\mu\le\mu(X)/2.$$

One route is to average $\cos(tu)$ over a bounded interval, exchange integrals using finiteness, and split the spectrum into low- and high-frequency regions. The exact constants and all measure-theoretic side conditions are those of the archived Lean proof, not an assertion that a heuristic averaging argument alone has been checked. Applying H2-33 at $s=4\tau$ yields $t\in[0,32\tau]$ and the parent cosine-correlation witness. The formal reassembly is [merged PR #336178](https://github.com/lefttosolve2/open-math-agents/pull/336178). H1-33 remains open.

The upstream H2-33 target was subsequently solved by a different contributor in [merged PR #369410](https://github.com/lefttosolve2/open-math-agents/pull/369410), using a different averaging bound. The [author's archived H2-33 proof file and checker record](https://github.com/ilakkmanoharan/ilak-conjectures/blob/main/research/yang-mills-h2-verified-2026-12-25/README.md#ym-33--fourier-averaging) are distinct from that upstream merged proof.

## Numbered hypotheses / proof targets

- [R2.H90](hypotheses/R2.H90.md)
- [R2.H1](hypotheses/R2.H1.md)
- [R2.H2](hypotheses/R2.H2.md)
