import Mathlib

namespace WilsonMomentObstruction

theorem rare_atom_variance_bound (x : ℝ) (hx0 : 0 ≤ x) (hx1 : x ≤ 1) :
    (1 - x)^2 * (1 + x) ≤ 1 + x := by
  have h : (1 - x)^2 ≤ 1 := by
    nlinarith [mul_nonneg hx0 (sub_nonneg.mpr hx1)]
  have h' : 0 ≤ 1 + x := by linarith
  nlinarith [mul_nonneg (sub_nonneg.mpr h) h']

theorem cubic_rare_atom_numerator (m : ℝ) (hm : 0 ≤ m) :
    m^3 ≤ (1 + m)^3 := by
  nlinarith [sq_nonneg m]

#print axioms rare_atom_variance_bound
#print axioms cubic_rare_atom_numerator

end WilsonMomentObstruction
