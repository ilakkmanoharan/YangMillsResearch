---
title: "Finite Wilson row bounds and coarse conditional likelihood budgets"
author: "Ilakkuvaselvi Manoharan — AI-assisted research"
---

## R2. Explicit finite Wilson bound

Use the definitions of the block-averaging companion. Let E be the number of spatial links in a slice, d_g the number affected by a twist, and beta the nonnegative Wilson coupling. Each normalized traced temporal plaquette is between minus one and one. Hence the Haar-integrated temporal factor obeys

$$e^{-\beta E}\leq A(x,y)\leq e^{\beta E}.$$

The conditional row density with respect to Haar spatial measure is proportional to A(x,y)w(y)h(y); its normalizing factor is the integral of that expression. Consequently for any two starts x,z the ratio of their row densities lies between exp(-4 beta E) and exp(4 beta E). Integrate the denominator row over the stationary law to obtain

$$\epsilon\leq k_1(x,y)\leq M,\quad \epsilon=e^{-4\beta E},\quad M=e^{4\beta E}.$$

The same bounds descend to the gauge quotient by integration. The raw cut is between exp(-2 beta d_g) and exp(2 beta d_g). Conditional averaging preserves these bounds for r_1, and its row mean is one. Therefore

$$u_{1,g}\leq B_g=e^{2\beta d_g}-1.$$

## H4. Reversible contraction after averaging

If beta E is zero the transition is stationary in one step and twist variances vanish. Otherwise write q=1-epsilon. With Pi the constant stationary transition, P=epsilon Pi+q S for a stationary reversible probability kernel S. Thus k_ell is at least 1-q^ell; on mean-zero L2(pi), the operator norm of P is at most q. By symmetry and twist commutation the row difference Delta_ell(x,y)=k_ell(x,R_g inverse y)-k_ell(x,y) is P^(ell-1) applied in the y-variable to Delta_1. It has zero integral. Its squared L2 norm is bounded by q^(2(ell-1)) times the initial squared norm, which is at most M U_1(x). Dividing by the lower bound on k_ell proves

$$u_{\ell,g}\leq\min\left(\frac{B_g}{\ell},\frac{M q^{2(\ell-1)}B_g}{1-q^\ell}\right).$$

The first branch is the single-cut average. Combine with disjoint blocks:

$$u_{b,g}\leq\min_{1\leq\ell\leq b}\frac{1}{\lfloor b/\ell\rfloor}\min\left(\frac{B_g}{\ell},\frac{M q^{2(\ell-1)}B_g}{1-q^\ell}\right).$$

This is a finite Wilson bound valid for any beta(a), E(a), d_g(a), b(a). It is not a useful general continuum-uniform running-coupling estimate: beta increases at weak bare coupling and E and d can grow on physical slices. A sufficient restricted regime is 2 beta(a) d_g(a) at most log b(a)+constant, or any regime in which the displayed minimum is uniformly bounded. Neither is established for actual four-dimensional physical separators. In particular the Doeblin minorization can deteriorate with the entire spatial volume. No asymptotic-freedom formula alone resolves this.

## H5. Exact coarse endpoint inverse-moment implication

Let G be the finite central twist group, m its order, Q_g,x the twisted b-step endpoint law given X0=x, and M_x their uniform mixture. The starting marginals coincide, so revealing X0 has likelihood one. Let L_g,x be dQ_g,x/dM_x for the final reveal Y. Convexity of the square of the mixture density relative to Q_g,x proves

$$E_{M_x}[L_{g,x}^{-1}]\leq 1+\frac{1}{m}\sum_{h\in G}u_{b,g^{-1}h}.$$

Indeed the left side is the integral of the squared mixture density relative to Q_g,x; its bound by the average squared densities equals one plus the average row chi-square divergences, transported by R_g. For 0<p<=1, concavity of t^p gives

$$\log E_{M_x}[L_{g,x}^{-p}]\leq p\log\left(1+\frac{1}{m}\sum_{h\in G}u_{b,g^{-1}h}\right).$$

This is an essential-supremum deterministic budget for the exact two-stage coarse endpoint filtration (first X0, then the full Y). It is stronger than an unconditional stationary moment for that filtration. It does not bound costs of a prescribed physically local refined history, nor moments p>1. A uniform version requires actual uniform row estimates and control of the group average.

## H6. Abstract obstruction to uniformity

Take a reversible two-state chain with uniform stationary law, swap twist, and flip probability a squared, for 0<a<1/sqrt(2). Its nontrivial eigenvalue is rho=1-2a squared. Direct calculation gives

$$u_{b}=v_b=4\rho^{2b}/(1-\rho^{2b}).$$

For a=1/n and b=n, Bernoulli's inequality gives 1-rho^(2n) at most 4/n, and hence u_b at least n-4 for n>=5. This exact synthetic family violates continuum-uniform endpoint variance despite satisfying strict positivity, reversibility and central commutation. It is not a counterexample for Wilson gauge theory. It shows that additional genuine physical input, not just the abstract finite transfer structure, is necessary.

## Scope

Finite analytic bound and coarse conditional reduction only. The original raw variance target, running-coupling uniformity, actual common-history W6-D1 and continuum mass gap remain open. Scalar Lean candidates are unexecuted.
