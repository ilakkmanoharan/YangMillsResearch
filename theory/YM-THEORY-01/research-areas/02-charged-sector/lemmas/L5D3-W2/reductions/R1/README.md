# L5D3-W2.R1 — 2. Average-overlap theorem

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/02-charged-sector/lemmas/L5D3-W2/packet/manuscript.md) (Git blob `2d40f90830245fea17ebf19dee2197cda23a5f4b`).

## Original mathematical argument (verbatim)

Let $j(x,y)=\min_{z\in Z}p(x,R_z y)$, $c(x)=\int j(x,y)d\pi(y)$ and $\mu=\int c\,d\pi$. Equivariance, symmetry, and closure under inverse give $j(x,y)=j(y,x)$ and independent center invariance in either variable. Thus $Jf=0$ for every nontrivial character by group averaging and $0\le c\le1$. For normalized charged $f$, the residual nonnegative symmetric kernel gives
$$\mathcal E(f)=\int c|f|^2d\pi+\tfrac12\iint(p-j)|f(x)-f(y)|^2d\pi(x)d\pi(y).$$
Consequently $\mathcal E(f)\ge\int c|f|^2$. Let $u=|f|$, $m=\int u$, $v=\operatorname{Var}(u)=1-m^2$. The modulus is neutral and gauge-invariant and $\mathcal E(u)\le\mathcal E(f)$ by the reverse triangle inequality. Suppose the neutral variance inequality $\mathcal E(g)\ge\delta\operatorname{Var}(g)$ holds with $\delta>0$. Then $v\le\mathcal E(f)/\delta$. Since $m^2\le2u^2+2(u-m)^2$ pointwise,
$$\mu(1-v)\le2\mathcal E(f)+2v,\qquad
\boxed{\mathcal E(f)\ge\frac{\mu\delta}{2\delta+2+\mu}.}$$
This bound holds simultaneously for all nontrivial characters without requiring $\inf_x c(x)>0$. Uniform positive $\mu,\delta$ at fixed physical time would imply charged coercivity; neither uniform input is proved here.

## Numbered hypotheses / proof targets

- [R1.H90](hypotheses/R1.H90.md)
- [R1.H101](hypotheses/R1.H101.md)
- [R1.H102](hypotheses/R1.H102.md)
