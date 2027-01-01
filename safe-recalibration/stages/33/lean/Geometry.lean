import Intervals
namespace GD33
open scoped BigOperators
noncomputable def ramp (x : ℝ) := min 1 (max 0 x)

-- Find a bin by induction on the number of unit cells.
theorem chooseBin (k : ℕ) (hk : 0 < k) (x y : ℝ) (hx : 0 ≤ x)
    (hxy : x ≤ y) (hy : y ≤ k) :
    ∃ b : Fin k, min 1 ((y-x)/2) ≤ ramp (y-b.val) - ramp (x-b.val) := by
  induction k generalizing x y with
  | zero => omega
  | succ n ih =>
    rw [Nat.cast_succ] at hy
    by_cases l : y ≤ 1
    · refine ⟨⟨0,Nat.succ_pos _⟩,?_⟩
      simp only [Nat.cast_zero,sub_zero,ramp,max_eq_right hx,
        max_eq_right (hx.trans hxy),min_eq_right l,min_eq_right (hxy.trans l)]
      exact (min_le_right ..).trans (by linarith)
    have hn : 0 < n := by
      by_contra! e
      have : (n:ℝ) ≤ 0 := by exact_mod_cast e
      linarith
    by_cases r : 1 ≤ x
    · obtain ⟨b,h⟩ := ih hn (x-1) (y-1) (by linarith) (by linarith) (by linarith)
      refine ⟨b.succ,?_⟩
      rw [Fin.val_succ,Nat.cast_succ,add_comm,← sub_sub,← sub_sub]
      rwa [sub_sub_sub_cancel_right] at h
    by_cases h : (y-x)/2 ≤ 1-x
    · refine ⟨⟨0,Nat.succ_pos _⟩,?_⟩
      simp only [Nat.cast_zero,sub_zero,ramp,max_eq_right hx,
        max_eq_right (hx.trans hxy),min_eq_left (le_of_not_ge l),min_eq_right (le_of_not_ge r)]
      exact (min_le_right ..).trans h
    · refine ⟨⟨1,by omega⟩,?_⟩
      simp only [Nat.cast_one,ramp,max_eq_left (by linarith : x-1 ≤ 0),
        max_eq_right (by linarith : 0 ≤ y-1),min_eq_right (by norm_num : (0:ℝ) ≤ 1),sub_zero]
      exact min_le_min le_rfl (by linarith)

abbrev Atom (k T : ℕ) := (Fin k × Fin T) ⊕ Fin T
variable {k T : ℕ}
def cell (b : Fin k) (i : Fin T) : Atom k T := .inl (b,i)
def pre (b : Fin k) (T n : ℕ) : Finset (Atom k T) :=
  ((Finset.univ : Finset (Fin T)).filter fun i => i.val < n).image (cell b)
noncomputable def coeff (p : ℕ → ℝ) : Atom k T → ℝ
 | .inl (b,i) => Real.sqrt (ramp (p (i.val+1)-b.val) - ramp (p i.val-b.val))
 | .inr _ => 0

theorem memPre (b : Fin k) (n : ℕ) (x : Atom k T) :
    x ∈ pre b T n ↔ ∃ i : Fin T, i.val < n ∧ cell b i = x := by
  simp [pre]

theorem prefixEnergy (p : ℕ → ℝ) (start : p 0 = 0) (mono : Monotone p)
    (b : Fin k) (n : ℕ) (hn : n ≤ T) :
    en (pre b T n) (coeff p) = ramp (p n-b.val) := by
  induction n with
  | zero =>
    have empty : pre b T 0 = ∅ := by ext x; simp [memPre]
    simp [empty,en,ramp,start]
  | succ n ih =>
    let i : Fin T := ⟨n,hn⟩
    have e : pre b T (n+1) = insert (cell b i) (pre b T n) := by
      ext x
      rw [Finset.mem_insert,memPre,memPre]
      constructor
      · rintro ⟨j,hj,rfl⟩
        rcases lt_or_eq_of_le (Nat.le_of_lt_succ hj) with l|l
        · exact Or.inr ⟨j,l,rfl⟩
        · exact Or.inl (congrArg (cell b) (Fin.ext l))
      · rintro (rfl|⟨j,hj,rfl⟩)
        · exact ⟨i,Nat.lt_succ_self _,rfl⟩
        · exact ⟨j,by omega,rfl⟩
    have fresh : cell b i ∉ pre b T n := by
      simp [memPre,cell,i]
    have mon : ramp (p n-b.val) ≤ ramp (p (n+1)-b.val) :=
      min_le_min le_rfl (max_le_max le_rfl (sub_le_sub (mono (Nat.le_succ n)) le_rfl))
    have h := ih (by omega)
    unfold en at *
    rw [e,Finset.sum_insert fresh,h]
    change Real.sqrt (ramp (p (n+1)-b.val) - ramp (p n-b.val)) ^ 2 + _ = _
    rw [Real.sq_sqrt (sub_nonneg.mpr mon),sub_add_cancel]

def slice (b : Fin k) (T l r : ℕ) := pre b T r \ pre b T l

theorem subsetPre (b : Fin k) (l r : ℕ) (h : l ≤ r) : pre b T l ⊆ pre b T r := by
  intro x hx
  obtain ⟨j,hj,e⟩ := (memPre _ _ _).mp hx
  exact (memPre _ _ _).mpr ⟨j,hj.trans_le h,e⟩

theorem sliceEnergy (p : ℕ → ℝ) (start : p 0 = 0) (mono : Monotone p)
    (b : Fin k) (l r : ℕ) (lr : l ≤ r) (rt : r ≤ T) :
    en (slice b T l r) (coeff p) = ramp (p r-b.val) - ramp (p l-b.val) := by
  rw [← prefixEnergy p start mono b r rt,← prefixEnergy p start mono b l (lr.trans rt)]
  exact eq_sub_of_add_eq (Finset.sum_sdiff (subsetPre b l r lr))
end GD33
#print axioms GD33.chooseBin
#print axioms GD33.memPre
#print axioms GD33.prefixEnergy
#print axioms GD33.subsetPre
#print axioms GD33.sliceEnergy
