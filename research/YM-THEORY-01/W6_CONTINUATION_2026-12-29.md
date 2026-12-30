# W6 next-stage worklist — 2026-12-29

**Priority:** P0. Actual physical estimates and continuum construction remain OPEN. Eight exact supporting Lean declarations passed in [the scoped audit](https://github.com/ilakkmanoharan/YangMillsResearch/actions/runs/52649756920); source and scope are in the verification-receipts register. The following analytic reductions are work directions, not independently novel results, new completed physical theorems, or claims of formal verification.

## 1. W6-D1 — account for endpoint-vs-bridge information exactly

Let a finite positive reference path law \(\nu_0\) and a finite real path tilt \(H\) induce \(\nu_s=e^{sH}\nu_0/Z_s\), \(0\le s\le1\). Let \(E\) be the physical endpoint map and \(Q_s=E_*\nu_s\). Set \(f(s)=\log Z_s\), \(f_x(s)=\log \mathbb E_{\nu_0}(e^{sH}\mid E=x)\) on the support of \(Q_0\). Pointwise
\[
Q_1(x)/Q_0(x)=\exp(f_x(1)-f(1)).
\]
It follows that
\[
D(Q_0\Vert Q_1)=f(1)-\mathbb E_{Q_0}f_x(1)
=\int_0^1(1-s)\left[\operatorname{Var}_{\nu_s}(H)-\mathbb E_{Q_0}\operatorname{Var}_{\nu_s}(H\mid E)\right]\,ds.
\]
The second equality is finite differentiation: both functions are zero at zero and their first derivatives cancel after the \(Q_0\) average. Their second derivatives are the indicated variances because the tilted conditional law is exactly \(\nu_s(\cdot\mid E=x)\). The integrand need not be pointwise nonnegative, since its conditional expectation is weighted by \(Q_0\), not \(Q_s\).

**Open target:** construct compatible actual finite Wilson path lifts and endpoint map, including the residual gauge variables, and bound the positive part of the variance difference uniformly in cutoff or use another rigorously equivalent endpoint control. Do not identify global path variance with endpoint cost or assume the bridge correction vanishes. Check whether this exact decomposition is already in the historical archive before registering a new lemma. Then formalize finite log-normalizer differentiation, conditional endpoint identity and integrated Taylor remainder separately. Only register a new paper for a substantive, nonduplicate result. The current D1 direction/radius support batch is [#59](https://github.com/ilakkmanoharan/YangMillsResearch/pull/59).

## 2. W6-E1 — two-sector contraction budget

For a self-adjoint positive block Gram operator \(G\) on orthogonal innovation sectors \(A,B\), suppose
\(\|G_{AA}\|\le d_A\), \(\|G_{BB}\|\le d_B\), \(\|G_{AB}\|\le c\).
For \(x=(u,v)\), its quadratic form is bounded by
\[
\langle x,Gx\rangle\le d_A\|u\|^2+2c\|u\|\|v\|+d_B\|v\|^2.
\]
The largest eigenvalue of the real symmetric \(2\times2\) comparison matrix is
\[
\lambda_+=\frac{d_A+d_B+\sqrt{(d_A-d_B)^2+4c^2}}2.
\]
If \(0\le d_A,d_B<1\) and \(c^2<(1-d_A)(1-d_B)\), then \(I-\begin{pmatrix}d_A&c\\c&d_B\end{pmatrix}\) is positive definite (positive first principal minor and determinant), so \(\lambda_+<1\). This is a standard conditional block estimate, not a Wilson influence theorem.

**Open target:** construct the actual physical innovation spaces and a meaningful partition; establish cutoff/volume-uniform bounds on the two internal block norms and the off-block coupling with a uniform strict determinant margin. Determine whether center-twist/neutral sector splitting provides an actual improvement over previously proved weighted row-sum conditions. Check existing reductions before adding a new ID. Current sharper charged-sector conditional batch [#52](https://github.com/ilakkmanoharan/YangMillsResearch/pull/52).

## 3. W6-54 — an explicit energy-regularized probe and its independent obstruction

For a positive self-adjoint contraction \(P_a\) and unit local vector \(F_a\), choose \(n_a=\lceil t/a\rceil\), \(G_a=P_a^{n_a}F_a\). Then \(\|G_a\|\le1\) and by the spectral theorem
\[
\langle G_a,(I-P_a)G_a\rangle
=\int_{0}^{1}(1-\lambda)\lambda^{2n_a}\,d\mu_{F_a}(\lambda)
\le \frac1{2n_a+1}\le\frac{a}{2t}.
\]
The scalar bound follows by multiplying \((2n+1)\lambda^{2n}\le\sum_{j=0}^{2n}\lambda^j\) by \(1-\lambda\), yielding a right side \(1-\lambda^{2n+1}\le1\). The probe overlap is the actual finite-physical-time correlation \(\langle F_a,P_a^{n_a}F_a\rangle\). Uniform nonzero overlap is NOT implied: for instance a unit vector supported at \(\lambda=0\) has zero overlap for positive \(n_a\). Applying the existing sharp probe bound is therefore useful only after independent physical overlap control, not a proof by circular smoothing.

**Open target:** find an actual renormalized local smeared Wilson observable with uniformly nonzero physical-time correlation (or a separately constructed physical slice probe with nonzero overlap). Establish controlled norms/energy including centering and gauge invariance; do not infer this from a lower spectral gap alone. Formalize the scalar telescoping bound only after checking for duplicates; then use spectral calculus at the compatible pin. Current sharp spectral-window batch [#54](https://github.com/ilakkmanoharan/YangMillsResearch/pull/54).

## 4. W6-55 — formalize the actual analytic uniqueness route, not just the rectangle bookkeeping

The current [#56](https://github.com/ilakkmanoharan/YangMillsResearch/pull/56) proof assumes a positive-energy Wightman representation and covariance; the checked declarations handle only time-direction selection and a conditional two-line propagation. Preserve this exact gap.
- Formalize diagonal spectral polarization and finite complex-measure pushforward under a future timelike direction.
- Establish the Fourier-Laplace transform is continuous on the closed upper half-plane and holomorphic inside using bounded dominated derivatives away from the boundary.
- Formalize local Schwarz reflection across a real interval of zero boundary values, then identity theorem.
- Use the previously verified two-direction decomposition and zero rectangle propagation, compact test localization, translation covariance, partition of unity and Schwartz approximation.
- Separately establish actual uniform Wilson rotation matching, reflection positivity and the continuum reconstruction assumptions; the analytic implication does not imply their existence.

The proposed external H2 reduction [#402841](https://github.com/lefttosolve2/open-math-agents/pull/402841) was observed open and unmerged. Do not claim an official registered target or duplicate an external proof. Recheck exact registration and attribution before submission.

## Mandatory execution gates

Start with exact current heads and applicable AGENTS/workflow rulebooks. Substantive new result: individually numbered reduction, hypothesis, actual matching Lean theorem, source/paper, independent checker/axiom evidence, non-draft stacked component PRs and single atomic batch integration PR. A scalar or abstract implication remains conditional unless full statement and dependency match. Preserve existing publications and append evidence/version updates without duplicate DOI, external submission or unsupported attestation. Public standard runner only where allowed; no paid/private dispatch or budget changes. Use the hourly authorized worker and daily 9 AM Central everyday-tasks scheduler; no duplicate writers. 
