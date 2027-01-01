import Information
namespace GD33
open scoped BigOperators
-- A deterministic width bound for a bracket search. The function may be nonmonotone.
theorem bracket (L τ left x right fl fx fr : ℝ) (h : left ≤ x) (u : x ≤ right)
    (a : 0 ≤ fl) (b : fr ≤ 0) (l : fl-fx ≤ L*(x-left)) (r : fx-fr ≤ L*(right-x))
    (pos : 0 ≤ L) (w : L*(right-left) ≤ τ) : |fx| ≤ τ := by
  exact abs_le.mpr ⟨by nlinarith,by nlinarith⟩

-- Restart line search, d the approximate initial directional gap.
theorem accepted (d H error old trial approx γ : ℝ)
    (start : d-old ≤ 2*error) (move : old-trial ≤ γ*H)
    (rounding : trial-approx ≤ 2*error)
    (accuracy : 4*error ≤ d/4) (step : γ*H ≤ d/4) :
    d/2 ≤ approx := by linarith

theorem progress (n : ℕ) (f : ℕ → ℝ) (d R : ℝ) (hd : 0 ≤ d)
    (step : ∀ j, j < n → 1 ≤ d*(f (j+1)-f j)) (cap : f n - f 0 ≤ R) :
    (n:ℝ) ≤ d*R := by
  have h : ∀ t : ℕ, t ≤ n → (t:ℝ) ≤ d*(f t - f 0) := by
    intro t
    induction t with
    | zero => simp
    | succ i ih =>
      intro x
      rw [Nat.cast_succ]
      linarith [ih (by omega), step i x]
  exact (h n le_rfl).trans (mul_le_mul_of_nonneg_left cap hd)

-- Conditional bit accounting. B includes the fixed constants. No machine semantics assumed.
theorem bitBudget (B T : ℕ) (calls width ops cost : ℕ → ℕ)
    (hT : T ≤ B)
    (hc : ∀ i, i < T → calls i ≤ B^12)
    (hw : ∀ i, i < T → width i ≤ B^8)
    (ho : ∀ i, i < T → ops i ≤ calls i * B^6)
    (hb : ∀ i, i < T → cost i ≤ ops i * (width i)^3) :
    ∑ i ∈ Finset.range T, cost i ≤ B^43 := by
  have p : ∀ i, i < T → cost i ≤ B^42 := by
    intro i h
    have a := (ho i h).trans (Nat.mul_le_mul_right _ (hc i h))
    have b := Nat.pow_le_pow_left (hw i h) 3
    refine (hb i h).trans ((Nat.mul_le_mul a b).trans_eq ?_)
    ring
  calc
    _ ≤ ∑ _i ∈ Finset.range T, B^42 := Finset.sum_le_sum fun i h => p i (Finset.mem_range.mp h)
    _ = T*B^42 := by simp
    _ ≤ B*B^42 := Nat.mul_le_mul_right _ hT
    _ = _ := by ring
end GD33
#print axioms GD33.bracket
#print axioms GD33.accepted
#print axioms GD33.progress
#print axioms GD33.bitBudget
