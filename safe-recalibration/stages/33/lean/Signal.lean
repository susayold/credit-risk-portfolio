import Cube
namespace GD33
open GD32
open scoped BigOperators

structure Signal (A : Type) where
  S : Finset A
  D : Finset A
  a : A → ℝ
  b : A → ℝ
  tie : A
  t : ℝ
  unit : en S a = 1
  rest : en D b ≤ 1
  low : 0 ≤ t
  high : t ≤ 1
  apart : ∀ j ∈ S, j ∉ D
  fresh : tie ∉ D

variable {A : Type} [DecidableEq A]
def support (s : Signal A) := insert s.tie s.S
noncomputable def X (s : Signal A) := lin s.S s.a
noncomputable def Y (s : Signal A) := lin s.D s.b
noncomputable def sig (s : Signal A) (w : World A) :=
  if X s w = 0 then coin w s.tie else if 0 < X s w then (1:ℝ) else -1
noncomputable def soft (v : ℝ) := 1/2 + cap v / 10

theorem softBox (v : ℝ) : 0 ≤ soft v ∧ soft v ≤ 1 := by
  have a : -5 ≤ cap v := le_max_left _ _
  have b : cap v ≤ 5 := max_le (by norm_num) (min_le_left _ _)
  unfold soft
  constructor <;> linarith

omit [DecidableEq A] in
theorem valid (s : Signal A) (w : World A) : sig s w = 1 ∨ sig s w = -1 := by
  unfold sig coin
  split_ifs <;> simp

theorem opposite (s : Signal A) (w : World A) :
    X s (flip (support s) w) = -X s w ∧ Y s (flip (support s) w) = Y s w ∧
    sig s (flip (support s) w) = -sig s w := by
  have x : X s (flip (support s) w) = -X s w :=
    negLin _ _ _ _ fun _ h => Finset.mem_insert_of_mem h
  have y : Y s (flip (support s) w) = Y s w := by
    apply fixedLin
    intro j hj
    simp only [support,Finset.mem_insert]
    rintro (rfl|h)
    · exact s.fresh hj
    · exact s.apart _ h hj
  refine ⟨x,y,?_⟩
  unfold sig
  rw [x,flipCoin (support s) w s.tie (Finset.mem_insert_self ..)]
  rcases lt_trichotomy (X s w) 0 with h|h|h
  · simp only [if_neg (show -X s w ≠ 0 by linarith),if_neg h.ne,if_pos (show 0 < -X s w by linarith),if_neg (not_lt.mpr h.le)];norm_num
  · simp [h]
  · simp only [if_neg (show -X s w ≠ 0 by linarith),if_neg h.ne',if_neg (show ¬0 < -X s w by linarith),if_pos h]

theorem pastFixed (s r : Signal A) (w : World A)
    (dis : ∀ i ∈ support r, i ∉ support s) :
    sig r (flip (support s) w) = sig r w := by
  have l : X r (flip (support s) w) = X r w :=
    fixedLin _ _ _ _ fun i hi => dis i (Finset.mem_insert_of_mem hi)
  unfold sig
  rw [l]
  simp [coin,flip,dis r.tie (Finset.mem_insert_self ..)]

variable [Fintype A]
theorem correlation (s : Signal A) (action : World A → ℝ)
    (fixed : ∀ w, action (flip (support s) w) = action w) :
    3*s.t ≤ 1280 * avg (fun w =>
        sig s w * (soft (Y s w + s.t*X s w) - action w)) := by
  have eq : avg (fun w => sig s w * (soft (Y s w + s.t*X s w) - action w)) =
      avg (fun w => delta s.t |X s w| (Y s w) / 20) := by
    apply pair (support s)
    intro w
    obtain ⟨x,y,z⟩ := opposite s w
    rw [x,y,z,fixed w]
    unfold soft delta
    rcases lt_trichotomy (X s w) 0 with h|h|h
    · have e : sig s w = -1 := by simp [sig,h.ne,not_lt.mpr h.le]
      rw [e,abs_of_neg h,mul_neg,sub_neg_eq_add,← sub_eq_add_neg]
      ring
    · simp [h]
    · have e : sig s w = 1 := by simp [sig,h.ne',h]
      rw [e,abs_of_pos h,mul_neg,← sub_eq_add_neg]
      ring
  rw [eq]
  apply binGain (fun _ => prob A) (fun w => |X s w|) (Y s) s.t
    (fun _ => (positive A).le) (fun _ => abs_nonneg _) s.low s.high
  · simp only [sq_abs]
    exact (second s.S s.a).trans s.unit
  · have ab : ∀ x : ℝ, |x|^4 = x^4 := fun x => by
      rw [show 4 = 2*2 by decide,pow_mul,pow_mul,sq_abs]
    simp only [ab]
    simpa only [s.unit,one_pow,mul_one] using fourth s.S s.a
  · simp only [sq_abs]
    have e := secondTest s.S s.a (fun w => (Y s w)^2) (by
      intro i hi w
      have l : Y s (flip {i} w) = Y s w := by
        apply fixedLin
        intro j hj
        simp only [Finset.mem_singleton]
        rintro rfl
        exact s.apart _ hi hj
      exact congrArg (fun x : ℝ => x^2) l)
    rw [s.unit,one_mul] at e
    exact e.le.trans ((second s.D s.b).le.trans s.rest)
end GD33
#print axioms GD33.softBox
#print axioms GD33.valid
#print axioms GD33.opposite
#print axioms GD33.pastFixed
#print axioms GD33.correlation
