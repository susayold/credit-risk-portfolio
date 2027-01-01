import Signal
namespace GD33
open scoped BigOperators

variable {I B : Type} [Fintype I] [Fintype B] [DecidableEq B]
noncomputable def bit (b : Bool) : ℝ := if b then 1 else 0

theorem regroup (bin : I → B) (v : I → ℝ) (p : B → ℝ) :
    (∑ i, v i*p (bin i)) = ∑ b, (∑ i, if b = bin i then v i else (0:ℝ)) * p b := by
  simp only [Finset.sum_mul]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro i _
  simp

theorem vertex (bin : I → B) (v : I → ℝ) (p : B → ℝ)
    (hp : ∀ b, 0 ≤ p b ∧ p b ≤ 1) :
    ∃ e : B → Bool, (∑ i, v i*p (bin i)) ≤ ∑ i, v i*bit (e (bin i)) := by
  let c := fun b => ∑ i, if b = bin i then v i else (0:ℝ)
  let e := fun b => decide (0 ≤ c b)
  refine ⟨e,?_⟩
  rw [regroup bin v p,regroup bin v (fun b => bit (e b))]
  apply Finset.sum_le_sum
  intro b _
  change c b*p b ≤ c b*bit (e b)
  by_cases h : 0 ≤ c b
  · simpa [e,bit,h] using (mul_le_mul_of_nonneg_left (hp b).2 h)
  · simpa [e,bit,h] using (mul_nonpos_of_nonpos_of_nonneg (le_of_not_ge h) (hp b).1)

noncomputable def gain (z a : ℝ) := |z|-|z-a|
theorem linear (s a : ℝ) (hs : s = 1 ∨ s = -1) (ha : 0 ≤ a ∧ a ≤ 1) :
    gain ((1+s)/2) a = s*a := by
  unfold gain
  rcases hs with h|h <;> rw [h] <;> norm_num
  · rw [abs_of_nonneg (by linarith : 0 ≤ 1-a)]
    ring
  · exact ha.1

variable {A : Type} [DecidableEq A] [Fintype A]

-- The action may be the seed-averaged play of a randomized policy.
-- The sign-cube witness and expert are selected AFTER taking this expectation.
theorem cubeRegret (s : I → Signal A) (bin : I → B)
    (shared : B → World A → ℝ) (seen : I → I → Prop)
    (disjoint : ∀ i j, seen i j → ∀ r ∈ support (s j), r ∉ support (s i))
    (common : ∀ i w, shared (bin i) w = Y (s i) w + (s i).t * X (s i) w)
    (action : I → World A → ℝ)
    (legal : ∀ i w, 0 ≤ action i w ∧ action i w ≤ 1)
    (causal : ∀ i w v, (∀ j, seen i j → sig (s j) w = sig (s j) v) →
      action i w = action i v) :
    ∃ (w : World A) (e : B → Bool),
      3 * (∑ i, (s i).t) ≤ 1280 * ∑ i,
        (gain ((1+sig (s i) w)/2) (bit (e (bin i))) -
         gain ((1+sig (s i) w)/2) (action i w)) := by
  let L := fun i w => sig (s i) w * (soft (shared (bin i) w) - action i w)
  have h : ∀ i, 3*(s i).t ≤ 1280 * avg (L i) := by
    intro i
    simp only [L,common]
    exact correlation (s i) (action i) (fun w => causal i _ _ fun j hj =>
      pastFixed (s i) (s j) w (disjoint i j hj))
  have a : 3 * (∑ i, (s i).t) ≤ avg (fun w => 1280*∑ i, L i w) := by
    rw [Finset.mul_sum]
    refine (Finset.sum_le_sum (s := Finset.univ) (fun i _ => h i)).trans_eq ?_
    unfold avg
    simp only [Finset.mul_sum]
    rw [Finset.sum_comm]
    exact Finset.sum_congr rfl fun w _ => Finset.sum_congr rfl fun i _ => by ring
  obtain ⟨w,hw⟩ := GD32.extractStream (fun _ => prob A) _ _ (fun _ => positive A) (norm A) a
  obtain ⟨e,he⟩ := vertex bin (fun i => sig (s i) w) (fun b => soft (shared b w))
    (fun _ => softBox _)
  refine ⟨w,e,hw.trans ?_⟩
  apply mul_le_mul_of_nonneg_left _ (by norm_num)
  have v : ∀ i, 0 ≤ bit (e (bin i)) ∧ bit (e (bin i)) ≤ 1 := by
    intro i
    unfold bit
    split <;> norm_num
  simp only [L,linear _ _ (valid _ _) (v _),linear _ _ (valid _ _) (legal _ _),
    mul_sub,Finset.sum_sub_distrib]
  exact sub_le_sub he le_rfl
end GD33
#print axioms GD33.regroup
#print axioms GD33.vertex
#print axioms GD33.linear
#print axioms GD33.cubeRegret
