---
title: "Quadratic likelihood mixtures and projected survival"
author: "Ilakkuvaselvi Manoharan (research owner); AI-assisted mathematical draft"
date: "31 December 2026 | RLB-01.R01 companion | v0.1"
---
# Abstract

A pairwise $L^2$ likelihood envelope is sufficient to transfer a variance bound through arbitrary latent-state survival selection. This companion proves the result for a shared output kernel, not for unrefreshed latent data.

# Assumptions and precise reduction

Let $k_z$ be positive densities on a common measure space, each of mass one, and $\int k_z^2/k_w\le M$ for every admissible pair. Let $\alpha,\gamma$ be arbitrary probability measures on that set, and let $f=\int k_z\,d\alpha$, $g=\int k_w\,d\gamma$. R01.H01 asserts $\int f^2/g\le M$. Pointwise convexity of $(a,b)\mapsto a^2/b$ and Tonelli prove
$$\int f^2/g\le\iint\int k_z^2/k_w\,d\alpha\,d\gamma\le M.$$

The pointwise two-term inequality follows by multiplying its perspective gap by $cd>0$, obtaining the exact square
$$t(1-t)(ad-bc)^2\ge0,$$
where $0\le t\le1$, $c,d>0$. The corresponding two real scalar declarations are in the integrated Lean source; kernel status requires the exact attached receipt.

# R01.H02: survival propensity

Fix a coarse fiber $G$ and event $S$ of positive probability $p$ determined before shared refresh $Y$. Choose $\alpha$ as the selected latent prior, $\gamma$ as reference prior. For $X'=F(Y)$ in this fiber, the likelihood derivative of the surviving observation law relative to the reference law is $q_{X'}/p$, with $q_{X'}=E[1_S\mid G,X']$. Under a measurable projection, the new derivative is a conditional expectation of the old derivative; Jensen gives
$$E[(q_{X'}-p)^2\mid G]/p^2\le M-1.$$
If reference admissible mass is at least $\eta$ and selected mass entirely admissible, replace $M$ by $M/\eta$ using density domination. No lower bound on $p$ is needed. The actual pre-update Wilson defect is not known to have this shared refresh representation.

# Limitations and next objective

Establish exact common-prefix Wilson kernel envelope and a shared observation channel that determines the desired anchor defect, including exceptional histories. No physical or continuum theorem is claimed.

# References

SPP-01, YangMillsResearch PR 154; neutral anchor PR 152. Standard Jensen, Tonelli and likelihood data processing. This companion belongs to one integrated RLB-01 batch, not a separate scholarly submission.
