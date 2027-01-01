import Geometry
namespace GD33
open scoped BigOperators
variable {k T : ℕ}

theorem cutExists (p : ℕ → ℝ) (start : p 0 = 0) (mono : Monotone p) (last : p T = k)
    (b : Fin k) (i : Fin T) (r : ℕ) (hi : i.val ≤ r) (hr : r ≤ T) :
    ∃ c : Cut (pre b T T) (coeff p), c.tie = .inr i ∧
      c.S ⊆ slice b T i.val r ∧ en c.S (coeff p) = ramp (p r-b.val) - ramp (p i.val-b.val) := by
  have full : en (pre b T T) (coeff p) = 1 := by
    rw [prefixEnergy p start mono b T le_rfl,last]
    have z : (b.val:ℝ) + 1 ≤ k := by exact_mod_cast b.isLt
    exact min_eq_left (le_trans (by linarith : (1:ℝ) ≤ k-b.val) (le_max_right ..))
  have fresh : (Sum.inr i : Atom k T) ∉ pre b T T := by simp [memPre,cell]
  let S := slice b T i.val r
  have sub : S ⊆ pre b T T := Finset.sdiff_subset.trans (subsetPre b r T hr)
  have eq := sliceEnergy p start mono b i.val r hi hr
  by_cases h : 0 < en S (coeff p)
  · exact ⟨⟨S,sub,full,Or.inr h,.inr i,fresh⟩,rfl,Finset.Subset.refl _,eq⟩
  · have zero : en S (coeff p) = 0 := le_antisymm (le_of_not_gt h)
      (Finset.sum_nonneg fun _ _ => sq_nonneg _)
    refine ⟨⟨∅,Finset.empty_subset _,full,Or.inl rfl,.inr i,fresh⟩,rfl,Finset.empty_subset _,?_⟩
    change en ∅ (coeff p : Atom k T → ℝ) = _
    rw [← eq]
    exact (by simp [en] : en ∅ (coeff p : Atom k T → ℝ) = 0).trans zero.symm

theorem positions (b : Fin k) (l r : ℕ) (x : Atom k T)
    (h : x ∈ slice b T l r) : ∃ j : Fin T, l ≤ j.val ∧ j.val < r ∧ cell b j = x := by
  obtain ⟨a,d⟩ := Finset.mem_sdiff.mp h
  obtain ⟨j,u,e⟩ := (memPre _ _ _).mp a
  exact ⟨j,le_of_not_gt (fun m => d ((memPre _ _ _).mpr ⟨j,m,e⟩)),u,e⟩

-- p is the cumulative slot mass multiplied by k. Releases and issues are zero based.
-- The action table represents conditional mean actions, evaluated on the complete
-- stream but constrained to agree on observations available at decision i.
theorem scheduleLower (hk : 0 < k) (p : ℕ → ℝ) (start : p 0 = 0) (mono : Monotone p)
    (last : p T = k) (r : Fin T → ℕ) (bounds : ∀ i, i.val < r i ∧ r i ≤ T) :
    ∃ bin : Fin T → Fin k, ∀ act : Fin T → (Fin T → ℝ) → ℝ,
      (∀ i z, 0 ≤ act i z ∧ act i z ≤ 1) →
      (∀ i z u, (∀ j, r j ≤ i.val → z j = u j) → act i z = act i u) →
      ∃ (z : Fin T → ℝ) (e : Fin k → Bool), (∀ i, z i = 0 ∨ z i = 1) ∧
      3 * (∑ i, min 1 (Real.sqrt (p (r i)-p i.val))) ≤ 1280 * Real.sqrt 2 *
        ∑ i, (gain (z i) (bit (e (bin i))) - gain (z i) (act i z)) := by
  have pick : ∀ i : Fin T, ∃ b : Fin k, min 1 ((p (r i)-p i.val)/2) ≤
      ramp (p (r i)-b.val) - ramp (p i.val-b.val) := fun i =>
    chooseBin k hk _ _ (start ▸ mono (Nat.zero_le i.val)) (mono (bounds i).1.le)
      ((mono (bounds i).2).trans_eq last)
  choose bin big using pick
  choose c hc using fun i => cutExists p start mono last (bin i) i (r i)
    (bounds i).1.le (bounds i).2
  refine ⟨bin,?_⟩
  intro act legal causal
  let z := fun (w : World (Atom k T)) i => (1+sig (make (c i)) w)/2
  have dis : ∀ i j : Fin T, r j ≤ i.val → ∀ a ∈ insert (c j).tie (c j).S,
      a ∉ insert (c i).tie (c i).S := by
    intro i j seen a h1 h2
    rw [(hc j).1,Finset.mem_insert] at h1
    rw [(hc i).1,Finset.mem_insert] at h2
    rcases h1 with h|h
    · rcases h2 with g|g
      · have same : j = i := Sum.inr.inj (h.symm.trans g)
        subst j
        exact (not_le.mpr (bounds i).1) seen
      · obtain ⟨_,_,_,e⟩ := positions _ _ _ _ ((hc i).2.1 g)
        exact Sum.inl_ne_inr (e.trans h)
    · obtain ⟨u,_,l,e⟩ := positions _ _ _ _ ((hc j).2.1 h)
      rcases h2 with g|g
      · exact Sum.inl_ne_inr (e.trans g)
      · obtain ⟨v,q,_,f⟩ := positions _ _ _ _ ((hc i).2.1 g)
        have eq : u = v := congrArg Prod.snd (Sum.inl.inj (e.trans f.symm))
        subst v
        omega
  obtain ⟨w,e,ineq⟩ := intervalRegret (fun b => pre b T T) (coeff p) bin c
    (fun i => p (r i)-p i.val) (fun i j => r j ≤ i.val)
    (fun i => (big i).trans_eq (hc i).2.2.symm) dis (fun i w => act i (z w))
    (fun i w => legal i _) (fun i w v h => causal i _ _ fun j hj =>
      congrArg (fun x : ℝ => (1+x)/2) (h j hj))
  refine ⟨z w,e,?_,ineq⟩
  intro i
  dsimp only [z]
  rcases valid (make (c i)) w with g|g <;> rw [g] <;> norm_num
end GD33
#print axioms GD33.cutExists
#print axioms GD33.positions
#print axioms GD33.scheduleLower
