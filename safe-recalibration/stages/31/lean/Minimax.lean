import Mathlib.Analysis.NormedSpace.HahnBanach.Separation
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

/- The loss includes the stream-specific target with its sign reversed.
   X is a compact feasible strategy space for a finite list of streams. -/
namespace GD31
open Set
open scoped BigOperators
variable {I X : Type} [Fintype I] [TopologicalSpace X] [CompactSpace X]

def upperImage (loss : X → I → ℝ) : Set (I → ℝ) :=
  {y | ∃ x, ∀ i, loss x i ≤ y i}

omit [Fintype I] in
theorem closedUpper (loss : X → I → ℝ) (hc : ∀ i, Continuous (fun x => loss x i)) :
    IsClosed (upperImage loss) := by
  let B : Set ((I → ℝ) × X) := ⋂ i, {p | loss p.2 i ≤ p.1 i}
  have hb : IsClosed B := isClosed_iInter fun i =>
    isClosed_le ((hc i).comp continuous_snd) ((continuous_apply i).comp continuous_fst)
  have he : upperImage loss = Prod.fst '' B := by
    ext y
    constructor
    · rintro ⟨x,h⟩
      exact ⟨(y,x),mem_iInter.mpr h,rfl⟩
    · rintro ⟨⟨v,x⟩,h,rfl⟩
      exact ⟨x,mem_iInter.mp h⟩
  rw [he]
  exact isClosedMap_fst_of_compactSpace _ hb

def Mixable (loss : X → I → ℝ) : Prop :=
  ∀ (x y : X) (a b : ℝ), 0 ≤ a → 0 ≤ b → a+b=1 →
    ∃ z, ∀ i, loss z i ≤ a*loss x i + b*loss y i

omit [Fintype I] [TopologicalSpace X] [CompactSpace X] in
theorem convexUpper (loss : X → I → ℝ) (hm : Mixable loss) :
    Convex ℝ (upperImage loss) := by
  rintro u ⟨x,hx⟩ v ⟨y,hy⟩ a b ha hb hab
  obtain ⟨z,hz⟩ := hm x y a b ha hb hab
  exact ⟨z,fun i => (hz i).trans (add_le_add (mul_le_mul_of_nonneg_left (hx i) ha)
    (mul_le_mul_of_nonneg_left (hy i) hb))⟩

omit [TopologicalSpace X] [CompactSpace X] in
theorem weightExtension [Nonempty X] (loss : X → I → ℝ)
    (bayes : ∀ p : I → ℝ, (∀ i, 0 ≤ p i) → ∑ i, p i = 1 →
      ∃ x, ∑ i, p i * loss x i ≤ 0)
    (w : I → ℝ) (hw : ∀ i, 0 ≤ w i) : ∃ x, ∑ i, w i * loss x i ≤ 0 := by
  classical
  let s := ∑ i, w i
  have hs : 0 ≤ s := Finset.sum_nonneg fun i _ => hw i
  rcases hs.eq_or_lt with h|h
  · have hw0 : ∀ i, w i = 0 := by
      intro i
      exact le_antisymm ((Finset.single_le_sum (f := w) (fun j _ => hw j)
        (Finset.mem_univ i)).trans h.ge) (hw i)
    exact ⟨Classical.arbitrary X,by simp [hw0]⟩
  · obtain ⟨x,hx⟩ := bayes (fun i => w i / s) (fun i => div_nonneg (hw i) hs)
      (by rw [← Finset.sum_div]; exact div_self h.ne')
    refine ⟨x,?_⟩
    simp only [div_mul_eq_mul_div, ← Finset.sum_div] at hx
    exact (div_le_iff₀ h).mp hx |>.trans (by simp)

theorem finiteMinimax [Nonempty X] (loss : X → I → ℝ)
    (hc : ∀ i, Continuous (fun x => loss x i)) (hm : Mixable loss)
    (bayes : ∀ p : I → ℝ, (∀ i, 0 ≤ p i) → ∑ i, p i = 1 →
      ∃ x, ∑ i, p i * loss x i ≤ 0) : ∃ x, ∀ i, loss x i ≤ 0 := by
  classical
  change (0 : I → ℝ) ∈ upperImage loss
  by_contra h
  obtain ⟨f,u,hu,hf⟩ := geometric_hahn_banach_point_closed
    (convexUpper loss hm) (closedUpper loss hc) h
  rw [map_zero] at hu
  let e : I → I → ℝ := fun i j => if i=j then 1 else 0
  have pos : ∀ i, 0 ≤ f (e i) := by
    intro i
    by_contra! neg
    let x := Classical.arbitrary X
    have hx := hf (loss x) ⟨x, fun _ => le_rfl⟩
    let t := (f (loss x)-u) / (-f (e i))
    have ht : 0 < t := div_pos (sub_pos.mpr hx) (neg_pos.mpr neg)
    have hy : loss x + t • e i ∈ upperImage loss := by
      refine ⟨x,fun j => ?_⟩
      change loss x j ≤ loss x j + t * (if i=j then (1:ℝ) else 0)
      exact le_add_of_nonneg_right (mul_nonneg ht.le (by split <;> simp))
    have k := hf _ hy
    rw [map_add,map_smul,smul_eq_mul] at k
    have ht' : t * (-f (e i)) = f (loss x)-u :=
      div_mul_cancel₀ _ (neg_pos.mpr neg).ne'
    linarith
  obtain ⟨x,hx⟩ := weightExtension loss bayes (fun i => f (e i)) pos
  have dec : (∑ i, loss x i • e i) = loss x := by
    ext j
    simp [Finset.sum_apply,e]
  have z := hf (loss x) ⟨x,fun _ => le_rfl⟩
  rw [← dec,map_sum] at z
  simp only [map_smul,smul_eq_mul] at z
  simp only [mul_comm (f _)] at hx
  exact (not_le.mpr (lt_trans hu z)) hx

-- Infinite families. Each finite problem can have its own strategy type.
theorem simultaneous {S Y : Type} [TopologicalSpace Y] [CompactSpace Y]
    (good : S → Set Y) (closed : ∀ i, IsClosed (good i))
    (A : Finset S → Type) [∀ u, TopologicalSpace (A u)] [∀ u, CompactSpace (A u)]
    [∀ u, Nonempty (A u)] (loss : ∀ u : Finset S, A u → (↥u → ℝ))
    (hc : ∀ (u : Finset S) (i : ↥u), Continuous (fun x => loss u x i))
    (hm : ∀ u, Mixable (loss u))
    (bayes : ∀ (u : Finset S) (p : ↥u → ℝ), (∀ i, 0 ≤ p i) → ∑ i, p i = 1 →
      ∃ x, ∑ i, p i * loss u x i ≤ 0)
    (extend : ∀ u x, (∀ i, loss u x i ≤ 0) → ∃ y, ∀ i ∈ u, y ∈ good i) :
    ∃ y, ∀ i, y ∈ good i := by
  classical
  have fi : ∀ u : Finset S, ((univ : Set Y) ∩ ⋂ i ∈ u, good i).Nonempty := by
    intro u
    obtain ⟨x,hx⟩ := finiteMinimax (loss u) (hc u) (hm u) (bayes u)
    obtain ⟨y,hy⟩ := extend u x hx
    exact ⟨y,mem_univ _,mem_iInter.mpr fun i => mem_iInter.mpr (hy i)⟩
  obtain ⟨y,_,hy⟩ := isCompact_univ.inter_iInter_nonempty good closed fi
  exact ⟨y,mem_iInter.mp hy⟩
end GD31
#print axioms GD31.closedUpper
#print axioms GD31.convexUpper
#print axioms GD31.weightExtension
#print axioms GD31.finiteMinimax
#print axioms GD31.simultaneous
