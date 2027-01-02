import Lean

namespace JointQLE

structure Atom where
  weight : Nat
  density : Nat
  energy : Nat

def total (f : Atom → Nat) : List Atom → Nat
  | [] => 0
  | a :: xs => f a + total f xs

theorem total_domination (xs : List Atom) (f g : Atom → Nat) (P Q : Nat)
    (h : ∀ a ∈ xs, P * f a ≤ Q * g a) :
    P * total f xs ≤ Q * total g xs := by
  induction xs with
  | nil => simp [total]
  | cons a xs ih =>
    have ha := h a (by simp)
    have ht := ih (by
      intro b hb
      exact h b (by simp [hb]))
    simp only [total, Nat.mul_add]
    exact Nat.add_le_add ha ht

def bm (t : Nat) (a : Atom) : Nat :=
  if a.density < t then a.weight else 0

def be (t : Nat) (a : Atom) : Nat :=
  if a.density < t then a.weight * a.energy else 0

def ref (a : Atom) : Nat := a.weight * a.energy
def act (a : Atom) : Nat := a.density * (a.weight * a.energy)
def score (D : Nat) (a : Atom) : Nat :=
  (D - a.density) * (D - a.density) * a.weight

theorem bad_mass_budget (xs : List Atom) (D t : Nat) :
    ((D-t)*(D-t)) * total (bm t) xs ≤ total (score D) xs := by
  have h := total_domination xs (bm t) (score D) ((D-t)*(D-t)) 1 (by
    intro a _
    by_cases hb : a.density < t
    · have hd : D-t ≤ D-a.density := by omega
      have hh := Nat.mul_le_mul_right a.weight (Nat.mul_le_mul hd hd)
      simpa [bm, score, hb] using hh
    · simp [bm, hb])
  simpa using h

theorem bad_energy_cap (xs : List Atom) (t c K : Nat)
    (hc : ∀ a ∈ xs, a.density < t → c * a.energy ≤ K) :
    c * total (be t) xs ≤ K * total (bm t) xs := by
  apply total_domination
  intro a ha
  by_cases hb : a.density < t
  · have hh := Nat.mul_le_mul_right a.weight (hc a ha hb)
    simpa [bm, be, hb, Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm] using hh
  · simp [bm, be, hb]

theorem reference_comparison (xs : List Atom) (t : Nat) :
    t * total ref xs ≤ total act xs + t * total (be t) xs := by
  induction xs with
  | nil => simp [total]
  | cons a xs ih =>
    have hlocal : t * ref a ≤ act a + t * be t a := by
      by_cases hb : a.density < t
      · simp [be, ref, hb]
      · have hd : t ≤ a.density := by omega
        simpa [be, ref, act, hb] using (Nat.mul_le_mul_right (a.weight * a.energy) hd)
    simp only [total, Nat.mul_add]
    omega

theorem coupled_budget (xs : List Atom) (D t c K : Nat)
    (hc : ∀ a ∈ xs, a.density < t → c * a.energy ≤ K) :
    (c*((D-t)*(D-t))) * (t * total ref xs) ≤
      (c*((D-t)*(D-t))) * total act xs + t*K*total (score D) xs := by
  let M := (D-t)*(D-t)
  have hA := Nat.mul_le_mul_left (c*M) (reference_comparison xs t)
  have hB := Nat.mul_le_mul_left (M*t) (bad_energy_cap xs t c K hc)
  have hC := Nat.mul_le_mul_left (t*K) (bad_mass_budget xs D t)
  have hB' : (c*M)*(t*total (be t) xs) ≤ (t*K)*(M*total (bm t) xs) := by
    simpa [M, Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm] using hB
  have hC' : (t*K)*(M*total (bm t) xs) ≤ t*K*total (score D) xs := by
    simpa [M, Nat.mul_assoc] using hC
  have hLoss := Nat.le_trans hB' hC'
  have hh : (c*M)*(t*total ref xs) ≤ (c*M)*total act xs +
      (c*M)*(t*total (be t) xs) := by
    simpa only [Nat.mul_add] using hA
  exact Nat.le_trans hh (Nat.add_le_add_left hLoss ((c*M)*total act xs))

theorem half_retention (xs : List Atom) (D t c K : Nat)
    (hc : ∀ a ∈ xs, a.density < t → c * a.energy ≤ K)
    (hsmall : 2*(t*K*total (score D) xs) ≤
      (c*((D-t)*(D-t)))*(t*total ref xs)) :
    (c*((D-t)*(D-t)))*(t*total ref xs) ≤
      2*((c*((D-t)*(D-t)))*total act xs) := by
  have h := coupled_budget xs D t c K hc
  omega

#print axioms total_domination
#print axioms bad_mass_budget
#print axioms bad_energy_cap
#print axioms reference_comparison
#print axioms coupled_budget
#print axioms half_retention
end JointQLE
