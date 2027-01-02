# L5F.R2 — 2. Microscopic gap and physical duration (F1)

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/04-spectral-assembly/lemmas/L5F/packet/manuscript.md) (Git blob `2ba1b800d0d2281c5155075c2138cefee04b0079`).

## Original mathematical argument (verbatim)

**Theorem F1.** Under these hypotheses,
$$B_1\ge g_1\ge \frac{\theta B a}{\tau+a}\ge\frac{\theta B}{2\tau}a.$$
*Proof.* Positivity gives $g_b=1-(1-g_1)^b\le b g_1$ by the Bernoulli inequality. The upper bound $a b\le\tau+a$ follows from the ceiling. Centered compression cannot have greater norm than $P$; its gap is therefore at least the uncompressed gap, $B_1\ge g_1$. Combine $\theta B\le g_b$ and $a\le\tau$. QED.

For the positive spectral transfer, write $H_a=-a^{-1}\log P$ on its nonzero spectral subspace (zero eigenvalues may be treated as infinite energy; the continuous-time semigroup requires attention to the physical subspace). The nonzero centered spectral energies satisfy
$$\Delta_a\ge \frac{-\log(1-\theta B)}{ab}\ge\frac{-\log(1-\theta B)}{2\tau}>0$$
for $0<\theta B<1$, with the degenerate full-contraction case handled separately. In particular physical-duration contraction is uniform. As $a\to0$, $ab\to\tau$; no assumption that $b a=\tau$ exactly.

## Numbered hypotheses / proof targets

- [R2.H90](hypotheses/R2.H90.md)
- [R2.H101](hypotheses/R2.H101.md)
- [R2.H102](hypotheses/R2.H102.md)
- [R2.H103](hypotheses/R2.H103.md)
