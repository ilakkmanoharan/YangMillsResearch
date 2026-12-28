# L5D3-W4.R2 — 3. Sufficient uniform posterior bounds

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/02-charged-sector/lemmas/L5D3-W4/packet/manuscript.md) (Git blob `8c76291d233eeeaca4dc9a4d33eb9b32344d06fc`).

## Original mathematical argument (verbatim)

**Theorem 2.** Set $J_a=\mathbb E_{\bar Q}[-\log(m\min_g w_g)]$. Since $\sum_g w_g\log w_g\le0$ and each permuted coordinate is at least $\min w$,
$$D(Q\Vert Q_z)\le\log m+J_a.$$
By the layer-cake formula,
$$J_a=\int_0^\infty\bar Q(m\min w<e^{-s})\,ds.$$
A uniform bound $\bar Q(m\min w<e^{-s})\le A e^{-\alpha s}$, $\alpha>0$, would imply $D(Q\Vert Q_z)\le\log m+A/\alpha$. Jensen also gives $\mu\ge e^{-J_a}$.

**Theorem 3.** A weaker sufficient condition is $\bar Q(m\min w\ge c)\ge\eta>0$, which implies $\mu\ge c\eta$. The posterior variance gives an alternative:
$$\mu\ge1-\sqrt{(m-1)\mathbb E_{\bar Q}\chi^2(w\Vert u)},\quad
\chi^2(w\Vert u)=m\sum_g(w_g-1/m)^2.$$
To prove this, put $d=1/m-\min w$. The other $m-1$ deviations sum to $d$; Cauchy–Schwarz gives $\chi^2\ge m^2d^2/(m-1)$. Average and apply Jensen. The bound is useful when its right side is positive. A positive uniform common component can feed the W3 charged-sector reduction only after checking the actual orbit averaging and physical normalization.

## Numbered hypotheses / proof targets

- [R2.H90](hypotheses/R2.H90.md)
- [R2.H101](hypotheses/R2.H101.md)
- [R2.H102](hypotheses/R2.H102.md)
- [R2.H103](hypotheses/R2.H103.md)
