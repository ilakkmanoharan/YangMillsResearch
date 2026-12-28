# ym-gr-05.R2 — 3. Theorem B: zero lower spectral bound in a massive free-field horizon model

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/EYM-THEORY-01/research-areas/02-feedback-and-gap/lemmas/ym-gr-05/packet/manuscript.md) (Git blob `c785e8878102821ce9cc93524b105dfbc2ac515d`).

## Original mathematical argument (verbatim)

Consider the Schwarzschild exterior $r>2M$, $M>0$, $f(r)=1-2M/r$, and tortoise coordinate $x=r+2M\log(r/(2M)-1)\in\mathbb R$. Then $dr/dx=f(r)$. For a Klein–Gordon scalar of mass $\mu>0$, separation into spherical harmonics and radial function $u/r$ yields the energy-squared operator

$$A_\ell=-d^2/dx^2+V_\ell(x),\qquad V_\ell=f(r(x))[\mu^2+\ell(\ell+1)/r(x)^2+2M/r(x)^3].$$

Here $\ell\ge0$ is an integer. This is a nonnegative bounded smooth potential, with $V_\ell(x)\to0$ as $x\to-\infty$ and $V_\ell(x)\to\mu^2$ as $x\to\infty$. Use the nonnegative closed form on $H^1(\mathbb R)$ given by $q[u]=\int(|u'|^2+V_\ell|u|^2)dx$.

Choose $\phi\in C_c^\infty(0,1)$ normalized in $L^2$, and choose $R_L$ so that $0\le V_\ell(x)\le L^{-2}$ for all $x\le-R_L$. Let

$$u_L(x)=L^{-1/2}\phi((x+R_L+L)/L),\quad L\ge1.$$

Its support lies in $(-R_L-L,-R_L)$, and change of variables gives $\|u_L\|_2=1$, $\|u_L'\|_2^2=L^{-2}\|\phi'\|_2^2$. Therefore

$$0\le q[u_L]\le(\|\phi'\|_2^2+1)L^{-2}\to0.$$

By the Rayleigh variational principle nonnegativity and these trial states prove $\inf\sigma(A_\ell)=0$. There is no strictly positive global lower spectral bound for $\sqrt{A_\ell}$. The kernel is trivial: a zero form forces $u'=0$ almost everywhere, and an $L^2(\mathbb R)$ constant is zero, so there is no isolated zero eigenvector whose removal could restore a positive gap. Trial states can be placed on disjoint intervals by choosing $R_L$ successively larger; thus the obstruction is not a single mode. This is an exact free scalar result, not a result for interacting Yang–Mills or an assertion that local rest mass vanishes. Redshift has changed the global asymptotic-time spectral observable.

## Numbered hypotheses / proof targets

- [R2.H90](hypotheses/R2.H90.md)
