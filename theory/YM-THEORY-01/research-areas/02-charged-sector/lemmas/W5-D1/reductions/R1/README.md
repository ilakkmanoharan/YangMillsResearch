# W5-D1.R1 — 2. R1: sequential inverse moments

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/02-charged-sector/lemmas/W5-D1/packet/manuscript.md) (Git blob `d49bd67d18b193c1ad55885bec02fde64aec97cf`).

## Original mathematical argument (verbatim)

Choose a finite increasing filtration $\mathcal F_0\subset\cdots\subset\mathcal F_J$ of endpoint information, starting trivial and ending in the full endpoint sigma algebra (on a standard Borel gauge quotient, these may be successive sets of invariant observables, with the last sigma algebra including any missing information). Let $L_{g,j}=E_M[dQ_g/dM\mid\mathcal F_j]$, positive almost surely. Set $r_{g,j}=L_{g,j}/L_{g,j-1}$. For $p>0$, suppose deterministic $k_{g,j}\ge0$ obey

$$E_M[r_{g,j}^{-p}\mid\mathcal F_{j-1}]\le e^{k_{g,j}},\qquad\sum_{j=1}^J k_{g,j}\le K.$$

**Theorem 1 (proved conditional implication).** Under these hypotheses,
$$M(-\log(m\min_g w_g)>s)\le \min(1,m e^{K-ps}),\qquad s\ge0.$$

Proof. $L_{g,0}=1$ and $L_{g,J}=mw_g$. Since $L_{g,j-1}^{-p}$ is measurable at the preceding stage, the tower identity gives $E_M L_{g,j}^{-p}\le e^{k_{g,j}}E_M L_{g,j-1}^{-p}$. Induction and Markov's inequality give $M(L_{g,J}<e^{-s})\le e^{K-ps}$. Union over $g$. This also works with a nontrivial initial sigma algebra if its inverse moment is separately budgeted. Integrating the tail, with $s_0=(\log m+K)/p$, yields
$$E_M[-\log(m\min w_g)]\le s_0+1/p.$$
The same bound gives uniform integrability: $E[X1_{X>L}]=L M(X>L)+\int_L^\infty M(X>s)ds$ for $X=-\log(m\min w_g)\ge0$. Thus $\sup_a E[X1_{X>L}]\to0$ if $K,p,m$ are uniform. This is stronger than merely bounded expected entropy.

All steps are exact for a finite-cutoff Wilson law, conditional on the specified stage budgets. A filtration that omits information cannot replace the final stage: conditional expectation may hide severe posterior tails. The new target is a sum of conditional inverse moments, not pointwise full-cut energy comparison.

## Numbered hypotheses / proof targets

- [R1.H90](hypotheses/R1.H90.md)
- [R1.H1](hypotheses/R1.H1.md)
- [R1.H101](hypotheses/R1.H101.md)
- [R1.H102](hypotheses/R1.H102.md)
