import Mathlib

/- Scalar candidates only. Not kernel checked in this session. -/
namespace YMCSC01

theorem filter_nonneg (x : ℝ) (hx : 0 ≤ x) (hx1 : x ≤ 1) :
    0 ≤ x * (1 - x) := by
  exact mul_nonneg hx (sub_nonneg.mpr hx1)

theorem filter_upper (x : ℝ) : x * (1 - x) ≤ 1 / 4 := by
  nlinarith [sq_nonneg (x - 1 / 2)]

theorem endpoint_left (x d : ℝ) (hx : 0 ≤ x) (hx1 : x ≤ 1)
    (hd : x ≤ d) : x * (1 - x) ≤ d := by
  nlinarith [sq_nonneg x]

theorem endpoint_right (x d : ℝ) (hx : 0 ≤ x) (hx1 : x ≤ 1)
    (hd : 1 - x ≤ d) : x * (1 - x) ≤ d := by
  nlinarith [sq_nonneg (1 - x)]

theorem witness_band_bound (η δ M band : ℝ)
    (h : η ≤ δ * M + band / 4) :
    4 * (η - δ * M) ≤ band := by
  linarith

theorem witness_band_positive (η δ M band : ℝ)
    (h : η ≤ δ * M + band / 4) (hpos : δ * M < η) :
    0 < band := by
  linarith

#print axioms filter_nonneg
#print axioms filter_upper
#print axioms endpoint_left
#print axioms endpoint_right
#print axioms witness_band_bound
#print axioms witness_band_positive
end YMCSC01
