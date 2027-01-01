import Lean

namespace NeutralAnchorSPP

-- Integer-count certificate of the pointwise propensity domination criterion.
-- This is not a formalization of the Wilson measure or conditional expectation.
structure Atom where
  defect : Nat
  reference : Nat
  surviving : Nat

def referenceMoment : List Atom → Nat
  | [] => 0
  | a :: xs => a.reference * a.defect + referenceMoment xs

def survivingMoment : List Atom → Nat
  | [] => 0
  | a :: xs => a.surviving * a.defect + survivingMoment xs

theorem finite_propensity_domination (xs : List Atom) (P Q : Nat)
    (h : ∀ a ∈ xs, P * a.surviving ≤ Q * a.reference) :
    P * survivingMoment xs ≤ Q * referenceMoment xs := by
  induction xs with
  | nil => simp [survivingMoment, referenceMoment]
  | cons a xs ih =>
    have ha : P * a.surviving ≤ Q * a.reference :=
      h a (by simp)
    have hxs : ∀ b ∈ xs, P * b.surviving ≤ Q * b.reference := by
      intro b hb
      exact h b (by simp [hb])
    have haterm : (P * a.surviving) * a.defect ≤
        (Q * a.reference) * a.defect :=
      Nat.mul_le_mul_right a.defect ha
    have htail := ih hxs
    simp only [survivingMoment, referenceMoment, Nat.mul_add, ← Nat.mul_assoc]
    exact Nat.add_le_add haterm htail

#print axioms finite_propensity_domination

end NeutralAnchorSPP
