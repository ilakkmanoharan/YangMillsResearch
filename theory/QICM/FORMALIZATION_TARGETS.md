# QICM initial mathematical reduction and formalization targets

Version: 2027-01-01. **All eight targets are planned, unchecked for this program, and not claimed as new or as Lean-verified.** Several are standard mathematics; reuse existing Lean statements and cite their sources, deduplicate against the W6/W7 and cross-topic lemma catalog before opening any new proof batch. No placeholder proof is accepted as evidence. The open Wilson or gravity model-specific claims remain open.

[Research agenda](README.md) · [Machine register](OBJECTIVES.json)

## QICM-R01.H01 — Coherence–distinguishability identity

- Parent objective: QICM-01
- Statement and assumptions: For normalized pure states u,v, with C=|⟨u,v⟩| and D=½||uu†−vv†||₁, prove C²+D²=1 in finite dimension.
- Candidate Lean declaration: `qicm_pure_state_coherence_distinguishability` (not an existing declaration claim).
- Status: PLANNED / UNCHECKED; no proof artifact or receipt.

## QICM-R01.H02 — Reduced-state off-diagonal factor

- Parent objective: QICM-01
- Statement and assumptions: For a normalized two-branch pure state α|A⟩⊗u+β|B⟩⊗v with orthogonal A,B and unit u,v, partial trace gives off-diagonal entry α conjugate(β)⟨v,u⟩.
- Candidate Lean declaration: `qicm_partial_trace_off_diagonal` (not an existing declaration claim).
- Status: PLANNED / UNCHECKED; no proof artifact or receipt.

## QICM-R02.H01 — Likelihood second moment implies TV control

- Parent objective: QICM-04
- Statement and assumptions: For finite probability distributions Q≪P, L=dQ/dP, prove TV(P,Q)≤½ sqrt(E_P[(L−1)²]); extend to probability measures by Cauchy–Schwarz.
- Candidate Lean declaration: `qicm_likelihood_chi_square_tv` (not an existing declaration claim).
- Status: PLANNED / UNCHECKED; no proof artifact or receipt.

## QICM-R02.H02 — Rare-event likelihood-tail bound

- Parent objective: QICM-04
- Statement and assumptions: For K>0 and L≥0 with E_P[L]=1 and finite E_P[L²], prove Q{L>K} ≤ E_P[L²]/K and P{L>K} ≤ E_P[L²]/K².
- Candidate Lean declaration: `qicm_likelihood_tail_budget` (not an existing declaration claim).
- Status: PLANNED / UNCHECKED; no proof artifact or receipt.

## QICM-R03.H01 — Contraction under iteration

- Parent objective: QICM-05
- Statement and assumptions: For a bounded linear operator K on a normed space, ||K||≤q with 0≤q<1 implies ||K^n f||≤q^n||f||; extend to compatible varying spaces/operators.
- Candidate Lean declaration: `qicm_uniform_contraction_iterate` (not an existing declaration claim).
- Status: PLANNED / UNCHECKED; no proof artifact or receipt.

## QICM-R04.H01 — Positive spectral measure exclusion

- Parent objective: QICM-06
- Statement and assumptions: If μ is a finite positive measure on [0,∞) and ∫ exp(−tE)dμ(E) ≤ C exp(−Δt) for all t≥0 with finite C and Δ>0, prove μ([0,Δ))=0. Then formulate the dense-family Hamiltonian spectral projection corollary with explicit assumptions.
- Candidate Lean declaration: `qicm_laplace_decay_spectral_exclusion` (not an existing declaration claim).
- Status: PLANNED / UNCHECKED; no proof artifact or receipt.

## QICM-R05.H01 — Positive smeared noise covariance

- Parent objective: QICM-03
- Statement and assumptions: For a state ω on an operator algebra and finite family of centered self-adjoint observables A_i, prove ∑_{ij}c_i c_j ω({A_i,A_j}/2)≥0 for real coefficients c_i.
- Candidate Lean declaration: `qicm_symmetric_covariance_psd` (not an existing declaration claim).
- Status: PLANNED / UNCHECKED; no proof artifact or receipt.

## QICM-R06.H01 — Deterministic phase does not cause decoherence

- Parent objective: QICM-02
- Statement and assumptions: For diagonal unitary U=diag(e^{iφ_A},e^{iφ_B}) in a two-path basis, prove |(UρU†)_{AB}|=|ρ_{AB}|; localization/collapse is not implied by deterministic phase evolution.
- Candidate Lean declaration: `qicm_diagonal_unitary_preserves_coherence` (not an existing declaration claim).
- Status: PLANNED / UNCHECKED; no proof artifact or receipt.

## First decisive proof sequence

1. Start from the finite probability-space likelihood and rare-tail reductions (R02.H01–H02); use Cauchy–Schwarz and Markov's inequality. Cross-check existing exact W6-D1 proofs before implementation.
2. Formalize or reuse norm-contraction iteration (R03.H01) and isolate the actual Wilson-specific uniform contraction obligation rather than assuming it.
3. Formalize positive spectral-measure exclusion (R04.H01); for any b<Δ, use μ([0,b])e^(−tb)≤C e^(−tΔ), then take t→∞ and a countable increasing b→Δ. Separate reconstruction and physical density requirements.
4. In the independent supporting quantum-information track, formalize/reuse finite-dimensional R01.H01–H02 and R06.H01. For R05.H01, the quadratic form is the state expectation of a squared self-adjoint finite linear combination, hence nonnegative. Extend to genuine smeared QFT observables only with domains and renormalization handled.
5. For each substantive distinct paper, apply the existing integrated reduction–hypothesis–proof batch protocol; record exact statements, toolchain, checker/axioms, commit, logs, dependencies, proof scope, and real publication receipts. Keep OPEN or FAILED where not discharged. Do not turn the roadmap into a duplicate paper/submission or claim an external result without evidence.
