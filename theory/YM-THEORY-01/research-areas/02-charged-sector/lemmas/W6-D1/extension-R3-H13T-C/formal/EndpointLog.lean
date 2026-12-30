import Mathlib

namespace WilsonEndpoint
/-- Scalar reciprocal endpoint ratio identity only; not a formalization of the
    signed spin model, Haar integration, or essential oscillation. -/
theorem reciprocal_log_gap (a b : ℝ) (ha : 0 < a) (hb : 0 < b) :
    Real.log (a / b) - Real.log (b / a) =
      2 * (Real.log a - Real.log b) := by
  rw [Real.log_div (ne_of_gt ha) (ne_of_gt hb),
      Real.log_div (ne_of_gt hb) (ne_of_gt ha)]
  ring
end WilsonEndpoint

#print axioms WilsonEndpoint.reciprocal_log_gap
