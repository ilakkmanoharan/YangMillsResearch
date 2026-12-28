# CCGV-11B.R2 — 3. Theorem: two-flux sufficient trapping criterion

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/EYM-THEORY-01/research-areas/03-null-focusing/lemmas/CCGV-11B/packet/manuscript.md) (Git blob `5ea1120411cc48cbdbcb82fe39b24794b2240f3d`).

## Original mathematical argument (verbatim)

Take one common corner $p=(u_1,v_1)$ of a regular rectangle. Define $A_v=(\Omega^{-2}r_v)(u_1,v_0)$ and $A_u=(\Omega^{-2}r_u)(u_0,v_1)$. Put
$$I_v=4\pi G\int_{v_0}^{v_1}r\Omega^{-2}T_{vv}(u_1,v)\,dv,$$
$$I_u=4\pi G\int_{u_0}^{u_1}r\Omega^{-2}T_{uu}(u,v_1)\,du.$$
The constraint and the fundamental theorem of calculus give $(\Omega^{-2}r_v)(p)=A_v-I_v$ and analogously for $u$. If $I_v>A_v$ and $I_u>A_u$, both derivatives are negative, hence both future expansions $2r_v/r$ and $2r_u/r$ are negative. $p$'s symmetry sphere is future trapped; signs are invariant under positive null rescalings. Strict inequalities are needed for strictly trapped rather than marginal surfaces. This is a sufficient conditional criterion, not a theorem that arbitrary Yang–Mills initial data produce trapping.

## Numbered hypotheses / proof targets

- [R2.H90](hypotheses/R2.H90.md)
- [R2.H101](hypotheses/R2.H101.md)
