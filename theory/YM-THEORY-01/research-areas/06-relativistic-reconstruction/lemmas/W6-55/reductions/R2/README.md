# W6-55.R2 — 3. R2: loop accumulation

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/06-relativistic-reconstruction/lemmas/W6-55/packet/manuscript.md) (Git blob `a93023ed9259881d9215720566e163e24a904c4a`).

## Original mathematical argument (verbatim)

For axis lattice closed loops of length at most ell, suppose the link consistency error in operator norm is at most $Ca^2$. Use reverse traversal derivatives by differentiating $U^{-1}$, which preserves the norm of the error. Derivative of the ordered product is the sum of terms with one differentiated link. The remaining factors are unitary, so the normalized trace error is bounded by the sum of link errors, at most $C\ell a$. This proves first-order consistency of the unweighted loop derivative on smooth sampled connections. No assertion of continuous coordinate rotation of the lattice itself is made.

A volume-weighted sum $a^4$ of this same loop deformation would instead tend to zero even when the rotation derivative is nonzero. For example choose an embedded Abelian smooth connection with nonzero constant curvature components F12 and F13 proportional to a single traceless diagonal generator. A rectangular 12-loop rotated infinitesimally into the 13 plane changes its flux by a nonzero multiple of its area; the normalized trace of its holonomy is a cosine in SU(2), whose derivative is nonzero for generic flux. This distinguishes the loop derivative from a volume-integrated local observable, for which smearing and its normalization must be handled separately.

## Numbered hypotheses / proof targets

- [R2.H90](hypotheses/R2.H90.md)
- [R2.H1](hypotheses/R2.H1.md)
- [R2.H101](hypotheses/R2.H101.md)
- [R2.H102](hypotheses/R2.H102.md)
- [R2.H103](hypotheses/R2.H103.md)
