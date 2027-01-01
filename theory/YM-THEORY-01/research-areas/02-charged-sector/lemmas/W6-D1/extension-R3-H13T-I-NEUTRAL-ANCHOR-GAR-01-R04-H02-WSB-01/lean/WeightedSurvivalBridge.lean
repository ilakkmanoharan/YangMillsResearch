import Mathlib

namespace WeightedSurvivalBridge

/-- Pointwise interval certificate behind the sharp second-moment bound. -/
theorem interval_quadratic (l u x : ℝ) (hl : l ≤ x) (hu : x ≤ u) :
    x^2 ≤ (l+u)*x-l*u := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hl) (sub_nonneg.mpr hu)]

/-- Sharp normalized second-moment estimate after integrating the interval certificate.
    Here m and s denote the first and second raw moments. -/
theorem kantorovich_second_moment (l u m s : ℝ)
    (hl : 0 < l) (hu : 0 < u) (hm : 0 < m)
    (hs : s ≤ (l+u)*m-l*u) :
    s/m^2 ≤ (l+u)^2/(4*l*u) := by
  have hm2 : 0 < m^2 := sq_pos_of_pos hm
  have hd : 0 < 4*l*u := mul_pos (mul_pos (by norm_num) hl) hu
  apply (div_le_div_iff₀ hm2 hd).2
  calc
    s*(4*l*u) ≤ ((l+u)*m-l*u)*(4*l*u) := mul_le_mul_of_nonneg_right hs hd.le
    _ ≤ (l+u)^2*m^2 := by
      have hgap : (l+u)^2*m^2 - ((l+u)*m-l*u)*(4*l*u) =
          ((l+u)*m-2*l*u)^2 := by ring
      have hsq := sq_nonneg ((l+u)*m-2*l*u)
      rw [← hgap] at hsq
      linarith

/-- Two-step scalar cancellation in the ground-state transform.
    The multistep bridge cancellation is the corresponding analytic iteration. -/
theorem ground_bridge_two_step (k1 k2 hx hy hz lam : ℝ)
    (hX : 0 < hx) (hY : 0 < hy) (hL : 0 < lam) :
    (k1*hy/(lam*hx))*(k2*hz/(lam*hy)) =
      (k1*k2)*hz/(lam^2*hx) := by
  field_simp [ne_of_gt hX, ne_of_gt hY, ne_of_gt hL] <;> ring

/-- Finite weighted exceptional-history estimate. The error budget e is
    allowed to grow on rare fibers; only its weighted sum must be bounded. -/
theorem weighted_exception_budget {ι : Type*} (I : Finset ι)
    (w b e : ι → ℝ) (M K : ℝ)
    (hw : ∀ i ∈ I, 0 ≤ w i) (hW : ∑ i ∈ I, w i = 1)
    (hb : ∀ i ∈ I, b i ≤ M+e i)
    (he : ∑ i ∈ I, w i*e i ≤ K) :
    ∑ i ∈ I, w i*b i ≤ M+K := by
  calc
    ∑ i ∈ I, w i*b i ≤ ∑ i ∈ I, w i*(M+e i) :=
      Finset.sum_le_sum (fun i hi => mul_le_mul_of_nonneg_left (hb i hi) (hw i hi))
    _ = (∑ i ∈ I, w i)*M + ∑ i ∈ I, w i*e i := by
      simp only [mul_add, Finset.sum_add_distrib, Finset.sum_mul]
    _ ≤ M+K := by rw [hW, one_mul]; exact add_le_add_left he M

#print axioms interval_quadratic
#print axioms kantorovich_second_moment
#print axioms ground_bridge_two_step
#print axioms weighted_exception_budget

end WeightedSurvivalBridge
