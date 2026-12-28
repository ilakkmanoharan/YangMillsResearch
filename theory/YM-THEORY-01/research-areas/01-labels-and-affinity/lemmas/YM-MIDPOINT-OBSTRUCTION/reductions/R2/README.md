# YM-MIDPOINT-OBSTRUCTION.R2 — 3. Transverse variance control for the stationary strong-coupling Wilson history

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/01-labels-and-affinity/lemmas/YM-MIDPOINT-OBSTRUCTION/packet/manuscript.md) (Git blob `3abf88dbf911dd5a764b0bb56fe274c2b81bba61`).

## Original mathematical argument (verbatim)

Assume now 0<beta<1/28. Put alpha=14 beta<1/2. Work first with a finite free-end temporal cylinder containing times 0 and b in its interior. Its factor-graph vertices are spatial-link variables at each integer time. The factors are temporal pairs and spatial plaquettes (end weights half). For different variables i,j, define D_ij=beta times the sum of factor weights containing both; D_ii=0. The conditional TV influence is at most D_ij: the log-likelihood ratio oscillation from changing j is at most 4 beta times the shared weight, and the elementary normalized likelihood-ratio TV bound is tanh of one-quarter of this oscillation, hence at most beta times the shared weight. There are four plaquettes each with three neighbors and two temporal pairs, giving row and column sums <=alpha. These estimates include fixed arbitrary exterior variables.

For observables U on coordinates A, W on disjoint B, set delta_i(U)=sup of change when only i changes, osc(W)=sup W-inf W. Conditional comparison gives
    |Cov(U,W)| <= osc(W) sum_{i in A} delta_i(U) sum_{j in B} R_ij,
    R=sum_{n>=1} D^n.                                              (3)
Indeed condition on B, and compare the conditional laws on its complement using maximal-coupled random-scan single-coordinate Gibbs updates. The vector of mismatch probabilities after an update is bounded by ((1-1/N)I+D_FF/N) times the old vector plus D_FB times the boundary mismatch vector divided by N, where F is the set of unfixed coordinates and N=|F|. Iterating the contracting nonnegative matrix yields the bound (I-D_FF)^(-1)D_FB, dominated by R. Telescoping U along coordinate differences bounds the oscillation of E[U|B]; covariance with W is bounded by the product of those two oscillations. This proves (3), without an assumption on the mixing of the Wilson transfer. All row sums of R are <=alpha/(1-alpha).

For each winding line w, put Y_w=f_w(X_0) f_w(X_b), with support A_w of size 2L (b>=1), |Y_w|<=4 and osc(Y_w),delta_i(Y_w)<=8. Distinct lines have disjoint supports, including at both times. Its diagonal variance is <=16. Apply (3), sum over distinct lines, and use the row-sum bound:
    sum_{w'} |Cov(Y_w,Y_w')| <= 16 + 128 L alpha/(1-alpha) =: K0.
Consequently for the empirical transverse average Ybar=m^{-1} sum_w Y_w,
    Var(Ybar) <= K0/m.                                              (4)
The estimates apply to every finite cylinder with free ends and any length extending beyond times 0,b. For each fixed finite spatial torus, the marginal of an increasingly long free-end cylinder converges to the true stationary ground history law: the end weights give positive boundary vectors, and powers of the compact strictly positive transfer converge after Perron normalization to the Perron projection by its simple dominant eigenvalue. Continuity of bounded observables passes (4) to mu. There is no assumption that the Perron vector h itself has a local Gibbs specification. By translation invariance E_mu Ybar=c_b>=c_* given by (2).

## Numbered hypotheses / proof targets

- [R2.H90](hypotheses/R2.H90.md)
