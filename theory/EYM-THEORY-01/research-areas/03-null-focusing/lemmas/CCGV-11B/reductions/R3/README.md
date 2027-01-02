# CCGV-11B.R3 — 4. Corollary: magnetic amplitude lower bound

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/EYM-THEORY-01/research-areas/03-null-focusing/lemmas/CCGV-11B/packet/manuscript.md) (Git blob `5ea1120411cc48cbdbcb82fe39b24794b2240f3d`).

## Original mathematical argument (verbatim)

In a purely magnetic SU(2) spherical ansatz, in normalized angular basis the mixed angular field strengths have squared norm proportional to $w_v^2$ and $w_v^2\sin^2\theta$ (similarly $u$), where $w$ is the real gauge amplitude. With the coupling and generator normalization absorbed into a fixed $c_{YM}>0$, $T_{vv}=c_{YM}r^{-2}w_v^2$. For a regular ray, define $J_v=\int r\Omega^2\,dv>0$. Weighted Cauchy–Schwarz applied to $w_v/\sqrt{r\Omega^2}$ and $\sqrt{r\Omega^2}$ gives
$$I_v\ge 4\pi G c_{YM}\frac{(w(u_1,v_1)-w(u_1,v_0))^2}{J_v}.$$
The identical derivation holds along the other ray. If both displayed lower bounds strictly exceed the corresponding $A$, trapping follows. The bound is gauge-ansatz specific; the flux itself is gauge invariant. Equality requires $w_v$ proportional to $r\Omega^2$ along that ray. A closed amplitude excursion can have zero bound despite positive flux, so it is not necessary.

## Numbered hypotheses / proof targets

- [R3.H90](hypotheses/R3.H90.md)
- [R3.H101](hypotheses/R3.H101.md)
