import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Analysis.NormedSpace.HahnBanach.Separation
namespace GD32
open scoped BigOperators
variable {Ω : Type} [Fintype Ω]
noncomputable def E (p x : Ω → ℝ) := ∑ i, p i * x i

-- A last dummy price equal to the final real price avoids a boundary convention.
theorem learner (p : Ω → ℝ) (S r c : ℕ → Ω → ℝ) (n : ℕ)
    (hp : ∀ i, 0 ≤ p i) (start : ∀ i, S 0 i = 0)
    (step : ∀ j i, S (j+1) i = S j i + 1 - c j i)
    (fair : ∀ j, E p (fun i => (r (j+1) i-r j i)*S (j+1) i) = 0)
    (last : ∀ i, 0 ≤ r n i * S n i) :
    ∑ j ∈ Finset.range n, E p (fun i => r j i*(c j i-1)) ≤ 0 := by
  let V := fun j => E p (fun i => r j i * S j i)
  have inv : ∀ t, (∑ j ∈ Finset.range t, E p (fun i => r j i*(c j i-1))) + V t = 0 := by
    intro t
    induction t with
    | zero => simp [V,E,start]
    | succ j ih =>
      have eq : E p (fun i => r j i*(c j i-1)) + V (j+1) =
          V j + E p (fun i => (r (j+1) i-r j i)*S (j+1) i) := by
        simp only [V,E]
        rw [← Finset.sum_add_distrib,← Finset.sum_add_distrib]
        exact Finset.sum_congr rfl fun i _ => by rw [step]; ring
      rw [Finset.sum_range_succ,add_assoc,eq,fair,add_zero,ih]
  have v : 0 ≤ V n := Finset.sum_nonneg fun i _ => mul_nonneg (hp i) (last i)
  linarith [inv n]

theorem clip (A u q R : ℝ) (ha : 0 < A) (h : A ≤ q) (hr : 0 ≤ R)
    (low : 0 < R → 2 * min q (u+R) ≤ A) :
    (min q (u+R)-A)^2 + A*R ≤ (u-A)^2 := by
  rcases le_total (u+R) q with l|l
  · rw [min_eq_right l] at *
    rcases hr.eq_or_lt with e|e
    · rw [← e]; simp
    · nlinarith [mul_le_mul_of_nonneg_right (low e) hr]
  · rw [min_eq_left l] at *
    rcases hr.eq_or_lt with e|e
    · rw [← e] at l ⊢
      nlinarith [mul_nonneg (show 0 ≤ u-q by linarith) (show 0 ≤ u+q-2*A by linarith)]
    · have s := low e
      linarith

-- This block explicitly requires A positive, as it is for every nonempty window.
theorem window (p : Ω → ℝ) (Z X R q : ℕ → Ω → ℝ) (A m : ℝ) (n : ℕ)
    (ha : 0 < A) (hp : ∀ i, 0 ≤ p i) (hn : ∑ i, p i = 1)
    (start : ∀ i, Z 0 i = 0)
    (step : ∀ j i, Z (j+1) i = min (q j i) (Z j i + X j i + R j i))
    (capHi : ∀ j i, A ≤ q j i) (hr : ∀ j i, 0 ≤ R j i)
    (low : ∀ j i, 0 < R j i → 2*Z (j+1) i ≤ A)
    (orth : ∀ j, E p (fun i => (Z j i-A)*X j i) = 0)
    (var : ∀ j, E p (fun i => (X j i)^2) ≤ m^2) :
    A * ∑ j ∈ Finset.range n, E p (R j) ≤ A^2+n*m^2 := by
  let V := fun j => E p (fun i => (Z j i-A)^2)
  have inv : ∀ t : ℕ, V t + A * ∑ j ∈ Finset.range t, E p (R j) ≤ A^2+t*m^2 := by
    intro t
    induction t with
    | zero =>
      simp [V,E,start,← Finset.sum_mul,hn]
    | succ j ih =>
      have bound : V (j+1) + A * E p (R j) ≤
          V j + 2 * E p (fun i => (Z j i-A)*X j i) + E p (fun i => (X j i)^2) := by
        simp only [V,E]
        simp only [Finset.mul_sum,← Finset.sum_add_distrib]
        apply Finset.sum_le_sum
        intro i _
        have l := low j i
        rw [step] at l ⊢
        have b := clip A (Z j i+X j i) (q j i) (R j i) ha (capHi j i) (hr j i) l
        linarith [mul_le_mul_of_nonneg_left b (hp i)]
      rw [Finset.sum_range_succ,Nat.cast_succ]
      linarith [var j,orth j]
  have v : 0 ≤ V n := Finset.sum_nonneg fun i _ => mul_nonneg (hp i) (sq_nonneg _)
  linarith [inv n]
end GD32
#print axioms GD32.learner
#print axioms GD32.clip
#print axioms GD32.window
