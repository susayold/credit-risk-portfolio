import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Analysis.NormedSpace.HahnBanach.Separation
namespace GD32
open scoped BigOperators
noncomputable def replay (h c : ℝ) : List ℝ → ℝ
 | [] => c
 | a::xs => replay h (min h (c+1-a)) xs

theorem replayMono (h : ℝ) (xs : List ℝ) (a b : ℝ) (ab : a ≤ b) :
    replay h a xs ≤ replay h b xs := by
  induction xs generalizing a b with
  | nil => exact ab
  | cons x _xs ih =>
    exact ih _ _ (min_le_min le_rfl (by linarith))

theorem replayCap (h : ℝ) (xs : List ℝ) (a : ℝ) (ha : a ≤ h) :
    replay h a xs ≤ h := by
  induction xs generalizing a with
  | nil => exact ha
  | cons x _xs ih => exact ih _ (min_le_left _ _)

theorem restartExpert (h a : ℝ) (ha : a ≤ h) (past now : List ℝ)
    (safe : 0 ≤ replay h a (past ++ now)) : 0 ≤ replay h h now := by
  have eq : replay h a (past ++ now) = replay h (replay h a past) now := by
    clear safe ha
    induction past generalizing a with
    | nil => rfl
    | cons x _xs ih => exact ih (min h (a+1-x))
  rw [eq] at safe
  exact safe.trans (replayMono h now _ _ (replayCap h past a ha))

-- Squared certificate of the length search. k ≥ 1.
theorem lengthCap (k L R : ℕ) (hk : 1 ≤ k)
    (admissible : L ≤ R ∨ k*L ≤ R^2) : L ≤ R^2 := by
  rcases admissible with l|l
  · exact l.trans (Nat.le_self_pow (by decide) R)
  · exact (Nat.le_mul_of_pos_left L hk).trans l

-- Local losses and charged costs refer to the same arbitrary evaluation time.
-- A late refund allows the charge for a finished phase to decrease.
theorem anytime (C G U : ℝ) (R realPart pad budget loss charge initial income : ℕ → ℝ)
    (n : ℕ) (hc : 0 ≤ C) (hg : 0 ≤ G) (hu : 0 ≤ U)
    (first : 0 ≤ R 0) (rise : ∀ i, 2*R i ≤ R (i+1))
    (last : R n ≤ 2 * max (3*G) U)
    (rg : ∀ i, realPart i ≤ R i) (pg : ∀ i, pad i ≤ R i)
    (ub : ∀ i, budget i ≤ R i)
    (oracle : ∀ i, loss i ≤ C*(realPart i+pad i+budget i))
    (refund : ∀ i, charge i ≤ initial i)
    (safe : ∀ i, initial i ≤ income i) :
    (∑ i ∈ Finset.range (n+1), loss i) ≤ 36*C*(G+U) ∧
    (∑ i ∈ Finset.range (n+1), charge i) ≤ ∑ i ∈ Finset.range (n+1), income i := by
  have dy : ∀ j, (∑ i ∈ Finset.range (j+1), R i) ≤ 2*R j := by
    intro j
    induction j with
    | zero => simp; linarith
    | succ i ih => rw [Finset.sum_range_succ]; linarith [rise i]
  have fin : (∑ i ∈ Finset.range (n+1), R i) ≤ 12*(G+U) := by
    have e : max (3*G) U ≤ 3*(G+U) := max_le (by linarith) (by linarith)
    linarith [dy n]
  refine ⟨?_,Finset.sum_le_sum fun i _ => (refund i).trans (safe i)⟩
  calc
    _ ≤ ∑ i ∈ Finset.range (n+1), 3*C*R i := by
      apply Finset.sum_le_sum
      intro i _
      have l : realPart i+pad i+budget i ≤ 3*R i := by linarith [rg i,pg i,ub i]
      linarith [oracle i,mul_le_mul_of_nonneg_left l hc]
    _ ≤ _ := by
      rw [← Finset.mul_sum]
      linarith [mul_le_mul_of_nonneg_left fin hc]
end GD32
#print axioms GD32.replayMono
#print axioms GD32.replayCap
#print axioms GD32.restartExpert
#print axioms GD32.lengthCap
#print axioms GD32.anytime
