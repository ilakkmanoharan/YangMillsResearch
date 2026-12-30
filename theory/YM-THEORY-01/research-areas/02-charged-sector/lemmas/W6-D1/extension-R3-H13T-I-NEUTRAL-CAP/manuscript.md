# Title

A common Haar cap for boundary-dependent neutral Wilson link overlap

Ilakkuvaselvi Manoharan | Independent Researcher, Naperville, Illinois, USA | ORCID 0009-0008-8073-5416

30 December 2026 | v0.2 | ChatGPT-assisted derivation, computation and drafting; no independent scientific review recorded.

# Abstract

We derive an explicit shared Haar-cap mass for comparable aligned SU(2) Wilson one-link conditional densities, then give a conditional sweep hazard and an obstruction for separated field axes. Full neutral state matching and cutoff-uniform accumulated hazard require additional physical hypotheses. This is a finite analytic research packet with synthetic quadrature only, not an independently reviewed or kernel-verified continuum proof.

# Background and literature

The direct one-link Wilson action calculation uses normalized Haar probability on SU(2). The earlier local-occupation packet (#146) provides a conditional neutral coalescence criterion, and #129 provides stationary neutral contraction background; exact pins appear below. R01 and R01.H01 separate the cap estimate from the sweep assumptions and obstruction.

# Research questions

1. Can comparable aligned conditional fields yield an explicit common Haar submeasure with exact marginals?
2. When can repeated actual conditional updates transfer local overlap to a full neutral-state coalescence hazard?
3. Which separated-axis configurations and volume-dependent sweep products obstruct a cutoff-uniform bound?

# Conjecture

Yang–Mills existence and mass gap remains open. conditional finite analytic scope only.

# Research area

YM-THEORY-01; 02-charged-sector; W6-D1 and independent W6-E1; lemma W6-D1.R3.H13T-I-NEUTRAL-CAP; component W6-D1.R3.H13T-I-NEUTRAL-CAP.

# Focal lemma

Give a conditional local lower-envelope estimate and an explicit incompatible-field obstruction; reduce the actual neutral block hazard to independent geometric and occupation conditions.

# Reduction

W6-D1.R3.H13T-I-NEUTRAL-CAP: common normalized Haar cap and conditional neutral coalescence.

# Derivation

Let H be normalized Haar probability on SU(2), identified with the unit sphere S³ of quaternions. Hold every link except one fixed in the finite Wilson action. With the convention in which a plaquette contributes β Re Tr(U_p)/2 to the exponent, each adjacent plaquette contributes a real linear functional of the chosen unit quaternion u (orientations handled by inversion). The conditional density is q_h(u)=exp(h·u)/∫exp(h·v)dH(v), with h the β-scaled sum of oriented staple quaternions in a common coordinate frame. This applies to an ordinary link conditional with fixed staples, not directly to an arbitrary transfer kernel, gauge quotient, or block marginal.

For h=r a, ‖a‖=1, write Z̃(r)=∫exp(−r‖u−a‖²/2)dH(u). The density in the chord t=‖u−a‖ is (2/π)t²√(1−t²/4) on [0,2]: use θ∈[0,π], polar density (2/π)sin²θ, t=2sin(θ/2). For 0<t≤1 this implies H(t≤s)≥c s³ for 0<s≤1, c=√3/(3π). Also Z̃(r)≤C r^(−3/2), r>0, C=√(2/π), by replacing √(1−t²/4) by 1 and integrating to infinity. For r≥1, Z̃(r)≥e^(−1/2)c r^(−3/2), by restricting to t≤r^(−1/2).

For two actual link conditionals h=r a, k=s b, put R=max(1,r,s). If R=1, both densities dominate e^(−2) H, including zero field, by bounding numerator and normalizer. Otherwise assume r,s≥λR with 0<λ≤1 and ‖a−b‖≤L/√R. On C_a={u: ‖u−a‖≤1/√R}, the chord to b is at most (1+L)/√R. Thus both densities relative to H are at least (λR)^(3/2) exp(−(1+L)²/2)/C. Both dominate this constant times H restricted to C_a, whose mass is at least δ=(1/√(6π)) λ^(3/2) exp(−(1+L)²/2). In particular the common submeasure exists measurably in h,k; use the normalized common cap with mass exactly δ, and independent normalized residual distributions otherwise. This gives each exact marginal and matches the link with probability at least δ. For R=1 use the whole Haar measure with mass e^(−2). Axis choice is arbitrary only at zero field, handled separately. The cap and density construction are Borel for h,k, using a deterministic fallback. A simultaneous gauge change preserving the quaternion metric does not change the two-field bounds; unrelated frames cannot be used for this estimate.

A finite sequence of genuine conditional link updates may be coupled using the above exact marginal-preserving construction. Given surviving pair histories, suppose a specified sweep of m updates hits only favorable fields (or has conditional probability at least q_j of a favorable pair before update j) and that matching each updated link yields an identical final full state, or identical image under the neutral quotient, with no other differing residual coordinates. Then the probability of cumulative successful choices in the sweep is at least the product over j of the conditional lower bounds q_j δ_j, by iterated conditioning on the previously successful choices. This is a conditional sweep estimate, not a direct one-step neutral coupling of an arbitrary transfer K. If the sweep is a valid realization of the actual neutral transition and its assumptions hold uniformly over surviving pairs, the predecessor occupation theorem yields a block coalescence hazard. At repeated block attempts, conditional success bounds p_i imply nonmeeting ≤∏(1−p_i)≤exp(−∑p_i), with a cutoff-uniform positive hazard only if ∑p_i has a uniform positive lower bound. The number of updates may grow, and the product can decay even with constant local bounds. Matching one coordinate is not full-state coalescence when another coordinate still differs.

Separated-field obstruction: when r,s≥1 and axis chord d>0, every u is at distance ≥d/2 from at least one axis. The overlap integral of min(q_h,q_k) is at most the sum of the corresponding two tails. For r≥1, on t≥d/2, exp(−r t²/2)≤exp(−r d²/16)exp(−r t²/4); the numerator ≤2^(3/2)C r^(−3/2) exp(−r d²/16), denominator ≥e^(−1/2)c r^(−3/2). Consequently overlap≤min(1,2^(5/2)(C/c)e^(1/2) exp(−min(r,s)d²/16)). This proves that comparable large fields alone cannot guarantee uniform overlap, even at strictly positive densities. The example is of actual one-link conditional forms for separated staple fields, not a proof such pairs persist with appreciable probability in the specific constrained neutral histories.

The next mathematical obligation is a measurable pair-history construction in a common gauge frame that controls directional chord at scale 1/√R, radial comparability or a replacement overlap estimate, and full neutral quotient coalescence without multiplying a vanishing volume-size product. It cannot be replaced with the charged winding overlap. No cutoff-uniform neutral contraction, Wilson transfer reconstruction, or continuum mass gap is established.

# Formalization

No Lean kernel check or axiom verdict for this analytic result. A complete formalization of the Haar measure, normalizer bounds and measurable coupling remains an open obligation; no proof component is asserted.

# Verification

Run python experiments/check.py from the packet root (SciPy required). See evidence/check.json for the original aggregate and evidence/quadrature-rerun.json plus evidence/quadrature-rerun.stdout.json and evidence/quadrature-rerun.stderr.txt for the separately timestamped reproducibility run bound to the exact experiment source; no Gibbs sampling, exact kernel proof, or axiom verdict.

# Limitations

The exact finite SU(2) cap derivation is analytic; full measure-theoretic statement not formalized. Pair histories, neutral quotient and uniform physical estimates remain open. No official target or publication receipt claimed.

# Future objectives

Establish measurable pair-history geometry in a common frame and prove exact full neutral quotient matching with cutoff-uniform accumulated hazard; formalize the restricted cap and conditional sweep claims using a pinned Lean environment when available.

# References

Predecessor local occupation and neutral coalescence: https://github.com/ilakkmanoharan/YangMillsResearch/pull/146 (exact source head 944a56b021ce7c7811638a52d70febfa2610bebb). Independent stationary neutral contraction: https://github.com/ilakkmanoharan/YangMillsResearch/pull/129 (fb6885870b1dae0717f6f7b2e3a165b91b22e571). The one-link density is derived directly from the finite Wilson exponent; no independent novelty or physical coupling is claimed.
