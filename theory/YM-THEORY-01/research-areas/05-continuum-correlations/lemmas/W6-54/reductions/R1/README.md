# W6-54.R1 — 2. R1: a polynomial one-link lower bound

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/05-continuum-correlations/lemmas/W6-54/packet/manuscript.md) (Git blob `e7b01c916c2d7a21f598631fe019fc24cfbf983f`).

## Original mathematical argument (verbatim)

Identify SU(2) with unit quaternions q on the unit sphere S3, with Haar probability equal to uniform surface probability. Condition on all links except e. The at most k neighboring plaquette normalized traces are linear in q with unit coefficient vectors, including reversed orientations (inversion is quaternion conjugation). Hence the conditional density is proportional to $\exp(t q_0)$ after an orthogonal rotation, with $0\le t\le k\beta$. A chosen adjoining plaquette trace is a unit linear functional of q after the same rotation.

**Theorem 1.** There is a numerical constant C>0, independent of t and the conditioning, such that the variance of every unit linear functional under this density is at least $C(1+t)^{-2}$. Thus

$$\operatorname{Var}(\tfrac12\operatorname{ReTr}U_p)\ge C(1+k\beta)^{-2}.$$

Proof. Let $r=(1+t)^{-1/2}$, $q_0=\cos\theta$ and $q_\perp=\sin\theta\,u$, with u uniform on S2 independent of theta. The angular density is proportional to $e^{-t(1-\cos\theta)}\sin^2\theta$ on [0,pi]. Its normalizer is at most $C_0r^3$: for $t\ge1$, use $1-\cos\theta\ge2\theta^2/\pi^2$, $\sin^2\theta\le\theta^2$ and integrate the resulting Gaussian on [0,infinity); for $t\le1$, use boundedness and $r\ge1/\sqrt2$.

Both intervals I=[r/4,r/2] and J=[r,5r/4] have probability at least a fixed p>0. Indeed $\sin\theta\ge2\theta/\pi$ there, $t(1-\cos\theta)\le t\theta^2/2\le25/32$, and integrating $\theta^2$ on either interval gives a fixed positive multiple of $r^3$. On I and J the values of cos(theta) differ by at least $\cos(r/2)-\cos r=\int_{r/2}^r\sin s\,ds\ge3r^2/(4\pi)$. The independent-copy variance identity then gives axial variance at least $p^2(3r^2/(4\pi))^2$. Transverse covariance is $E\sin^2\theta/3$ times the identity, bounded below by a constant times $r^2$ using J; cross covariance vanishes by symmetry. All eigenvalues are therefore bounded below by $Cr^4$ as $r\le1$. Conditional variance and the law of total variance prove the plaquette claim.

This is a nonuniform bound in beta, for SU(2) only. It also holds for limits of these finite probability measures in which the bounded plaquette observable converges in distribution and k remains bounded. A slice transfer vector with the corresponding law still requires the ground-state/infinite-time identification.

## Numbered hypotheses / proof targets

- [R1.H90](hypotheses/R1.H90.md)
- [R1.H1](hypotheses/R1.H1.md)
