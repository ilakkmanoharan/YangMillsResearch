# L5E.R1 — 1. Setup (E1)

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/03-neutral-sector/lemmas/L5E/packet/manuscript.md) (Git blob `610435a5405d7c26338fd36e0e96e0beb610f588`).

## Original mathematical argument (verbatim)

Let $K$ be the finite reversible neutral orbit kernel of $Q_b$, with stationary $\nu=\bar\pi$. Let $U=\bigsqcup_j S_j$ be a finite positive-mass partition. Define $m=E_\nu[f\mid S_j]$, $h=f-m$, and the form
$$D(f)=\tfrac12\sum_{x,y}\nu(x)K(x,y)|f(x)-f(y)|^2=D_{in}(f)+D_{out}(f),$$
where in/out denote within/across the partition. Both are seminorm squares. The restriction chains retain within-sector transitions and put the outgoing probability into holding; their stationary laws are $\nu(\cdot\mid S_j)$. The aggregate kernel has conductances summed over sectors and stationary sector masses. For complex $f$, use variance $E|f-Ef|^2$.

Assume three estimable constants: (i) each restriction Poincare gap $\alpha>0$ so $\|h\|^2\le D_{in}(f)/\alpha$; (ii) the aggregate gap $\gamma>0$ so $\operatorname{Var}(m)\le D_{out}(m)/\gamma$; (iii) relative boundary inequality $D_{out}(h)\le C D_{in}(f)$ for some $C\ge0$.

**Theorem E1 (scale-preserving neutral bound).**
$$B_0\ge [\alpha^{-1}+(1+C)\gamma^{-1}]^{-1}.$$
*Proof.* By variance orthogonality, $\operatorname{Var}(f)=\|h\|^2+\operatorname{Var}(m)$. On the weighted space of inter-sector edge differences, the triangle inequality gives $\sqrt{D_{out}(m)}\le\sqrt{D_{out}(f)}+\sqrt{C D_{in}(f)}$. Cauchy-Schwarz in two real coordinates bounds its square by $(1+C)(D_{out}(f)+D_{in}(f))$. Substitute the three hypotheses and the variance identity. This yields E1 without the product of two microscopic gaps. QED.

## Numbered hypotheses / proof targets

- [R1.H90](hypotheses/R1.H90.md)
- [R1.H101](hypotheses/R1.H101.md)
- [R1.H102](hypotheses/R1.H102.md)
