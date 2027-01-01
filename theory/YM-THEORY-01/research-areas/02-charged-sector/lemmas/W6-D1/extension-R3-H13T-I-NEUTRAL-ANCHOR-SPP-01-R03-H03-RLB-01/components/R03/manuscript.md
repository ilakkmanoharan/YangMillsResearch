---
title: "Sequential refresh budget and the frozen-defect obstruction"
author: "Ilakkuvaselvi Manoharan (research owner); AI-assisted mathematical draft"
date: "31 December 2026 | RLB-01.R03 companion | v0.1"
---
# Abstract

We combine common-prefix local likelihood bounds and identify the missing physical step: the true anchor defect is frozen under updating the central link, so a link-output likelihood estimate alone is insufficient.

# R03.H01: sequential quadratic likelihood

Given two admissible histories with conditional densities $f_j(y_j\mid y_{<j})$, $g_j(y_j\mid y_{<j})$ on common prefix supports, assume $\int f_j^2/g_j\le M_j$ for every prefix (and all required history pairs). The joint path densities are the products of their conditional densities. Integrate their quadratic ratio backwards, using the last bound before continuing. This gives
$$\int (\prod_j f_j)^2/(\prod_j g_j)\le\prod_j M_j.$$
Combined with the R01 arbitrary-mixture bridge and data processing, a finite or bounded log-budget refresh controls the projected survival propensity without a lower bound on survival probability. Uniformity does not follow from a fixed per-step constant when the number of refreshes diverges.

# R03.H02: frozen-defect and opposed-field obstructions

Take latent rare event $A$ of mass $p$, select $S=A$, and let $X=1_A$. Refresh an output independently of the latent state so all conditional output likelihood ratios equal one. Yet the law of $X$ under survival is a point mass at 1, and its quadratic likelihood ratio to the reference law equals $1/p$. This gives $\chi^2=p^{-1}-1$. The original neutral-anchor defect uses staples and an anchor that exclude the central link; a central-link update does not change those data. Thus equality of refreshed central-link kernels cannot itself bound the actual frozen statistic.

The opposed-field example in companion R02 additionally shows why unrestricted likelihood estimates are false in the local Wilson law; it does not show that the actual survival law concentrates on those fields.

# R03.H03: OPEN original physical target

Construct a survival-adapted refresh of the staple/anchor data and a common gauge-compatible frame, prove semantic equality/control of the original defect from its observation, and bound its pairwise quadratic likelihood budget or a justified exceptional-history alternative. Only then can the relative projected propensity bound be promoted for that exact Wilson statistic. No Lean theorem of the full measure-theoretic result is asserted; the integrated packet contains independently scoped real scalar proofs.

# References

YangMillsResearch PRs 154 (SPP-01), 152 (neutral anchor), 149 (neutral cap), 146 (local occupation). This companion and its stacked review are part of the same RLB-01 parent batch and not separate independent publication.
