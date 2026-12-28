# L5E3-W2.R1 — 2. Two overlapping blocks

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/03-neutral-sector/lemmas/L5E3-W2/packet/manuscript.md) (Git blob `d97d8a2cfe47f0b389952174ed5c91200d113d12`).

## Original mathematical argument (verbatim)

For parent $B$ with fixed exterior let $A_1,A_2$ cover $B$. In its conditional Hilbert space set $P_i f=\mathbb E[f\mid B\setminus A_i]$, orthogonal projections. Restrict to centered functions and let $r=\|P_1P_2\|\in[0,1]$. This equals maximum absolute centered correlation of unit functions in the two ranges, by the characterization of projection norm. For $S=P_1+P_2$,
$$\|Sf\|^2\le(1+r)(\|P_1f\|^2+\|P_2f\|^2)=(1+r)\langle f,Sf\rangle.$$
The cross term is bounded by $2|\langle P_1f,P_2f\rangle|\le r(\|P_1f\|^2+\|P_2f\|^2)$. Cauchy–Schwarz gives $\|Sf\|\le(1+r)\|f\|$ (including zero). Hence
$$(1-r)\operatorname{Var}(f)\le
\mathbb E\operatorname{Var}(f\mid B\setminus A_1)+\mathbb E\operatorname{Var}(f\mid B\setminus A_2).$$
The two-block loss is $(1-r)^{-1}$ for $r<1$; no independence is assumed.

## Numbered hypotheses / proof targets

- [R1.H90](hypotheses/R1.H90.md)
- [R1.H101](hypotheses/R1.H101.md)
