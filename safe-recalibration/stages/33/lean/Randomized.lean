import Schedule
namespace GD33
open scoped BigOperators
variable {T k : ℕ} {Ω : Type} [Fintype Ω]

theorem seedMean (p : Ω → ℝ) (hp : ∀ a, 0 ≤ p a) (hn : ∑ a, p a = 1)
    (f : Ω → ℝ) (hf : ∀ a, 0 ≤ f a ∧ f a ≤ 1) :
    0 ≤ ∑ a, p a*f a ∧ ∑ a, p a*f a ≤ 1 := by
  refine ⟨Finset.sum_nonneg fun a _ => mul_nonneg (hp a) (hf a).1,?_⟩
  exact (Finset.sum_le_sum (s := Finset.univ) fun a _ =>
    mul_le_of_le_one_right (hp a) (hf a).2).trans_eq hn

theorem meanGain (p : Ω → ℝ) (hn : ∑ a, p a = 1)
    (f : Ω → ℝ) (hf : ∀ a, 0 ≤ f a ∧ f a ≤ 1)
    (hm : 0 ≤ ∑ a, p a*f a ∧ ∑ a, p a*f a ≤ 1)
    (z x : ℝ) (hz : z = 0 ∨ z = 1) :
    (∑ a, p a*(gain z x-gain z (f a))) = gain z x-gain z (∑ a, p a*f a) := by
  have lin : ∀ v, 0 ≤ v ∧ v ≤ 1 → gain z v = (2*z-1)*v := by
    intro v hv
    have b : 2*z-1 = 1 ∨ 2*z-1 = -1 := by rcases hz with g|g <;> rw [g] <;> norm_num
    simpa only [show (1+(2*z-1))/2 = z by ring] using linear _ v b hv
  rw [lin _ hm,Finset.mul_sum]
  conv_rhs => lhs; rw [← one_mul (gain z x),← hn,Finset.sum_mul]
  rw [← Finset.sum_sub_distrib]
  exact Finset.sum_congr rfl fun a _ => by rw [lin _ (hf a)];ring

-- The same advice works for every seed distribution on the finite seed type.
theorem randomizedLower (hk : 0 < k) (p : ℕ → ℝ) (start : p 0 = 0) (mono : Monotone p)
    (last : p T = k) (r : Fin T → ℕ) (bounds : ∀ i, i.val < r i ∧ r i ≤ T) :
    ∃ bin : Fin T → Fin k, ∀ (q : Ω → ℝ), (∀ a, 0 ≤ q a) → (∑ a, q a) = 1 →
    ∀ act : Ω → Fin T → (Fin T → ℝ) → ℝ,
      (∀ a i z, 0 ≤ act a i z ∧ act a i z ≤ 1) →
      (∀ a i z u, (∀ j, r j ≤ i.val → z j = u j) → act a i z = act a i u) →
      ∃ (z : Fin T → ℝ) (e : Fin k → Bool), (∀ i, z i = 0 ∨ z i = 1) ∧
      3 * (∑ i, min 1 (Real.sqrt (p (r i)-p i.val))) ≤ 1280 * Real.sqrt 2 *
        ∑ a, q a * ∑ i, (gain (z i) (bit (e (bin i))) - gain (z i) (act a i z)) := by
  obtain ⟨bin,h⟩ := scheduleLower hk p start mono last r bounds
  refine ⟨bin,?_⟩
  intro q hq hn act legal causal
  have ok := fun i z => seedMean q hq hn (fun a => act a i z) (fun a => legal a i z)
  obtain ⟨z,e,hz,u⟩ := h (fun i z => ∑ a, q a * act a i z) ok
    (fun i z v eq => Finset.sum_congr rfl fun a _ => by rw [causal a i z v eq])
  refine ⟨z,e,hz,?_⟩
  simp only [Finset.mul_sum]
  rw [Finset.sum_comm]
  simp only [Finset.mul_sum] at u
  refine u.trans_eq ?_
  apply Finset.sum_congr rfl
  intro i _
  rw [← Finset.mul_sum,meanGain q hn (fun a => act a i z) (fun a => legal a i z) (ok i z) _ _ (hz i)]
end GD33
#print axioms GD33.seedMean
#print axioms GD33.meanGain
#print axioms GD33.randomizedLower
