# L5E3-W2.R3 — 4. Influence certificate and counterexample

**Scope:** Analytical obstruction / scope limitation.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/03-neutral-sector/lemmas/L5E3-W2/packet/manuscript.md) (Git blob `d97d8a2cfe47f0b389952174ed5c91200d113d12`).

## Original mathematical argument (verbatim)

For exteriors $X,Y$ in the two projection ranges under the parent conditional law, suppose $d\nu_{XY}=q\,d(\nu_X\otimes\nu_Y)$. Mean-zero unit $u(X),v(Y)$ have correlation $\int uv(q-1)d(\nu_X\otimes\nu_Y)$. Cauchy–Schwarz gives
$$r\le\min\{1,\|q-1\|_2\}.$$
Summable conditional chi-square square roots uniform over boundaries and scales therefore suffice; this is a strong conditional criterion, not a weak-coupling assertion.

Actual Wilson conditional laws factorize across parts with no common plaquette after fixing all separator links, because their exponential terms and Haar factors split. Independence need not persist after integrating the separator. For unbiased sign $S$, let sign bits $X,Y$ be conditionally independent given $S$, with $\Pr(X=S)=\Pr(Y=S)=1-\epsilon$. Then $\mathbb E[XY]=(1-2\epsilon)^2\to1$ despite full support for $0<\epsilon<1/2$. Thus local conditional independence is not uniform mixing. Strong-coupling Dobrushin bounds cannot be extended to large $\beta$ merely by extrapolation.

## Numbered hypotheses / proof targets

- [R3.H90](hypotheses/R3.H90.md)
