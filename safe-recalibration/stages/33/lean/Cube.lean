import Information
namespace GD33
open scoped BigOperators
variable {A : Type} [DecidableEq A]
abbrev World (A : Type) := A → Bool
noncomputable def coin (w : World A) (i : A) : ℝ := if w i then 1 else -1
noncomputable def flip (S : Finset A) (w : World A) : World A := fun i => if i ∈ S then !(w i) else w i
noncomputable def lin (S : Finset A) (a : A → ℝ) (w : World A) := ∑ i ∈ S, a i * coin w i
noncomputable def en (S : Finset A) (a : A → ℝ) := ∑ i ∈ S, (a i)^2

theorem flipCoin (S : Finset A) (w : World A) (i : A) (h : i ∈ S) :
    coin (flip S w) i = -coin w i := by cases e : w i <;> simp [coin,flip,h,e]

theorem fixedLin (S D : Finset A) (a : A → ℝ) (w : World A)
    (h : ∀ j ∈ S, j ∉ D) : lin S a (flip D w) = lin S a w := by
  exact Finset.sum_congr rfl fun i hi => by simp [coin,flip,h i hi]

theorem negLin (S D : Finset A) (a : A → ℝ) (w : World A)
    (h : ∀ j ∈ S, j ∈ D) : lin S a (flip D w) = -lin S a w := by
  unfold lin
  rw [← Finset.sum_neg_distrib]
  exact Finset.sum_congr rfl fun i hi => by rw [flipCoin D w i (h i hi),mul_neg]

variable [Fintype A]
noncomputable def prob (A : Type) [Fintype A] [DecidableEq A] : ℝ := (Fintype.card (World A) : ℝ)⁻¹
noncomputable def avg (f : World A → ℝ) := ∑ w, prob A * f w

theorem positive (A : Type) [DecidableEq A] [Fintype A] : 0 < prob A := by
  unfold prob
  exact inv_pos.mpr (by exact_mod_cast (Fintype.card_pos (α := World A)))

theorem norm (A : Type) [DecidableEq A] [Fintype A] :
    ∑ _w : World A, prob A = 1 := by
  have h : 0 < (Fintype.card (World A) : ℝ) := by exact_mod_cast (Fintype.card_pos (α := World A))
  rw [Finset.sum_const,Finset.card_univ,nsmul_eq_mul]
  exact mul_inv_cancel₀ h.ne'

theorem pair (S : Finset A) (f g : World A → ℝ)
    (eq : ∀ w, f w + f (flip S w) = 2*g w) : avg f = avg g := by
  have inv : Function.Involutive (flip S) := by
    intro w
    funext i
    by_cases h : i ∈ S <;> simp [flip,h]
  have e : (∑ w, prob A * f (flip S w)) = avg f :=
    Equiv.sum_comp (inv.toPerm _) (fun w => prob A * f w)
  have u : avg f + (∑ w, prob A * f (flip S w)) = 2 * avg g := by
    unfold avg
    rw [← Finset.sum_add_distrib,Finset.mul_sum]
    exact Finset.sum_congr rfl fun i _ => by rw [← mul_add,eq];ring
  linarith

theorem secondTest (S : Finset A) (a : A → ℝ) (g : World A → ℝ)
    (fixed : ∀ i ∈ S, ∀ w, g (flip {i} w) = g w) :
    avg (fun w => (lin S a w)^2*g w) = en S a * avg g := by
  induction S using Finset.induction_on with
  | empty => simp [avg,lin,en]
  | @insert i S h ih =>
    have e := ih (fun j hj => fixed j (Finset.mem_insert_of_mem hj))
    have same := fixed i (Finset.mem_insert_self ..)
    have u : avg (fun w => (lin (insert i S) a w)^2*g w) =
        avg (fun w => (lin S a w)^2*g w + (a i)^2*g w) := by
      apply pair {i}
      intro w
      have l := fixedLin S {i} a w (by intro j hj; simp; exact fun e => h (e ▸ hj))
      rw [same]
      simp only [lin,Finset.sum_insert h] at l ⊢
      rw [l,flipCoin _ _ _ (Finset.mem_singleton_self i)]
      cases c : w i <;> simp [coin,c] <;> ring
    rw [u]
    unfold en at *
    rw [Finset.sum_insert h,add_mul,← e]
    unfold avg
    rw [Finset.mul_sum,← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun i _ => by ring

theorem second (S : Finset A) (a : A → ℝ) :
    avg (fun w => (lin S a w)^2) = en S a := by
  have u := secondTest S a (fun _ => 1) (by intros; rfl)
  simpa only [avg,mul_one,norm A] using u

theorem fourth (S : Finset A) (a : A → ℝ) :
    avg (fun w => (lin S a w)^4) ≤ 3*(en S a)^2 := by
  induction S using Finset.induction_on with
  | empty => simp [avg,lin,en]
  | @insert i S h ih =>
    have e : avg (fun w => (lin (insert i S) a w)^4) =
        avg (fun w => (lin S a w)^4 + 6*(a i)^2*(lin S a w)^2 + (a i)^4) := by
      apply pair {i}
      intro w
      have l := fixedLin S {i} a w (by intro j hj; simp; exact fun e => h (e ▸ hj))
      simp only [lin,Finset.sum_insert h] at l ⊢
      rw [l,flipCoin _ _ _ (Finset.mem_singleton_self i)]
      cases c : w i <;> simp [coin,c] <;> ring
    have decomp : avg (fun w => (lin S a w)^4 + 6*(a i)^2*(lin S a w)^2 + (a i)^4) =
        avg (fun w => (lin S a w)^4) + 6*(a i)^2 * avg (fun w => (lin S a w)^2) +
        (a i)^4 * ∑ _w : World A, prob A := by
      unfold avg
      rw [Finset.mul_sum,Finset.mul_sum,← Finset.sum_add_distrib,← Finset.sum_add_distrib]
      exact Finset.sum_congr rfl fun w _ => by ring
    rw [e,decomp,norm,second]
    unfold en at *
    rw [Finset.sum_insert h]
    linarith [sq_nonneg ((a i)^2)]
end GD33
#print axioms GD33.flipCoin
#print axioms GD33.fixedLin
#print axioms GD33.negLin
#print axioms GD33.positive
#print axioms GD33.norm
#print axioms GD33.pair
#print axioms GD33.secondTest
#print axioms GD33.second
#print axioms GD33.fourth
