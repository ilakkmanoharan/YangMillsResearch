import Mathlib

namespace H13TA

-- Scoped scalar candidates, not the Markov or Wilson theorem.
theorem equalBlockBudget (u v n : ℝ) (hn : 0 < n) (h : n * u ≤ v) :
    u ≤ v / n := by
  apply (le_div_iff₀ hn).2
  simpa [mul_comm] using h

theorem coarseBudgetScalar (x y : ℝ) (hx : 0 < x) (hxy : x ≤ y) :
    Real.log x ≤ Real.log y := by
  exact Real.log_le_log hx hxy

#print axioms equalBlockBudget
#print axioms coarseBudgetScalar
end H13TA
