# YM-55-W3.R3 — 4. Counterexample: reflection positivity is insufficient

**Scope:** Analytical obstruction / scope limitation.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/06-relativistic-reconstruction/lemmas/YM-55-W3/packet/manuscript.md) (Git blob `0060c170f2225a82afd35f66db363c0d9878bd81`).

## Original mathematical argument (verbatim)

Take a stationary centered Gaussian field with covariance $C(x)=\prod_{i=1}^4 e^{-|x_i|}$. Each one-dimensional factor is positive definite (Fourier transform proportional to $(1+p^2)^{-1}$); their product is positive definite and defines the Gaussian correlation family. It is invariant under translations, coordinate permutations and sign flips. For time reflection and positive times $t,s$, reflected covariance is $e^{-(t+s)}\prod_{i=1}^3 e^{-|x_i-y_i|}$, a positive kernel: the time factor is rank one and the spatial covariance is positive definite. Gaussian reflection positivity for polynomials follows by Wick expansion, or from the stationary Ornstein--Uhlenbeck time process with spatial covariance and conditional independence of past/future given the time-zero Gaussian field. Yet $C(1,0,0,0)=e^{-1}$ while $C(1/\sqrt2,1/\sqrt2,0,0)=e^{-\sqrt2}$. Thus even hypercubic symmetry, translation invariance and coordinate-time reflection positivity do not ensure Euclidean rotations. This is a counterexample to that inference, not a Wilson counterexample.

## Numbered hypotheses / proof targets

- [R3.H90](hypotheses/R3.H90.md)
