import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Analysis.NormedSpace.HahnBanach.Separation
namespace GD32
open scoped BigOperators
-- Representability on one common denominator, not an algorithm for reduction.
def lattice (P : ℕ) (x : ℝ) := ∃ z : ℤ, x * P = z

theorem onGrid {P : ℕ} {x : ℝ} (a : ℤ) (b : ℕ) (div : b ∣ P) (eq : x*b = a) :
    lattice P x := by
  obtain ⟨d,rfl⟩ := div
  refine ⟨a*d,?_⟩
  push_cast
  rw [← mul_assoc,eq]

theorem gridAdd {P : ℕ} {x y : ℝ} (hx : lattice P x) (hy : lattice P y) :
    lattice P (x+y) := by
  obtain ⟨a,ha⟩ := hx
  obtain ⟨b,hb⟩ := hy
  exact ⟨a+b,by rw [add_mul,ha,hb,Int.cast_add]⟩

theorem gridSub {P : ℕ} {x y : ℝ} (hx : lattice P x) (hy : lattice P y) :
    lattice P (x-y) := by
  obtain ⟨a,ha⟩ := hx
  obtain ⟨b,hb⟩ := hy
  exact ⟨a-b,by rw [sub_mul,ha,hb,Int.cast_sub]⟩

theorem gridMul {P M : ℕ} {x y : ℝ} (hx : lattice P x) (hy : lattice M y) :
    lattice (P*M) (x*y) := by
  obtain ⟨a,ha⟩ := hx
  obtain ⟨b,hb⟩ := hy
  refine ⟨a*b,?_⟩
  rw [Nat.cast_mul,Int.cast_mul,← ha,← hb]
  ring

noncomputable def balance (h c : ℝ) : List ℝ → ℝ
 | [] => c
 | x::xs => balance h (min h (c+1-x)) xs

theorem gridReplay (P : ℕ) (xs : List ℝ) (h c : ℝ) (hh : lattice P h)
    (hc : lattice P c) (fees : ∀ x ∈ xs, lattice P x) : lattice P (balance h c xs) := by
  induction xs generalizing c with
  | nil => exact hc
  | cons x xs ih =>
    have one : lattice P 1 := ⟨P,by simp⟩
    have l := gridSub (gridAdd hc one) (fees x (by simp))
    apply ih _ _ (fun y hy => fees y (by simp [hy]))
    rcases le_total h (c+1-x) with a|a
    · rwa [min_eq_left a]
    · rwa [min_eq_right a]

theorem gridMix {I : Type} [Fintype I] (P M : ℕ) (x w : I → ℝ)
    (hx : ∀ i, lattice P (x i)) (hw : ∀ i, lattice M (w i)) :
    lattice (P*M) (∑ i, x i*w i) := by
  have aux : ∀ s : Finset I, lattice (P*M) (∑ i ∈ s, x i*w i) := by
    classical
    intro s
    induction s using Finset.induction_on with
    | empty => exact ⟨0,by simp⟩
    | @insert a s h ih =>
      rw [Finset.sum_insert h]
      exact gridAdd (gridMul (hx a) (hw a)) ih
  exact aux _

-- Record recurrence with subtraction of a credit, followed by a running maximum.
theorem records (D : ℕ) (Y J inc credit : ℕ → ℝ) (n : ℕ)
    (start : lattice D (Y 0) ∧ lattice D (J 0))
    (hi : ∀ i, lattice D (inc i) ∧ lattice D (credit i))
    (sy : ∀ i, Y (i+1) = Y i + inc i - credit i)
    (sj : ∀ i, J (i+1) = max (J i) (Y (i+1))) :
    lattice D (Y n) ∧ lattice D (J n) := by
  induction n with
  | zero => exact start
  | succ i ih =>
    have y : lattice D (Y (i+1)) := by
      rw [sy]
      exact gridSub (gridAdd ih.1 (hi i).1) (hi i).2
    refine ⟨y,?_⟩
    rw [sj]
    rcases le_total (J i) (Y (i+1)) with a|a
    · rwa [max_eq_right a]
    · rw [max_eq_left a];exact ih.2

theorem productBits (ds : List ℕ) (L : ℕ) (h : ∀ d ∈ ds, d ≤ 2^L) :
    ds.prod ≤ 2^(L*ds.length) := by
  induction ds with
  | nil => simp
  | cons d ds ih =>
    rw [List.prod_cons,List.length_cons,mul_add,mul_one,add_comm,pow_add]
    exact Nat.mul_le_mul (h d (by simp)) (ih fun e he => h e (by simp [he]))

theorem numeratorBits (P B H : ℕ) (x : ℝ) (hx : lattice P x)
    (hp : (P:ℝ) < 2^B) (mag : |x| ≤ 2^H) :
    ∃ a : ℤ, x*P = a ∧ |(a:ℝ)| < 2^(B+H) := by
  obtain ⟨a,ha⟩ := hx
  refine ⟨a,ha,?_⟩
  rw [← ha,abs_mul,abs_of_nonneg (show (0:ℝ) ≤ (P:ℝ) from Nat.cast_nonneg P),pow_add,mul_comm]
  exact lt_of_le_of_lt (mul_le_mul_of_nonneg_left mag (Nat.cast_nonneg P))
    (mul_lt_mul_of_pos_right hp (by positivity : (0:ℝ) < 2^H))

-- A common denominator for a complete cash sum with unequal denominators.
theorem cashWidth {I : Type} [Fintype I] (fees : I → ℝ) (d : I → ℕ)
    (u : ℕ) (small : ∀ i, d i ≤ 2^u)
    (repr : ∀ i, lattice (d i) (fees i)) (positive : ∀ i, 0 < d i) :
    ∃ P : ℕ, 0 < P ∧ P ≤ 2^(u*Fintype.card I) ∧ lattice P (∑ i, fees i) := by
  classical
  let P := ∏ i, d i
  refine ⟨P,Finset.prod_pos (fun i _ => positive i),?_,?_⟩
  · calc
      P ≤ ∏ _i : I, (2:ℕ)^u := Finset.prod_le_prod' (fun i _ => small i)
      _ = _ := by rw [Finset.prod_const,Finset.card_univ,pow_mul]
  · have h : ∀ i, lattice P (fees i) := by
      intro i
      obtain ⟨a,e⟩ := repr i
      exact onGrid a (d i) (Finset.dvd_prod_of_mem d (Finset.mem_univ i)) e
    have aux : ∀ s : Finset I, lattice P (∑ i ∈ s, fees i) := by
      intro s
      induction s using Finset.induction_on with
      | empty => exact ⟨0,by simp⟩
      | @insert i s hi ih =>
        rw [Finset.sum_insert hi]
        exact gridAdd (h i) ih
    exact aux _
end GD32
#print axioms GD32.onGrid
#print axioms GD32.gridAdd
#print axioms GD32.gridSub
#print axioms GD32.gridMul
#print axioms GD32.gridReplay
#print axioms GD32.gridMix
#print axioms GD32.records
#print axioms GD32.productBits
#print axioms GD32.numeratorBits
#print axioms GD32.cashWidth
