---
title: "Sharp Wilson block likelihood envelopes and weighted exceptions"
author: "Ilakkuvaselvi Manoharan; AI-assisted research"
date: "31 December 2026 | WSB-01.R02 | v0.1"
---
# Setup
For an interior block B with fixed exterior z, let p_z=e^{A_z}/Z_z be the actual Wilson conditional density, Haar reference, with A_z the β-scaled sum over plaquettes touching B. Write Δ=A_z−A_w, Ω=osc Δ. Under p_w set W=e^Δ∈[l,u], m=E W, s=E W². The likelihood equals W/m.
# Sharp estimate and fluctuation identity
From (W−l)(u−W)≥0, integrate W²≤(l+u)W−lu. The nonnegative square [(l+u)m−2lu]² yields s/m²≤(l+u)²/(4lu), hence
$$M(z,w)=∫p_z²/p_w ≤ cosh²(Ω/2).$$
Equality in the interval bound is attained by masses u/(l+u),l/(l+u) at l,u. With φ(t)=log ∫exp(A_w+tΔ), φ′′=Var_t(Δ); log M=φ(2)+φ(0)−2φ(1). Twice integrating gives the triangular weighted variance integral: ∫_0^1 tVar_t dt + ∫_1^2 (2−t)Var_t dt. Its weights total one. Bound this variance integral to control likelihood without a pointwise small-action hypothesis; t>1 must also be checked.
# Weighted exceptional histories
N plaquettes touching B give Ω≤4βN and M≤cosh²(2βN), not cutoff uniform. In a common chart, |Δ|≤β times the sum of exterior link chords over those plaquettes. O(1/β) total boundary mismatch gives uniformity deterministically, not O(1/√β). For two copies the product cost B(z,w)=M_1M_2 bounds the conditional pair likelihood. The mixture integral over α⊗γ bounds the selected defect's 1+χ², where α is the selected boundary law and γ the reference. With B≤M_good on G and ∫_{G^c}B d(α⊗γ)≤J, the bound is M_good+J. The all-field pair fallback cosh⁴(2βN) gives a sufficient exception mass threshold J/cosh⁴(2βN); the actual threshold is not proved. This is a weighted condition on the real selected law, not unconditional concentration.
# Verification
Scalar interval and sharp second moment, and finite weighted exception sum are targeted by integrated Lean candidates. Exact rational tests include sharp two-atom equality; no physical Wilson samples or full formalized Gibbs integral. Actual weighted physical estimate OPEN.
# References
Wilson, Phys. Rev. D 10 (1974) 2445-2459; RLB-01 #159; GAR-01 #163; WSB-01 parent. Standard Kantorovich and log-partition identities.
