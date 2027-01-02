# YM-54.R1 — 2. Conditional diagonal compactness (54-C)

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/05-continuum-correlations/lemmas/YM-54/packet/manuscript.md) (Git blob `aed295c1cc2bce44caa484be232cbe8eb8d5c489`).

## Original mathematical argument (verbatim)

Take an admissible ordered-limit sequence $(a_n,V_n)$, or perform the following extraction at fixed physical volume followed by a second compatible increasing-volume extraction. Assume for every $k$ and field tuple there are constants $C_k,N_k$, uniform along the sequence, with
$$|S_n^{(k)}(f_1,\ldots,f_k)|\le C_k\prod_{j=1}^k p_{N_k}(f_j),$$
where $p_N(f)=\max_{|\alpha|,|\beta|\le N}\sup_x|x^\alpha\partial^\beta f(x)|$ is an increasing Schwartz seminorm (one may include the sup norm). A uniform polynomial seminorm bound on the full Schwartz test space of $k$ variables is an alternative.

**Theorem.** A subsequence converges on every field word and test tuple in the countable core. The limits extend uniquely as continuous multilinear functionals, with the same bound, to all Schwartz tests; under the usual Schwartz kernel theorem they define tempered distributions on product space.

**Proof.** Enumerate all finitely many test arguments and field types per word as a single countable list of scalar sequences. Each is bounded, so repeated subsequence extraction gives convergence for each entry; select the diagonal subsequence. Linearity relations hold along the sequence and hence in the limit. Extend the rational complex linear maps by continuity to complex multilinear functionals: differences of tuples telescope into at most $k$ terms each involving one small seminorm difference and bounded other factors. This proves Cauchy convergence, independence of approximants, and the same bound. A continuous multilinear functional on Schwartz factors has a distributional kernel by the Schwartz kernel theorem. This is a subsequence existence statement, not uniqueness or full scaling convergence.

## Numbered hypotheses / proof targets

- [R1.H90](hypotheses/R1.H90.md)
