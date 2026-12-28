# L5D3-W3.R3 — 4. Sharpened average-overlap criterion

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/02-charged-sector/lemmas/L5D3-W3/packet/manuscript.md) (Git blob `0da9f388545794c5b6f2063b9ab4c27aa1d2a67a`).

## Original mathematical argument (verbatim)

Write $p_z$ for the density of $Q^z$ relative to $\pi\otimes\pi$, $p=p_1$, and $\mu=\int\min_z p_z\,d(\pi\otimes\pi)$. Densities are strictly positive at finite cutoff. Set $L=\sum_{z\ne1}\log_+(p/p_z)$. Pointwise $\min_z p_z/p\ge e^{-L}$. Because $t\log(1/t)\le1/e$ on $0<t<1$, integrating the negative log-ratio part against $Q^z$ gives $\mathbb E_Q\log_+(p/p_z)\le D(Q\Vert Q^z)+1/e$. Jensen under probability $Q$ now yields
$$\boxed{\mu\ge \exp[-\sum_{z\ne1}D(Q\Vert Q^z)-(|Z|-1)/e].}$$
This improves W2's factor $1/2$ and doubled exponent. With its neutral Poincare constant $\delta>0$, W2 then gives charged coercivity at least $\mu\delta/(2\delta+2+\mu)$ simultaneously for nontrivial characters. Trivial center has no nontrivial character sectors. Uniform endpoint KL and uniform neutral coercivity are still hypotheses.

## Numbered hypotheses / proof targets

- [R3.H90](hypotheses/R3.H90.md)
