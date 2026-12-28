# YM-MIDPOINT-OBSTRUCTION.R1 — 2. A nonzero winding correlation for the interacting ground transfer at every fixed beta>0

**Scope:** Analytical statement or conditional implication; not newly kernel-verified.

Original source: [manuscript.md](https://github.com/ilakkmanoharan/YangMillsResearch/blob/64ebfdae786d222891bf1a0c7b9e0f9fafce76c2/theory/YM-THEORY-01/research-areas/01-labels-and-affinity/lemmas/YM-MIDPOINT-OBSTRUCTION/packet/manuscript.md) (Git blob `3abf88dbf911dd5a764b0bb56fe274c2b81bba61`).

## Original mathematical argument (verbatim)

Let S consist of the L links along a chosen winding line. Let f(x)=chi(product_{i in S} x_i), a real gauge-invariant character. The center twist changes f to -f, |f|<=2, and integral_S f^2 dHaar=1 by the Haar product law and character orthogonality. It is centered under pi by symmetry. Define c_b=<f,P^b f>_pi. We show

    c_1 >= exp(-20 beta L) kappa(beta)^L,
    c_b >= c_1^b / 4^(b-1) >= c_* > 0,                             (2)
    kappa(beta) = (1/2) integral k(g) chi(g) dg >= beta exp(-beta)/4.

All constants in (2) are independent of the transverse periods. The estimate is crude but strictly positive at fixed beta,L,b.

Proof. Write x=(s,e), where e denotes all remaining spatial links; set u(s,e)=D(s,e)h(s,e). When s alone changes, the temporal deficit changes by at most 2L and the half spatial deficit by at most 4L (at most 4L incident plaquettes, each in [0,2]). Thus fixed-y transfer ratios are bounded between exp(-6 beta L) and exp(6 beta L). The positive eigenfunction equation implies the same ratio for h(s,e)/h(s',e). D ratios are bounded by exp(4 beta L); hence
    min_s u(s,e) >= exp(-10 beta L) max_s u(s,e).

Define w(e)=integral_S u(s,e) ds and v(e)=integral_S f(s)^2 u(s,e) ds. The last inequality and unit Haar-square norm give v>=exp(-10 beta L)w pointwise.

The restricted convolution K_S has f as an eigenfunction of eigenvalue kappa^L: convolution by the central SU(2) kernel acts by scalar kappa on each fundamental matrix coefficient. Tensoring across L links gives the same scalar on the character of their product. The coefficient kappa>0 follows by the character expansion: integral chi^2=1, and integral chi^{n+1} is the nonnegative dimension of the invariant subspace of the (n+1)-fold tensor power. Retaining the n=1 term yields the last bound in (2). By positivity of K_S and K_E, K_S tensor K_E dominates kappa^L P_f tensor K_E, where P_f is the orthogonal rank-one projection onto f (unit Haar norm). Therefore
    Lambda c_1 = <uf,K uf> >= kappa^L <v,K_E v>
                 >= kappa^L exp(-20 beta L) <w,K_E w>.
The last step uses the pointwise positive kernel of K_E. On the other hand, since the kernel K_S<=1 pointwise,
    Lambda=<u,K u> <= <w,K_E w>.
Divide by Lambda>0 to obtain the first inequality in (2). If the spectral measure of P at f has mass q=||f||_pi^2<=4, its first moment is c_1>0. The spectrum lies in [0,1]; Jensen for t^b gives c_b>=q(c_1/q)^b>=c_1^b/4^(b-1). This completes the proof. In particular, using only entrywise positivity of T instead of operator positivity in this argument would not suffice.

## Numbered hypotheses / proof targets

- [R1.H90](hypotheses/R1.H90.md)
