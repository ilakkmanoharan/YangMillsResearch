# L5E3-W.R2 — 3. Variance tensorization in the actual Gibbs law

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/03-neutral-sector/lemmas/L5E3-W/packet/manuscript.md) (Git blob `c879ae666c7abf96e2fe6aab500fdf5292303f9c`).

## Original mathematical argument (verbatim)

Set $R=M^{-1}\sum_i R_i$, the random-link heat-bath operator. It is a positive self-adjoint stationary contraction. Use maximal-coupling heat-bath updates with the same uniformly sampled link. For any two inputs, telescoping single-coordinate changes bounds the probability of new mismatch at the updated link $i$ by $\sum_j C_{ij}1_{U_j\ne V_j}$. With Hamming distance $d_H$, the unconditional expected distance after one step is consequently at most
$$\left(1-\frac{1-\rho}{M}\right)d_H.$$
Iterating and using a stationary second input gives for bounded centered $f$, $|R^n f(U)|\le2\|f\|_\infty M r^n$ with $r=1-(1-\rho)/M$. Thus $|\langle f,R^nf\rangle|\le2M\|f\|_\infty^2 r^n$. The spectral theorem for the positive contraction implies the spectral measure of every bounded centered $f$ is supported in $[0,r]$: mass above $r+\delta$ would contradict this inequality as $n\to\infty$. Bounded centered functions are dense, so $\|R|_{1^\perp}\|\le r$. Therefore
$$\operatorname{Var}_{\mu_\beta}(f)\le\frac1{1-18\beta}\sum_i \mathbb E_{\mu_\beta}[\operatorname{Var}(f\mid U_{\ne i})].$$
The result holds with arbitrary fixed boundary links; the assumption is $18\beta<1$.

The transfer ground-state slice law $\pi=h^2\lambda$ is the infinite periodic temporal-length limit of the marginal of the spatial slice. For a function of the slice alone, all terms for exterior links vanish; conditioning on the entire complement of a link can only decrease expected conditional variance relative to conditioning just on the other slice links. It follows at finite temporal length that the same tensorization inequality holds for the slice marginal, and then for $\pi$. To justify this last limit for bounded functions, the strictly positive compact continuous transfer has a simple top eigenvalue and strictly smaller remaining eigenvalues in modulus. The normalized temporal periodic marginal converges in total variation with uniformly convergent density (use $T$ Hilbert–Schmidt, the eigen-expansion for $T^{N-2}$ and bounded $L^2$ kernel rows). The inequality passes under this uniform convergence: expected conditional variance is the infimum of $\mathbb E|f-g(U_{\ne i})|^2$ over bounded predictors (clamp to the range of bounded $f$, or separately clamp real and imaginary parts), hence converges uniformly under total variation. Bounded functions are dense, and conditional projections are contractions. This is a result for the ground slice measure, not a claim that the latter is finite-range.

## Numbered hypotheses / proof targets

- [R2.H90](hypotheses/R2.H90.md)
- [R2.H101](hypotheses/R2.H101.md)
