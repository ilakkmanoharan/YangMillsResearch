# L5D.R1 — 1. The actual edge form (D1)

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/02-charged-sector/lemmas/L5D/packet/manuscript.md) (Git blob `29b0ee1427829aed96d087d293d5ab348260e41a`).

## Original mathematical argument (verbatim)

With $w(u,v,r)$ from L5A and a nontrivial character $\chi:Z\to\mathbb C$ with $|\chi|=1$, a character-sector function has the form $f(u,g)=\chi(g)F(u)$ (the opposite convention complex conjugates the character and leaves all energy estimates unchanged). Its norm squared is $E_{\bar\pi}|F|^2$. Its Dirichlet form is exactly
$$D_\chi(F)=\tfrac12\sum_{u,v,r}w(u,v,r)|F(u)-\chi(r)F(v)|^2 .$$
This follows by summing out the initial orientation. The neutral form has the same weights without the phase. The inequality $||A|-|B||\le|A-\chi(r)B|$ gives $D_0(|F|)\le D_\chi(F)$.

Fix $z$ with $\chi(z)\ne1$. Define $m(u,v,r)=\min(w(u,v,r),w(u,v,zr))$, $M=\sum m$, and
$$d(v)=\frac{\sum_{u,r}m(u,v,r)}{\bar\pi(v)}.$$
Stationarity gives $0\le d(v)\le1$ and $E_{\bar\pi}d=M$.

**Theorem D1 (matched transition energy).** Set $k_\chi=|1-\chi(z)|^2/8>0$. Then
$$D_\chi(F)\ge k_\chi E_{\bar\pi}d|F|^2.$$
*Proof.* Let $e_r=|F(u)-\chi(r)F(v)|^2$. The sum $\sum m(e_r+e_{zr})\le2\sum we_r=4D_\chi$. The first term is dominated by $w_r$; for the second reindex $r\mapsto zr$ and use $m_r\le w_{zr}$. For complex numbers $A,B,C$, $|A-B|^2+|A-C|^2\ge\frac12|B-C|^2$ by completing the square around $(B+C)/2$. Take $B=\chi(r)F(v),C=\chi(zr)F(v)$. Therefore $4D_\chi\ge\frac12|1-\chi(z)|^2\sum m|F(v)|^2$, as asserted. QED.

## Numbered hypotheses / proof targets

- [R1.H90](hypotheses/R1.H90.md)
- [R1.H101](hypotheses/R1.H101.md)
- [R1.H102](hypotheses/R1.H102.md)
- [R1.H103](hypotheses/R1.H103.md)
