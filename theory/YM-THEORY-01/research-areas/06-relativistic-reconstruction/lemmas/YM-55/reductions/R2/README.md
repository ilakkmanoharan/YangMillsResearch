# YM-55.R2 — 2. Dense-core spectral transfer (55-T)

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/06-relativistic-reconstruction/lemmas/YM-55/packet/manuscript.md) (Git blob `a0a9f1a5e78fcc724239b1f544e99a72881dccf1`).

## Original mathematical argument (verbatim)

Let $H_n\ge0$ and normalized vacua $\Omega_n$ be finite-cutoff physical Hamiltonians and let $t_n\to\tau>0$. Suppose for all centered $v_n$,
$$\langle v_n,e^{-t_nH_n}v_n\rangle\le q\|v_n\|^2,\quad 0<q<1.$$
Assume a dense centered test core $\mathcal C\subset\Omega^\perp$ has approximate vectors $v_n$ whose norm, vacuum components and time-$t_n$ quadratic forms converge consistently. Center using the finite vacua (the convergent vacuum inner products ensure the norm and form limits). For every $v\in\mathcal C$ take the limit and obtain
$$\langle v,e^{-\tau H}v\rangle\le q\|v\|^2.$$
The semigroup is bounded, so density extends the inequality to the full orthogonal complement. By the spectral theorem, for any $0<\epsilon<-\tau^{-1}\log q$, the spectral projection onto energies below $-\tau^{-1}\log q-\epsilon$ on the centered space must vanish: a nonzero vector there would have form at least $q e^{\tau\epsilon}\|v\|^2$, contradiction. Therefore
$$\operatorname{spec}(H|_{\Omega^\perp})\subset[-\tau^{-1}\log q,\infty).$$
With the positive nontriviality witness from 54-N, the centered spectrum is not empty and contains finite-energy spectral mass. In fact, if normalized positive-time autocorrelation is $\ge r>0$, then there must be spectral mass below any $R>-t^{-1}\log r$; this shows the physical mass is finite as well as bounded below when all hypotheses hold.

## Numbered hypotheses / proof targets

- [R2.H90](hypotheses/R2.H90.md)
- [R2.H101](hypotheses/R2.H101.md)
- [R2.H102](hypotheses/R2.H102.md)
- [R2.H103](hypotheses/R2.H103.md)
- [R2.H104](hypotheses/R2.H104.md)
