# L5E3-W3.R3 — 4. Physical-time energy comparison

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/03-neutral-sector/lemmas/L5E3-W3/packet/manuscript.md) (Git blob `fe92050717e74a568f7337c6a7506e5dada06e0f`).

## Original mathematical argument (verbatim)

Use the positive self-adjoint stationary Wilson ground transfer $P$ on gauge-invariant functions and $\pi=h^2dU$ as in L5D3-W3. The stationary time chain factors using $T$ and endpoint $h$ factors, not an arbitrary spatial conditional marginal. On a compatible center-invariant mean-zero space suppose time separators have conditional-expectation norms at most $1-\eta_{a,j}$, $0\le\eta_{a,j}\le1$. By Theorem 1,
$$\langle f,P^bf\rangle\le e^{-\sum_j\eta_{a,j}}\|f\|^2.$$
A uniform cumulative lower bound $\sum_j\eta_{a,j}\ge\kappa>0$ for $b=\lceil\tau/a\rceil$ supplies a scale-independent neutral gap $1-e^{-\kappa}$. This is a sufficient condition on the actual time law. Spatial conditional influence under fixed exterior cannot simply be substituted without the unconditional comparison and control of boundary and ground-state effects.

**Theorem 3 (endpoint-block energy).** For stationary $X\sim\pi,Y\sim P^b(X,\cdot)$, conditional variance and reversibility give
$$\begin{split}
\mathbb E\operatorname{Var}(f(Y)|X)&=\|f\|^2-\|P^bf\|^2\\
&=\langle f,(I-P^{2b})f\rangle\le2\mathcal E_b(f),
\end{split}$$
where $\mathcal E_b(f)=\langle f,(I-P^b)f\rangle$; the final inequality is $1-\lambda^{2b}\le2(1-\lambda^b)$ on the transfer spectrum $[0,1]$. For any endpoint block $A$, conditioning on $X,Y_{A^c}$ and using total variance gives
$$D_A(f)=\mathbb E\operatorname{Var}(f(Y)|X,Y_{A^c})
\le\mathbb E\operatorname{Var}(f(Y)|X).$$
Consequently for nonnegative block-selection weights summing to one, $\sum_A w_A D_A(f)\le2\mathcal E_b(f)$, allowing overlap and any physical partition. Unweighted sums may have a number-of-blocks factor. If one proves the missing lower comparison $\operatorname{Var}_\pi(f)\le C\sum_A w_A D_A(f)$ with $C$ uniform on the neutral subspace, then $\mathcal E_b(f)\ge(2C)^{-1}\operatorname{Var}_\pi(f)$. This is not automatic from a local heat-bath gap.

## Numbered hypotheses / proof targets

- [R3.H90](hypotheses/R3.H90.md)
