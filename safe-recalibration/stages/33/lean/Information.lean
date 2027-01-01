import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Analysis.NormedSpace.HahnBanach.Separation
namespace GD32
open scoped BigOperators

-- Hindsight bit can be scored against a fractional choice in [0,1].
noncomputable def cap (x : ℝ) := max (-5 : ℝ) (min 5 x)
noncomputable def moment (w y : ℝ) := w^2 - w^4/8 - w^2*y^2/4
noncomputable def delta (t w y : ℝ) := cap (y+t*w) - cap (y-t*w)

theorem paired (t w y : ℝ) (ht : 0 ≤ t) (hu : t ≤ 1) (hw : 0 ≤ w) :
    t * moment w y ≤ 8 * delta t w y := by
  have tw := mul_nonneg ht hw
  have hd : 0 ≤ delta t w y := sub_nonneg.mpr
    (max_le_max le_rfl (min_le_min le_rfl (by linarith)))
  by_cases hm : moment w y ≤ 0
  · exact (mul_nonpos_of_nonneg_of_nonpos ht hm).trans (by linarith)
  have hy : y^2 ≤ 4 := by
    by_contra! h
    unfold moment at hm
    nlinarith [mul_nonneg (sq_nonneg w) (sub_nonneg.mpr h.le),sq_nonneg (w^2)]
  have hw2 : w^2 ≤ 8 := by
    by_contra! h
    unfold moment at hm
    nlinarith [mul_nonneg (sq_nonneg w) (sub_nonneg.mpr h.le),sq_nonneg (w*y)]
  have w3 : w ≤ 3 := by nlinarith
  have y2 : y ≤ 2 := by nlinarith
  have y0 : -2 ≤ y := by nlinarith
  have tw3 : t*w ≤ 3 := (mul_le_of_le_one_left hw hu).trans w3
  have u : moment w y ≤ 16*w := by
    unfold moment
    nlinarith [sq_nonneg (w^2),sq_nonneg (w*y)]
  unfold delta cap
  rw [min_eq_right (by linarith : y+t*w ≤ 5),max_eq_right (by linarith : -5 ≤ y+t*w),
      min_eq_right (by linarith : y-t*w ≤ 5),max_eq_right (by linarith : -5 ≤ y-t*w)]
  linarith [mul_le_mul_of_nonneg_left u ht]

variable {Ω : Type} [Fintype Ω]

-- Moment assumptions refer to a standardized intersection and its independent remainder.
theorem binGain (p w y : Ω → ℝ) (t : ℝ) (hp : ∀ i, 0 ≤ p i)
    (hw : ∀ i, 0 ≤ w i) (ht : 0 ≤ t) (hu : t ≤ 1)
    (second : ∑ i, p i * (w i)^2 = 1)
    (fourth : ∑ i, p i * (w i)^4 ≤ 3)
    (joint : ∑ i, p i * ((w i)^2 * (y i)^2) ≤ 1) :
    3*t ≤ 1280 * ∑ i, p i * (delta t (w i) (y i) / 20) := by
  have a : (∑ i, p i * moment (w i) (y i)) =
      (∑ i, p i * (w i)^2) - (∑ i, p i * (w i)^4)/8 -
      (∑ i, p i * ((w i)^2 * (y i)^2))/4 := by
    rw [Finset.sum_div,Finset.sum_div,← Finset.sum_sub_distrib,← Finset.sum_sub_distrib]
    exact Finset.sum_congr rfl fun i _ => by unfold moment; ring
  have l : 3/8 ≤ ∑ i, p i * moment (w i) (y i) := by linarith
  have u : t * (∑ i, p i * moment (w i) (y i)) ≤
      160 * ∑ i, p i * (delta t (w i) (y i)/20) := by
    rw [Finset.mul_sum,Finset.mul_sum]
    exact Finset.sum_le_sum fun i _ => by
      linarith [mul_le_mul_of_nonneg_left (paired t (w i) (y i) ht hu (hw i)) (hp i)]
  linarith [mul_le_mul_of_nonneg_left l ht]

-- Extend a symmetric sum by an independent sign with coefficient a.
theorem signStep (x a : ℝ) :
    ((x+a)^2+(x-a)^2)/2 = x^2+a^2 ∧
    ((x+a)^4+(x-a)^4)/2 = x^4+6*x^2*a^2+a^4 := by
  constructor <;> ring

noncomputable def moments : List ℝ → ℝ × ℝ
  | [] => (0,0)
  | a::xs => let (s,f) := moments xs
             (s+a^2,f+6*s*a^2+a^4)

theorem fourthBound (xs : List ℝ) :
    (moments xs).2 ≤ 3*(moments xs).1^2 := by
  induction xs with
  | nil => simp [moments]
  | cons a xs ih =>
    simp only [moments]
    nlinarith [sq_nonneg (a^2)]

-- Extract one fixed input from a finite law after averaging learner randomness.
theorem extractStream (p loss : Ω → ℝ) (r : ℝ)
    (hp : ∀ i, 0 < p i) (hn : ∑ i, p i = 1)
    (h : r ≤ ∑ i, p i * loss i) : ∃ i, r ≤ loss i := by
  by_contra! bad
  have non : (Finset.univ : Finset Ω).Nonempty := by
    by_contra he
    rw [Finset.not_nonempty_iff_eq_empty.mp he, Finset.sum_empty] at hn
    norm_num at hn
  have fail : (∑ i, p i * loss i) < ∑ i, p i * r :=
    Finset.sum_lt_sum_of_nonempty non (fun i _ => mul_lt_mul_of_pos_left (bad i) (hp i))
  rw [← Finset.sum_mul,hn,one_mul] at fail
  exact (not_lt_of_ge h) fail

-- No interchange of adversaries. Apply pointwise to each randomized learner.
theorem jointLower {X : Type} (loss : X → ℝ) (G U a b c : ℝ)
    (ha : 0 < a) (hb : 0 < b) (hc : 0 ≤ c)
    (info : ∃ x, a*G ≤ loss x)
    (budget : ∃ x, b*U-c*G ≤ loss x) :
    ∃ x, a*b*(G+U) ≤ (a+b+c)*loss x := by
  obtain ⟨x,hx⟩ := info
  obtain ⟨y,hy⟩ := budget
  have aux : ∀ z, loss x ≤ loss z → loss y ≤ loss z →
      a*b*(G+U) ≤ (a+b+c)*loss z := by
    intro z h1 h2
    linarith [mul_le_mul_of_nonneg_left (hx.trans h1) (add_nonneg hb.le hc),
      mul_le_mul_of_nonneg_left (hy.trans h2) ha.le]
  rcases le_total (loss x) (loss y) with h|h
  · exact ⟨y,aux y h le_rfl⟩
  · exact ⟨x,aux x le_rfl h⟩
end GD32
#print axioms GD32.paired
#print axioms GD32.binGain
#print axioms GD32.signStep
#print axioms GD32.fourthBound
#print axioms GD32.extractStream
#print axioms GD32.jointLower
