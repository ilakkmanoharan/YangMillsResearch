# YM-55-W3.R4 — 5. Corrected reconstruction and gap transfer

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/06-relativistic-reconstruction/lemmas/YM-55-W3/packet/manuscript.md) (Git blob `0060c170f2225a82afd35f66db363c0d9878bd81`).

## Original mathematical argument (verbatim)

In addition to compatible all-order distributional convergence and full Euclidean covariance, the chosen corrected Osterwalder--Schrader reconstruction theorem [4--5] requires appropriate regularity and growth (including the corrected linear growth/analyticity conditions in the relevant formulation), permutation symmetry/locality-compatible fields and reflection positivity on all positive-time polynomial tests. Reflection positivity passes from finite lattice Gram forms if all reflected products and discretizations converge. Clustering/vacuum uniqueness and nontriviality must be established; the correlation family must be identified with the required Yang--Mills theory, not merely an unrelated Gaussian field.

Assume compatible norm and time matrix-element convergence on a dense continuum physical centered space, a reconstructed strongly continuous positive self-adjoint contraction semigroup $e^{-tH}$, and a uniform cutoff gap at fixed time $\tau$ for all centered physical vectors: $\langle f_a,P_a^{b_a}f_a\rangle\le q\|f_a\|^2$, $b_a a\to\tau$, $0<q<1$. Limit and density give $e^{-\tau H}\le qI$ on the vacuum complement. By the spectral theorem
$$\operatorname{spec}(H|_{\Omega^\perp})\subset[-\log q/\tau,\infty).$$
This conditional argument from W2 requires the actual charged/neutral assembly, nonzero physical correlations (YM-54-W3), and full reconstruction. The explicit rotation-defect, growth, volume and physical-gap conditions are open. Exact tests concern discrete summation by parts and finite differences; the Lean companions do not formalize OS reconstruction.

## Numbered hypotheses / proof targets

- [R4.H90](hypotheses/R4.H90.md)
