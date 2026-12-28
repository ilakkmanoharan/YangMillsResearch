# YM-54-W2.R3 — 4. Persistence of connected correlation

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/05-continuum-correlations/lemmas/YM-54-W2/packet/manuscript.md) (Git blob `3704d1a774f243cc88b6337b0e38752c942e3051`).

## Original mathematical argument (verbatim)

Suppose real smeared variables $(X_a,Y_a)$ at separated physical tests converge jointly in distribution and $\sup_a\mathbb E(|X_a|^{2+\eta}+|Y_a|^{2+\eta})<\infty$ for some $\eta>0$. Hölder gives uniform $(1+\eta/2)$ moment of $X_aY_a$. Products and each variable are uniformly integrable. Bounded continuous truncation, weak convergence, and removal of truncations show convergence of $\mathbb E X_a$, $\mathbb E Y_a$, and $\mathbb E X_aY_a$ to the corresponding limit moments (limit integrability follows by bounded truncation as well). A uniform positive lower bound on connected covariance then passes to the limit. For complex tests use real/imaginary parts. This is a finite-test criterion, not joint compactness of all fields.

Counterexample: $Z_n=\sqrt n$ or $-\sqrt n$ each with probability $1/(2n)$, zero otherwise. Mean zero and variance one, $Z_n\Rightarrow0$, yet $\mathbb E|Z_n|^{2+\eta}=n^{\eta/2}$. Identical copies have covariance one at every cutoff and zero in the limit. Uniform second moments alone do not suffice.

## Numbered hypotheses / proof targets

- [R3.H90](hypotheses/R3.H90.md)
- [R3.H101](hypotheses/R3.H101.md)
- [R3.H102](hypotheses/R3.H102.md)
