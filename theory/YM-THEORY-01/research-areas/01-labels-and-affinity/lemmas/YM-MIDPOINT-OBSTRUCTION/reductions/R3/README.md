# YM-MIDPOINT-OBSTRUCTION.R3 — 4. The full-history midpoint bound fails on this rectangular family

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/01-labels-and-affinity/lemmas/YM-MIDPOINT-OBSTRUCTION/packet/manuscript.md) (Git blob `3abf88dbf911dd5a764b0bb56fe274c2b81bba61`).

## Original mathematical argument (verbatim)

For any transport F as in Section 1, f_w is gauge invariant and changes sign under the terminal center twist (or its inverse, identical for SU(2)). Therefore the law of Ybar under nu is the negative of its law under mu. Set E={Ybar>0}. Chebyshev and (4) yield
    mu(E^c) <= K0/(m c_*^2), nu(E) <= K0/(m c_*^2).
Cauchy-Schwarz applied separately to E,E^c then gives
    A(mu,nu) <= sqrt(mu(E)nu(E))+sqrt(mu(E^c)nu(E^c))
              <= min(1, 2 sqrt(K0/(m c_*^2))).
Thus
    I(F) >= max(0, (1/2) log(m c_*^2/(4 K0))).                    (5)
This lower bound is transport-independent within the specified endpoint class, including tree alignment, path spreading, or arbitrary auxiliary randomization. It arises already from a gauge-invariant endpoint observation; changing internal histories cannot remove it. Therefore the proposed supremum over unrestricted rectangular lattices is infinite at any fixed 0<beta<1/28, L>=3 and b>=1. The physical-time choice b=ceil(tau/a) is consistent at a fixed spacing a. The same argument works along any sequence for which the uniform lower correlation and transverse variance estimates imply m c_*^2/K0 -> infinity; our explicit constants do not establish this along running beta or growing L,b.

This counterexample is to a **sufficient global overlap criterion**, not to the confinement or mass-gap problem. In the very same strong-coupling regime the full centered transfer contracts uniformly: the conditional oscillation comparison across time separation b bounds the maximum one-coordinate oscillation of each of the forward and reverse endpoint conditional channels by alpha^b/(1-alpha) times the input maximum. Iterating their positive self-adjoint composition and taking spectral-moment roots proves the centered norm bound min(1,alpha^b/(1-alpha)); see MultiscaleWilsonBounds.md for the proof and passage to the stationary ground law. Since alpha<1/2 this is a strict contraction at b>=1, independent of volume. Hence even a genuinely interacting non-Abelian Wilson kernel can have strong contraction and vanishing global terminal-twist affinity at once. Rectangular limits with L fixed are not the usual isotropic infinite-volume/continuum limit. In cubic boxes L grows, c_* may decay too rapidly; and beta(a)->infinity invalidates the particular Dobrushin bound. Neither a positive nor a negative answer for the intended weak-coupling isotropic trajectory follows from (5).

## Numbered hypotheses / proof targets

- [R3.H90](hypotheses/R3.H90.md)
