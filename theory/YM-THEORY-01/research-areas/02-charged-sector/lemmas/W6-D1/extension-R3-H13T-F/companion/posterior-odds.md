# H13T-F.R2: Conditional binary likelihood budgets and a rare-fiber obstruction

Ilakkuvaselvi Manoharan | Independent Researcher, Naperville, Illinois, USA | ORCID 0009-0008-8073-5416

AI-assisted derivation and exposition; research candidate, not peer reviewed. 30 December 2026 UTC.

## Abstract

On the exact neutral fiber of R1, we derive the conditional odds criterion for the remaining winding bits. An orbit likelihood ratio bounds the sum of squared log widths by rank times its squared logarithm, independent of the number of localized reveals. A rare-fiber construction shows why global inverse moment control alone cannot give the required uniform conditional widths.

## Reduction R2, hypothesis H2 (finite analytic)

Depend on R1 and its chosen order. Write pi_g(b,t) for the positive conditional sector probabilities under Q_g. The common B marginal and twist equivariance give pi_g(b,t)=pi_0(b,t+g), with T|B uniform under M. Coordinate labels are chosen using the character basis. For a prior winding prefix w and next bit, define a as the sum of pi_g(b,w0s) over suffixes s, and b' as the analogous mass for w1s. Both are positive almost everywhere. The two likelihood increments relative to the mixture are 2a/(a+b') and 2b'/(a+b'), and the conditional log width is |log(a/b')|. Conditional on B and the prefix under M the next bit is fair. Its negative p moment is (1/2)*[(2a/(a+b'))^(-p)+(2b'/(a+b'))^(-p)]. At p=1 this is exactly 1+(a-b')^2/(4ab').

If all sector weight ratios at a given B are between 1/K and K, K>=1, pair identical suffixes and sum: a<=Kb' and b'<=Ka. Thus both increments lie in [2/(1+K),2K/(1+K)], and log width is at most log K. A deterministic essential uniform bound K gives the total squared widths at most r(log K)^2 (all earlier neutral widths are zero). With mean-one likelihood increments, conditional Hoeffding applied to log likelihood gives the usual upper bound p(p+1)d_j^2/8 on the log inverse moment, where d_j is its width: log E exp(Z)=0 implies E Z>=-d_j^2/8, and log E exp(-pZ)<=-p E Z+p^2 d_j^2/8. Iteration gives total log inverse moment at most r*p*(p+1)*(log K)^2/8. For the chosen order this width criterion amounts precisely to bounded conditional prefix odds, which is weaker than a uniform all-sector comparison.

## Rare-fiber counterexample (H3, abstract probability)

Take r=1, a neutral base B with rare probability w=1/n^2 for n>=2, common sector probabilities (1/2,1/2), and rare probabilities (1/n,1-1/n). Twist swaps the sectors. Under M the conditional inverse first moment equals 1 on the common base and n/4+n/[4(n-1)] on the rare base. The global inverse moment is 1+w*(conditional rare moment-1), tending to 1. Yet the conditional inverse moment grows without bound and the conditional width log(n-1) diverges. These are strictly positive finite probability distributions, not an assertion that they occur in the physical Wilson model. They disprove the implication from an unconditional inverse bound alone to deterministic uniform conditional odds.

## Reproduction and verification

Run python3 experiments/check.py at packet root. Its rational probability tests check every matching suffix and telescope likelihood products; the illustrative center-valued lattice tests check R1. The exact scoped Lean declarations in formal/FiberBudget.lean prove a finite-sum comparison, bounds on one binary likelihood, and the inverse excess identity. They are not a machine proof of the measurable R1 result, the full moment iteration, or physical uniformity. See evidence/KERNEL_RECEIPT.json for actual verification scope.

## References and dependency

Wilson 1974, Phys. Rev. D 10, 2445, DOI 10.1103/PhysRevD.10.2445. Hoeffding, W. (1963), Probability inequalities for sums of bounded random variables, JASA 58, 13-30, DOI 10.1080/01621459.1963.10500830. The standard moment inequality is used, not claimed as new.

R1 is companion/neutral-fiber.md in the same packet. H13T-A coarse endpoint analysis: https://github.com/ilakkmanoharan/YangMillsResearch/pull/95 . W6-D1 original hypothesis: https://github.com/ilakkmanoharan/YangMillsResearch/pull/11 .
