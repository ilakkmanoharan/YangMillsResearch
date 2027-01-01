---
title: "Exact ground-state Wilson bridge disintegration and interior refresh"
author: "Ilakkuvaselvi Manoharan; AI-assisted research"
date: "31 December 2026 | WSB-01.R01 | v0.1"
---
# Abstract
We identify a conditional block refresh inside a specified actual finite Wilson transfer coupling. This does not require identifying a local Gibbs scan with an arbitrary row transition.
# Ground transform and exact bridge
Let T>0 be the finite transfer density and h>0, λ>0 its ground state/eigenvalue. The Markov density is T(x,y)h(y)/(λh(x)). On a path x_0,…,x_n, the product equals ΠT times h(x_n)/(λ^n h(x_0)) by telescoping. Integrating over interior gives the normalized endpoint law; conditional on both endpoints, the bridge has density ΠT/T^n(x_0,x_n). If temporal gauge links were integrated out, restore them via their actual conditional law in the Wilson slab integral. Interior block conditionals are precisely the product-Haar Gibbs densities with the local Wilson exponent; ground-state factors are fixed by endpoints.
# Exact selected-law refresh
Couple actual P^n endpoints, e.g. choose the thinned common-mass construction on the actual positive endpoint densities, not on an artificial sweep. Given endpoint pairs and coupling marks, draw independent exact interior bridges. This gives each actual P path marginal by disintegration. If using a lumpable neutral quotient, couple quotient endpoints and sample actual full endpoint lifts, then bridges. Let S be measurable in endpoint/mark history, and condition also on all links exterior to the strictly interior block B in both bridges. Choose B to include the entire staple and anchor support, so the original X=F(U_B) is a common gauge-invariant map. The conditional product kernel K_z is the same before and after endpoint-history selection. Reference and surviving X laws mix K_z against γ and γ conditioned on S. An independent-block scan beginning from the product conditional law also preserves it; a correlated local scan need not. No step asserts an arbitrary original transfer coupling or an interior-dependent survival mark has this property.
# Verification and scope
The two-step ground-transform cancellation has a scalar Lean candidate in the integrated source; analytic n-step conditional density proof and exact rational chain tests are not a measure-theoretic Lean formalization. Physical uniformity, actual original observation-time equivalence and continuum mass gap remain open.
# References
Wilson, Phys. Rev. D 10 (1974) 2445-2459; YangMillsResearch #129, #152, #154, #159, #163; WSB-01 parent.
