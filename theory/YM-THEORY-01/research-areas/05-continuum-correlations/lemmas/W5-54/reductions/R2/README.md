# W5-54.R2 — 3. R2: spectral weight criterion and compactness obstruction

**Scope:** Analytical obstruction / scope limitation.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/05-continuum-correlations/lemmas/W5-54/packet/manuscript.md) (Git blob `a7ba9ff9db991cead89037018f51b9b7b64ae3b8`).

## Original mathematical argument (verbatim)

Normalize the spectral measure $\mu_a$ of $F_a$ to a probability measure. For $La<1$, on $x\le La$, $g_n(\lambda)\ge(1-La)^{n-1}$. Thus if $\mu_a(x\le La)\ge\rho>0$, then
$$\|G_a\|^2/\|F_a\|^2\ge\rho(1-La)^{2(n-1)},$$
with a positive limiting lower bound $\rho e^{-2LT}$. Conversely on $x>La$, $g_n\le1/(nLa)\le1/(TL)$, so a norm ratio at least $\eta$ implies band mass at least $\eta-(TL)^{-2}$. Choose $L$ sufficiently large. This proves equivalence of persistent filtered norm ratio and low physical-energy band mass, up to constants.

Write $b=\lceil t/a\rceil$. A normalized connected correlation $c_a=\langle F_a,P_a^bF_a\rangle/\|F_a\|^2\ge q>0$ implies
$$\mu_a(x\le La)\ge q-e^{-Lt},$$
since $\lambda^b\le e^{-b x}\le e^{-Lt}$ outside the band. Conversely band mass $\rho$ gives $c_a\ge\rho(1-La)^b\to\rho e^{-Lt}$ as a lower limit. These are tests on the original observable, not a proof that it passes them.

If $\|F_a\|^2\le V$ and $\|G_a\|^2\ge v>0$, the energy bound yields $\langle G_a,(I-P_a)G_a\rangle\le (V/(Tv))a\|G_a\|^2$. Jensen on its spectral measure then gives positive fixed-time correlation in any compatible limit. In contrast, a Markov chain that independently resamples has $P_aF_a=0$, so $G_a=F_a/n$, and even variance-one bounded input loses its entire filtered norm. Nontrivial input spectral mass and uniform moments are unavoidable.

## Numbered hypotheses / proof targets

- [R2.H90](hypotheses/R2.H90.md)
- [R2.H1](hypotheses/R2.H1.md)
- [R2.H101](hypotheses/R2.H101.md)
- [R2.H102](hypotheses/R2.H102.md)
