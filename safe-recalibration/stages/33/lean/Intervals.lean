import Game
import Mathlib.Data.Real.Sqrt
namespace GD33
open scoped BigOperators

variable {A : Type} [DecidableEq A]
-- Bin coefficients are sqrt(k times piece mass). Omit all zero-mass pieces.
structure Cut (U : Finset A) (v : A → ℝ) where
  S : Finset A
  sub : S ⊆ U
  full : en U v = 1
  pos : S = ∅ ∨ 0 < en S v
  tie : A
  fresh : tie ∉ U

variable {U : Finset A} {v : A → ℝ}

omit [DecidableEq A] in
theorem enMono (S : Finset A) (sub : S ⊆ U) (a : A → ℝ) :
    en S a ≤ en U a := Finset.sum_le_sum_of_subset_of_nonneg sub fun _ _ _ => sq_nonneg _

noncomputable def make (c : Cut U v) : Signal A where
  S := if c.S = ∅ then {c.tie} else c.S
  D := U \ c.S
  a := if c.S = ∅ then fun _ => 1 else fun j => v j / Real.sqrt (en c.S v)
  b := v
  tie := c.tie
  t := Real.sqrt (en c.S v)
  unit := by
    split
    · simp [en]
    next h =>
      have p := c.pos.resolve_left h
      simp only [en,div_pow,← Finset.sum_div]
      exact (by rw [Real.sq_sqrt p.le,div_self p.ne'] : en c.S v / Real.sqrt (en c.S v)^2 = 1)
  rest := (enMono _ (Finset.sdiff_subset) v).trans c.full.le
  low := Real.sqrt_nonneg _
  high := by
    have m := (enMono _ c.sub v).trans c.full.le
    exact (Real.sqrt_le_one).mpr m
  apart := by
    intro j h
    split at h
    · have e := Finset.mem_singleton.mp h
      exact fun z => c.fresh (e ▸ (Finset.mem_sdiff.mp z).1)
    · exact fun z => (Finset.mem_sdiff.mp z).2 h
  fresh := fun z => c.fresh (Finset.mem_sdiff.mp z).1

theorem used (c : Cut U v) : support (make c) = insert c.tie c.S := by
  simp only [support,make]
  split
  next h => simp [h]
  · rfl

theorem sameBin (c : Cut U v) (w : World A) :
    lin U v w = Y (make c) w + (make c).t * X (make c) w := by
  have l : lin U v w = lin (U \ c.S) v w + lin c.S v w :=
    (Finset.sum_sdiff c.sub).symm
  rw [l]
  apply congrArg (fun x => lin (U \ c.S) v w + x)
  by_cases h : c.S = ∅
  · simp [make,X,h,en,lin]
  have p := Real.sqrt_pos.mpr (c.pos.resolve_left h)
  simp only [X,make,if_neg h,lin,Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro j _
  rw [← mul_assoc,mul_div_cancel₀ _ p.ne']

variable {I B : Type} [Fintype I] [Fintype B] [DecidableEq B] [Fintype A]

-- Geometry input: scaled interval mass m_i = k p(I_i) and a largest bin slice.
-- The quantitative premise is exactly the elementary two-bin/full-bin estimate.
theorem intervalRegret (bins : B → Finset A) (coef : A → ℝ) (bin : I → B)
    (c : ∀ i, Cut (bins (bin i)) coef) (mass : I → ℝ) (seen : I → I → Prop)
    (geometry : ∀ i, min 1 (mass i / 2) ≤ en (c i).S coef)
    (separate : ∀ i j, seen i j → ∀ r ∈ insert (c j).tie (c j).S,
      r ∉ insert (c i).tie (c i).S)
    (act : I → World A → ℝ)
    (legal : ∀ i w, 0 ≤ act i w ∧ act i w ≤ 1)
    (causal : ∀ i w u, (∀ j, seen i j → sig (make (c j)) w = sig (make (c j)) u) →
      act i w = act i u) :
    ∃ (w : World A) (e : B → Bool),
      3 * (∑ i, min 1 (Real.sqrt (mass i))) ≤ 1280 * Real.sqrt 2 * ∑ i,
       (gain ((1+sig (make (c i)) w)/2) (bit (e (bin i))) -
        gain ((1+sig (make (c i)) w)/2) (act i w)) := by
  have dis : ∀ i j, seen i j → ∀ r ∈ support (make (c j)), r ∉ support (make (c i)) := by
    simpa only [used] using separate
  obtain ⟨w,e,h⟩ := cubeRegret (fun i => make (c i)) bin (fun b => lin (bins b) coef)
    seen dis (fun i => sameBin (c i)) act legal causal
  have u : (∑ i, min 1 (Real.sqrt (mass i))) ≤ Real.sqrt 2 * ∑ i, (make (c i)).t := by
    rw [Finset.mul_sum]
    apply Finset.sum_le_sum
    intro i _
    change _ ≤ Real.sqrt 2 * Real.sqrt (en (c i).S coef)
    rw [← Real.sqrt_mul (by norm_num : (0:ℝ) ≤ 2)]
    have l := geometry i
    rcases le_total 1 (mass i/2) with h1|h1
    · rw [min_eq_left h1] at l
      exact (min_le_left ..).trans (Real.one_le_sqrt.mpr (by linarith))
    · rw [min_eq_right h1] at l
      exact (min_le_right ..).trans (Real.sqrt_le_sqrt (by linarith))
  exact ⟨w,e,by linarith [mul_le_mul_of_nonneg_left h (Real.sqrt_nonneg 2)]⟩
end GD33
#print axioms GD33.enMono
#print axioms GD33.used
#print axioms GD33.sameBin
#print axioms GD33.intervalRegret
