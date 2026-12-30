import Mathlib.Analysis.NormedSpace.HahnBanach.Separation
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Finite priors. Predictability means constancy on each history atom.
   A single potential combines the stopped second moment and the maximal inequality. -/
namespace GD31
open scoped BigOperators
variable {Ω : Type} [Fintype Ω]

def avg (p x : Ω → ℝ) := ∑ w, p w * x w

omit [Fintype Ω] in
def Known (R : Ω → Ω → Prop) (x : Ω → ℝ) := ∀ w v, R w v → x w = x v

-- Integral characterization, with test functions constant on every atom.
def Projection (p : Ω → ℝ) (R : Ω → Ω → Prop) (x y : Ω → ℝ) :=
  Known R y ∧ ∀ t, Known R t → avg p (fun w => t w * y w) = avg p (fun w => t w * x w)

def Centered (p : Ω → ℝ) (R : Ω → Ω → Prop) (D : Ω → ℝ) :=
  ∀ t, Known R t → avg p (fun w => t w * D w) = 0

theorem projectedInnovation (p : Ω → ℝ) (R S : Ω → Ω → Prop)
    (x y z keep : Ω → ℝ) (refines : ∀ a b, S a b → R a b)
    (hy : Projection p R x y) (hz : Projection p S x z) (hk : Known R keep) :
    Centered p R (fun w => keep w * (z w - y w)) := by
  intro t ht
  have hb : Known R (fun w => t w * keep w) := by
    intro w v h
    dsimp only
    rw [ht w v h,hk w v h]
  have hbs : Known S (fun w => t w * keep w) := fun a b h => hb a b (refines a b h)
  have hh := (hz.2 _ hbs).trans (hy.2 _ hb).symm
  unfold avg at hh ⊢
  simp only [mul_sub,← mul_assoc,Finset.sum_sub_distrib] at hh ⊢
  exact sub_eq_zero.mpr hh

theorem innovationKnown (p : Ω → ℝ) (R S : Ω → Ω → Prop)
    (x y z keep : Ω → ℝ) (refines : ∀ a b, S a b → R a b)
    (hy : Projection p R x y) (hz : Projection p S x z) (hk : Known R keep) :
    Known S (fun w => keep w * (z w - y w)) := by
  intro a b h
  dsimp only
  rw [hk a b (refines a b h),hz.1 a b h,hy.1 a b (refines a b h)]

def V (m x z : ℝ) := m^2 - 2*x*m + 2*x^2 - 2*z^2

theorem recordStep (m x d : ℝ) :
    (max m (x+d))^2 - 2*(x+d)*max m (x+d) ≤ m^2-2*(x+d)*m := by
  rcases le_total (x+d) m with h|h
  · rw [max_eq_left h]
  · rw [max_eq_right h]
    nlinarith [sq_nonneg (m-(x+d))]

theorem potentialStep (m x z b d h c : ℝ) (lz : 0 ≤ z) (uz : z ≤ h)
    (lb : b ≤ c) (lc : 0 ≤ c) :
    V (max m (x+d)) (x+d) (z-b+d) ≤ V m x z +
      (4*x-2*m-4*(z-b))*d + 4*h*c := by
  have k := mul_le_mul_of_nonneg_left lb lz
  have j := mul_le_mul_of_nonneg_right uz lc
  unfold V
  nlinarith only [recordStep m x d,k,j,sq_nonneg b]

theorem potentialLower (m x z h : ℝ) (lz : 0 ≤ z) (uz : z ≤ h) :
    m^2/2-2*h^2 ≤ V m x z := by
  unfold V
  nlinarith [sq_nonneg (m-2*x)]

theorem meanSquare (p f : Ω → ℝ) (hp : ∀ w, 0 ≤ p w) (hn : ∑ w, p w = 1) :
    (avg p f)^2 ≤ avg p (fun w => (f w)^2) := by
  let a := avg p f
  have h : ∑ w, (2*a*(p w*f w)-p w*a^2) ≤ ∑ w, p w*(f w)^2 := by
    apply Finset.sum_le_sum
    intro w _
    nlinarith only [mul_nonneg (hp w) (sq_nonneg (f w-a))]
  rw [Finset.sum_sub_distrib, ← Finset.mul_sum, ← Finset.sum_mul, hn] at h
  change 2*a*a-1*a^2 ≤ _ at h
  change a^2 ≤ _
  unfold avg
  linarith only [h]

-- Z is the frozen projected account, X is the cumulative stopped innovation,
-- M the running maximum, b the stopped drift and c a nonnegative upper charge.
theorem stoppedMax (p : Ω → ℝ) (hp : ∀ w, 0 ≤ p w) (hn : ∑ w, p w = 1)
    (R : ℕ → Ω → Ω → Prop) (X M Z b D c : ℕ → Ω → ℝ) (h : ℝ) (n : ℕ)
    (x0 : ∀ w, X 0 w = 0) (m0 : ∀ w, M 0 w = 0) (z0 : ∀ w, Z 0 w = h)
    (zbox : ∀ i w, 0 ≤ Z i w ∧ Z i w ≤ h)
    (bound : ∀ i w, b i w ≤ c i w ∧ 0 ≤ c i w)
    (adapted : ∀ i, Known (R i) (X i) ∧ Known (R i) (M i) ∧
      Known (R i) (Z i) ∧ Known (R i) (b i))
    (zero : ∀ i, Centered p (R i) (D i))
    (stepX : ∀ i w, X (i+1) w = X i w + D i w)
    (stepM : ∀ i w, M (i+1) w = max (M i w) (X (i+1) w))
    (stepZ : ∀ i w, Z (i+1) w = Z i w - b i w + D i w) :
    (avg p (M n))^2 ≤ 8*h*∑ i ∈ Finset.range n, avg p (c i) := by
  let L := fun i w => V (M i w) (X i w) (Z i w)
  have inv : ∀ t, avg p (L t) ≤ -2*h^2+4*h*∑ i ∈ Finset.range t, avg p (c i) := by
    intro t
    induction t with
    | zero =>
      simp [L,V,x0,m0,z0,avg,← Finset.sum_mul,hn]
    | succ t ih =>
      let k := fun w => 4*X t w-2*M t w-4*(Z t w-b t w)
      have hk : Known (R t) k := by
        intro w v e
        obtain ⟨a,bm,z,db⟩ := adapted t
        dsimp [k]
        rw [a w v e,bm w v e,z w v e,db w v e]
      have H : avg p (L (t+1)) ≤ avg p (L t) + avg p (fun w => k w * D t w) +
          4*h*avg p (c t) := by
        unfold avg
        rw [Finset.mul_sum,← Finset.sum_add_distrib,← Finset.sum_add_distrib]
        apply Finset.sum_le_sum
        intro w _
        have g := potentialStep (M t w) (X t w) (Z t w) (b t w) (D t w) h (c t w)
          (zbox t w).1 (zbox t w).2 (bound t w).1 (bound t w).2
        dsimp only [L,k]
        rw [stepM,stepX,stepZ]
        linarith only [mul_le_mul_of_nonneg_left g (hp w)]
      rw [zero t k hk] at H
      rw [Finset.sum_range_succ]
      linarith only [H,ih]
  have H : avg p (fun w => (M n w)^2)/2-2*h^2 ≤ avg p (L n) := by
    have e : 2*h^2 = ∑ w, p w*(2*h^2) := by rw [← Finset.sum_mul,hn,one_mul]
    unfold avg
    rw [e,Finset.sum_div,← Finset.sum_sub_distrib]
    apply Finset.sum_le_sum
    intro w _
    dsimp only [L]
    have g := potentialLower (M n w) (X n w) (Z n w) h (zbox n w).1 (zbox n w).2
    linarith only [mul_le_mul_of_nonneg_left g (hp w)]
  linarith only [meanSquare p (M n) hp hn,H,inv n]

-- Restrict a finite prior to its positive support before applying this lemma.
variable {H : Type} [DecidableEq H]
def mass (p : Ω → ℝ) (tag : Ω → H) (h : H) :=
  ∑ v, if tag v = h then p v else 0

noncomputable def conditional (p : Ω → ℝ) (tag : Ω → H) (x : Ω → ℝ) (w : Ω) :=
  (∑ v, if tag v = tag w then p v * x v else 0) / mass p tag (tag w)

theorem atomMass (p : Ω → ℝ) (tag : Ω → H) (hp : ∀ w, 0 < p w) (w : Ω) :
    0 < mass p tag (tag w) := by
  have s : p w ≤ mass p tag (tag w) := by
    unfold mass
    have l := Finset.single_le_sum (f := fun v => if tag v = tag w then p v else 0)
      (s := Finset.univ) (fun v _ => (show (0:ℝ) ≤ if tag v = tag w then p v else 0 by
        split <;> [exact (hp v).le; exact le_rfl])) (Finset.mem_univ w)
    simpa using l
  exact (hp w).trans_le s

theorem conditionalProjection (p : Ω → ℝ) (tag : Ω → H)
    (hp : ∀ w, 0 < p w) (x : Ω → ℝ) :
    Projection p (fun w v => tag w = tag v) x (conditional p tag x) := by
  constructor
  · intro w v hw
    unfold conditional
    rw [show tag w = tag v from hw]
  intro t ht
  unfold avg conditional
  simp only [Finset.sum_div,Finset.mul_sum]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro v _
  have swap : (∑ w, p w * (t w * ((if tag v = tag w then p v*x v else 0)/mass p tag (tag w)))) =
      (∑ w, if tag w = tag v then p w else 0) * (p v*(t v*x v)/mass p tag (tag v)) := by
    rw [Finset.sum_mul]
    apply Finset.sum_congr rfl
    intro w _
    by_cases h : tag w = tag v
    · rw [ht w v h, h]
      simp only [if_true]
      ring
    · simp [h,Ne.symm h]
  rw [swap]
  exact mul_div_cancel₀ _ (atomMass p tag hp v).ne'

-- Single coordinate of the posterior argument for a revealed test.
theorem posteriorContrast (p : Ω → ℝ) (R S : Ω → Ω → Prop)
    (x y z t a : Ω → ℝ) (hy : Projection p R x y) (hz : Projection p S x z)
    (ha : Projection p R t a) (ht : Known S t)
    (sgn : ∀ w, t w * (z w - y w) = |z w-y w|) :
    avg p (fun w => (t w-a w) * x w) = avg p (fun w => |z w-y w|) := by
  have eq : avg p (fun w => a w * x w) = avg p (fun w => t w * y w) := by
    rw [← hy.2 a ha.1]
    simpa only [mul_comm (y _)] using ha.2 y hy.1
  have hh : avg p (fun w => (t w-a w)*x w) =
      avg p (fun w => t w*x w) - avg p (fun w => a w*x w) := by
    simp only [avg, sub_mul,mul_sub,Finset.sum_sub_distrib]
  rw [hh,eq,← hz.2 t ht]
  unfold avg
  rw [← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro w _
  dsimp only
  rw [← sgn w]
  ring

omit [Fintype Ω] in
theorem stopKnown (R : Ω → Ω → Prop) (past : Ω → ℝ) (limit : ℝ)
    (hp : Known R past) :
    Known R (fun w => if past w < limit then (1:ℝ) else 0) := by
  intro w v h
  dsimp only
  rw [hp w v h]


-- Assemble the actual atom averages and derive adaptedness by induction.
-- The old state is indexed by i. Freeze after the final step to extend to ℕ.
theorem atomMax (p : Ω → ℝ) (hp : ∀ w, 0 < p w) (hn : ∑ w, p w = 1)
    (tag : ℕ → Ω → H) (refineTag : ∀ i w v, tag (i+1) w = tag (i+1) v → tag i w = tag i v)
    (X M Z b hidden past c : ℕ → Ω → ℝ) (h limit : ℝ) (n : ℕ)
    (x0 : ∀ w, X 0 w = 0) (m0 : ∀ w, M 0 w = 0) (z0 : ∀ w, Z 0 w = h)
    (zbox : ∀ i w, 0 ≤ Z i w ∧ Z i w ≤ h)
    (bound : ∀ i w, b i w ≤ c i w ∧ 0 ≤ c i w)
    (info : ∀ i, Known (fun w v => tag i w = tag i v) (past i) ∧
      Known (fun w v => tag i w = tag i v) (b i))
    (stepX : ∀ i w, X (i+1) w = X i w + (if past i w < limit then 1 else 0) *
      (conditional p (tag (i+1)) (hidden i) w - conditional p (tag i) (hidden i) w))
    (stepM : ∀ i w, M (i+1) w = max (M i w) (X (i+1) w))
    (stepZ : ∀ i w, Z (i+1) w = Z i w - b i w + (X (i+1) w - X i w)) :
    (avg p (M n))^2 ≤ 8*h*∑ i ∈ Finset.range n, avg p (c i) := by
  let R := fun i w v => tag i w = tag i v
  let keep := fun i w => if past i w < limit then (1:ℝ) else 0
  let D := fun i w => keep i w *
      (conditional p (tag (i+1)) (hidden i) w - conditional p (tag i) (hidden i) w)
  have hk : ∀ i, Known (R i) (keep i) := fun i => stopKnown _ _ _ (info i).1
  have hd : ∀ i, Known (R (i+1)) (D i) := fun i =>
    innovationKnown p (R i) (R (i+1)) (hidden i) _ _ (keep i) (refineTag i)
      (conditionalProjection p _ hp _) (conditionalProjection p _ hp _) (hk i)
  have hz : ∀ i, Centered p (R i) (D i) := fun i =>
    projectedInnovation p (R i) (R (i+1)) (hidden i) _ _ (keep i) (refineTag i)
      (conditionalProjection p _ hp _) (conditionalProjection p _ hp _) (hk i)
  have sx : ∀ i w, X (i+1) w = X i w + D i w := stepX
  have sz : ∀ i w, Z (i+1) w = Z i w - b i w + D i w := by
    intro i w
    rw [stepZ i w,sx i w,add_sub_cancel_left]
  have known : ∀ i, Known (R i) (X i) ∧ Known (R i) (M i) ∧ Known (R i) (Z i) := by
    intro i
    induction i with
    | zero =>
      unfold Known
      simp only [x0,m0,z0,implies_true,and_self]
    | succ i ih =>
      have xx : Known (R (i+1)) (X (i+1)) := by
        intro w v e
        rw [sx i w,sx i v,ih.1 w v (refineTag i w v e),hd i w v e]
      refine ⟨xx,?_,?_⟩
      · intro w v e
        rw [stepM i w,stepM i v,ih.2.1 w v (refineTag i w v e),xx w v e]
      · intro w v e
        have old := refineTag i w v e
        rw [sz i w,sz i v,ih.2.2 w v old,(info i).2 w v old,hd i w v e]
  exact stoppedMax p (fun w => (hp w).le) hn R X M Z b D c h n x0 m0 z0 zbox bound
    (fun i => ⟨(known i).1,(known i).2.1,(known i).2.2,(info i).2⟩) hz sx stepM sz

end GD31
#print axioms GD31.projectedInnovation
#print axioms GD31.innovationKnown
#print axioms GD31.recordStep
#print axioms GD31.potentialStep
#print axioms GD31.potentialLower
#print axioms GD31.meanSquare
#print axioms GD31.stoppedMax
#print axioms GD31.atomMass
#print axioms GD31.conditionalProjection
#print axioms GD31.posteriorContrast
#print axioms GD31.stopKnown
#print axioms GD31.atomMax
