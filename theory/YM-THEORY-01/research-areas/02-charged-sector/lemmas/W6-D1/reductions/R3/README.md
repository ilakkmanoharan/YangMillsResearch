# W6-D1.R3 — 4. R3: finite Gibbs defect interpolation

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/02-charged-sector/lemmas/W6-D1/packet/manuscript.md) (Git blob `7b2fa668dc8112096ff93d726ee3ebf00c3e979c`).

## Original mathematical argument (verbatim)

For a bounded real defect H on a finite regularized path configuration space, let $d\nu_s=e^{sH}d\nu_0/E_{\nu_0}e^{sH}$, $0\le s\le1$. Then

$$D(\nu_0\|\nu_1)=\int_0^1(1-s)\operatorname{Var}_{\nu_s}H\,ds.$$

Proof. Twice differentiate the log partition function, subtract its tangent at zero, and apply the fundamental theorem of calculus. For an endpoint map E with exactly the required pushforward laws, data processing yields $D(E_*\nu_0\|E_*\nu_1)\le D(\nu_0\|\nu_1)$; convexity in the first argument yields $D(M\|Q_g)\le m^{-1}\sum_h D(Q_h\|Q_g)$. For a finite Wilson plaquette defect written as a difference of normalized real traces on a set S, the elementary bound $|H|\le2\beta |S|$ gives only a possibly divergent upper bound. Uniform covariance cancellation or bridge subtraction still requires an actual Wilson estimate. In particular an interpolation between arbitrary path laws whose endpoint marginals are not the required twists cannot establish this result.

## Numbered hypotheses / proof targets

- [R3.H90](hypotheses/R3.H90.md)
- [R3.H1](hypotheses/R3.H1.md)
- [R3.H101](hypotheses/R3.H101.md)
