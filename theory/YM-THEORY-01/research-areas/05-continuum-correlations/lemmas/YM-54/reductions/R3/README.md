# YM-54.R3 — 4. Nontriviality and finite-energy witness (54-N)

**Scope:** Analytical obstruction / scope limitation.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/05-continuum-correlations/lemmas/YM-54/packet/manuscript.md) (Git blob `aed295c1cc2bce44caa484be232cbe8eb8d5c489`).

## Original mathematical argument (verbatim)

For centered finite-cutoff unit-normalized or uniformly bounded vectors $v_n$ in the physical Hilbert spaces, let $H_n\ge0$ be their positive transfer Hamiltonians. Assume $\|v_n\|^2\to q>0$ and normalized or unnormalized quadratic forms converge at some $t>0$, with
$$\liminf_n\langle v_n,e^{-tH_n}v_n\rangle\ge r>0.$$
If a compatible strongly continuous continuum semigroup already exists on a reconstructed limit vector, the limiting vector has norm squared $q$ and autocorrelation at least $r$, hence is nonzero and has nonzero finite-energy spectral mass. Indeed, with spectral measure $\mu$ of total $q$, for any $R$ with $q e^{-tR}<r$, $\mu([0,R])\ge r-q e^{-tR}>0$. A sufficient uniform finite-energy bound $\langle v_n,H_n v_n\rangle\le M$ with norms squared bounded below by $q_0>0$ gives autocorrelation at least $q_0 e^{-t M/q_0}$ by Jensen. The finite-cutoff vectors must be nonvacuum and must arise from actual gauge-invariant local fields. A centered variance that collapses to zero yields a trivial limit; a sequence with all excited energy escaping to infinity can have positive norms but vanishing positive-time correlation.

## Numbered hypotheses / proof targets

- [R3.H90](hypotheses/R3.H90.md)
- [R3.H101](hypotheses/R3.H101.md)
- [R3.H102](hypotheses/R3.H102.md)
- [R3.H103](hypotheses/R3.H103.md)
