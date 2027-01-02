import Mathlib

namespace NeutralAnchorRefresh

/-- Exact quadratic perspective gap used in the pairwise-mixture argument. -/
theorem perspective_gap_identity (a b c d t : ℝ) (hc : c ≠ 0) (hd : d ≠ 0) :
    ((t * a^2 / c + (1-t) * b^2 / d) * (t*c + (1-t)*d) -
      (t*a + (1-t)*b)^2) * (c*d) =
      t*(1-t)*(a*d-b*c)^2 := by
  field_simp [hc, hd] <;> ring

/-- Two-point joint convexity of the scalar quadratic perspective;
    this is the pointwise finite-mixture certificate, not a measure theorem. -/
theorem quadratic_perspective_two (a b c d t : ℝ)
    (hc : 0 < c) (hd : 0 < d) (ht0 : 0 ≤ t) (ht1 : t ≤ 1) :
    (t*a + (1-t)*b)^2 / (t*c + (1-t)*d) ≤
      t*a^2/c + (1-t)*b^2/d := by
  have hu : 0 ≤ 1-t := by linarith
  have hpos : 0 < t*c + (1-t)*d := by
    rcases eq_or_lt_of_le ht0 with hzero | htp
    · rw [← hzero]
      simpa using hd
    · exact add_pos_of_pos_of_nonneg (mul_pos htp hc) (mul_nonneg hu hd.le)
  apply (div_le_iff₀ hpos).2
  have hnonneg :
      0 ≤ ((t*a^2/c + (1-t)*b^2/d)*(t*c+(1-t)*d) -
        (t*a+(1-t)*b)^2)*(c*d) := by
    rw [perspective_gap_identity a b c d t (ne_of_gt hc) (ne_of_gt hd)]
    exact mul_nonneg (mul_nonneg ht0 hu) (sq_nonneg _)
  by_contra h
  have hneg :
      (t*a^2/c + (1-t)*b^2/d)*(t*c+(1-t)*d) -
        (t*a+(1-t)*b)^2 < 0 := sub_neg.mpr (lt_of_not_ge h)
  exact (not_lt_of_ge hnonneg) (mul_neg_of_neg_of_pos hneg (mul_pos hc hd))

/-- Scalar upper bound on the exponential cost in the Wilson shell.
    B is the field scale, r,s the two radii, w the radius of 2h-k,
    δ is the squared chord, and the Euclidean identity is an input. -/
theorem shell_exponential_drift (B r s w δ : ℝ)
    (hB : 0 < B) (hrl : 3*B/4 ≤ r) (hsl : 3*B/4 ≤ s)
    (hr : r ≤ B) (hs : s ≤ B) (hw : 2*r-s ≤ w) (hδ : 0 ≤ δ)
    (hid : w^2 = (2*r-s)^2 + 2*r*s*δ) :
    w+s-2*r ≤ 2*B*δ := by
  have hs0 : 0 ≤ s := by linarith
  have he : 0 ≤ w-(2*r-s) := sub_nonneg.mpr hw
  have hden : B ≤ w+(2*r-s) := by linarith
  have hmul := mul_le_mul_of_nonneg_left hden he
  have hrs : r*s ≤ B*B := mul_le_mul hr hs hs0 hB.le
  have hbound := mul_le_mul_of_nonneg_right hrs hδ
  have hexact : (w-(2*r-s))*(w+(2*r-s)) = 2*r*s*δ := by
    nlinarith [hid]
  rw [hexact] at hmul
  have hscaled : (w-(2*r-s))*B ≤ (2*B*δ)*B := by
    nlinarith [hmul, hbound]
  have hcancel := (mul_le_mul_right hB).1 hscaled
  linarith

#print axioms perspective_gap_identity
#print axioms quadratic_perspective_two
#print axioms shell_exponential_drift

end NeutralAnchorRefresh
