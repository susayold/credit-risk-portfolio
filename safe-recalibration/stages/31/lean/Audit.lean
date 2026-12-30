import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/- GD30. Real inequalities for the local steps. Names refer to the concise manuscript.
   Each hypothesis is explicit. No assertion of a formal minimax theorem. -/
namespace GD30
set_option maxHeartbeats 800000

def acc (f : ℕ → ℝ) : ℕ → ℝ
  | 0 => 0
  | n+1 => acc f n + f n

-- L7. u,v measure distances from the anchor on the same side.
theorem sameSide (u v a : ℝ) (hu : 0 ≤ u) (hv : 0 ≤ v) (ha : 0 < a) :
    v^2/(a+v) - u^2/(a+u) - (1-a^2/(a+u)^2)*(v-u)
    = a^2*(v-u)^2/((a+u)^2*(a+v)) := by
  field_simp
  ring

theorem sameBound (u v a d : ℝ) (hu : 0 ≤ u) (hv : 0 ≤ v) (ha : 0 < a) :
    a^2*d^2/((a+u)^2*(a+v)) ≤ 2*d^2/(2*a+u+v) := by
  apply (div_le_div_iff (by positivity) (by positivity)).2
  have h : 0 ≤ (3*a^2*u+a^2*v+4*a*u*v+2*a*u^2+2*u^2*v)*d^2 := by positivity
  linarith only [h]

-- Across the anchor both the derivative and curvature estimates are available.
theorem crossingBound (d a r : ℝ) (ha : 0 < a) (hd : 0 ≤ d)
    (h₁ : a*r ≤ d^2) (h₂ : r ≤ 2*d) : r ≤ 4*d^2/(2*a+d) := by
  apply (le_div_iff₀ (by positivity)).2
  nlinarith [mul_le_mul_of_nonneg_right h₂ hd]

-- Independent parity argument. x,y are the old and new root, z is the step root.
-- r ≤ 4z and r*x ≤ 4z². Use a rational 1+sqrt(2) majorant 29/12.
theorem parityStep (x y z r : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) (hz : 0 ≤ z)
    (he : y^2=x^2+z^2) (h₁ : r ≤ 4*z) (h₂ : r*x ≤ 4*z^2) :
    3*r ≤ 29*(y-x) := by
  by_cases h : x ≤ z
  · have h3 : (29*x+12*z)^2 ≤ (29*y)^2 := by
      nlinarith [mul_le_mul_of_nonneg_right h hz]
    nlinarith
  · have h3 : 12*y ≤ 17*x := by nlinarith
    have hs : 0 < y+x := by linarith
    apply le_of_mul_le_mul_right _ hs
    by_cases hr : 0 ≤ r
    · nlinarith [mul_le_mul_of_nonneg_left h3 hr]
    · have : x ≤ y := by nlinarith
      exact mul_le_mul_of_nonneg_right (by linarith) (le_of_lt hs)

theorem parityCombine (a b c : ℝ) (hc : 0 ≤ c) (he : c^2 = a^2+b^2) :
    29*(a+b) ≤ 42*c := by
  have h : (29*(a+b))^2 ≤ (42*c)^2 := by nlinarith [sq_nonneg (a-b)]
  nlinarith

-- L9. Prefix indices are zero-based. U n is the post-update state after n slots.
theorem abel (p U : ℕ → ℝ) (n : ℕ) :
    acc (fun i => p i*(U (i+1)-U i)) n =
      p n*U n - p 0*U 0 - acc (fun i => U (i+1)*(p (i+1)-p i)) n := by
  induction n with
  | zero => simp [acc]
  | succ n ih => rw [acc,acc,ih]; ring

theorem discard (b p z u : ℝ) (lo : 0 ≤ b) (hi : b ≤ 1)
    (upper : u < z → p=1) (lower : z < u → p=0) :
    (b-p)*z ≤ (b-p)*u := by
  rcases lt_trichotomy z u with h|h|h
  · rw [lower h]; nlinarith
  · rw [h]
  · rw [upper h]; nlinarith

theorem quadCharge (p q t : ℝ) :
    t*p*(q-p) = t*(q^2-p^2)/2 - t*(q-p)^2/2 := by ring

theorem tailPenalty (u c : ℝ) : c*u-u^2/2 ≤ c^2/2 := by
  nlinarith [sq_nonneg (c-u)]

-- T2. Exact square expansion up to any finite index (also a realized stop).
theorem stoppedSquare (Z β D : ℕ → ℝ)
    (step : ∀ i, Z (i+1) = Z i - β i + D i) (n : ℕ) :
    acc (fun i => (D i)^2) n = (Z n)^2 - (Z 0)^2 +
    acc (fun i => 2*Z i*β i - (β i)^2 - 2*(Z i-β i)*D i) n := by
  induction n with
  | zero => simp [acc]
  | succ n ih => rw [acc,acc,ih,step n]; ring

theorem stoppedCover (h Z e a mart tail : ℝ) (hz : 0 ≤ Z)
    (paid : tail ≤ a) :
    h-Z-(e+a)+mart+tail ≤ h+|e|+mart := by
  linarith [neg_le_abs e]

-- Lower-bound loss at a strict clip. x includes the centered innovation.
theorem clipLoss (x R A : ℝ) (hr : 0 ≤ R) (h : 2*(x+R) ≤ A) :
    (x+R-A)^2 ≤ (x-A)^2-A*R := by
  nlinarith [mul_le_mul_of_nonneg_right h hr]

theorem overflowLoss (x cap A : ℝ) (h : A ≤ cap) (hx : cap ≤ x) :
    (cap-A)^2 ≤ (x-A)^2 := by nlinarith

-- T10. a = B * xi. Multiplying the normalized result by B^2 recovers the change.
theorem tangentIdentity (a z d : ℝ) (ha : 0 < a) (hd : d < a) :
    1/(a-d)+(z-d)/(a-d)^2-1/a-z/a^2-2*z*d/a^3 =
    -(d^2*(a^2-3*a*z+2*d*z))/(a^3*(a-d)^2) := by
  have h : 0 < a-d := by linarith
  field_simp
  ring

theorem tangentSign (a z d : ℝ) (ha : 0 < a) (hz : 0 ≤ z)
    (hs : 12*z ≤ a) (hl : -a ≤ 4*d) (hu : 4*d ≤ a) :
    1/(a-d)+(z-d)/(a-d)^2-1/a-z/a^2 ≤ 2*z*d/a^3 := by
  have hd : d < a := by linarith
  apply sub_nonpos.mp
  rw [tangentIdentity a z d ha hd]
  have h : 0 ≤ a^2-3*a*z+2*d*z := by
    nlinarith [mul_le_mul_of_nonneg_right hl hz, mul_le_mul_of_nonneg_right hs ha.le]
  exact div_nonpos_of_nonpos_of_nonneg (neg_nonpos.mpr (by positivity)) (by positivity)

theorem priceError (r x t : ℝ) (ht : 0 < t) :
    6*r*x ≤ t*x^2/4+36*r^2/t := by
  apply (mul_le_mul_iff_of_pos_right ht).mp
  rw [add_mul, div_mul_cancel₀ _ ht.ne']
  nlinarith [sq_nonneg (t*x-12*r)]

-- T13. Mesh granularity, progress of the pair transfer, and certificate slack.
theorem meshUnit (M K t N gap : ℝ) (hk : 1 ≤ K) (hn : 1 ≤ N)
    (hm : 512*K*(N+1)^3 < M) (ht : t ≤ 10*(N+1))
    (hg : 1 ≤ (N+1)*gap) : 4*K*t < M*gap := by
  have hn' : 0 < N+1 := by linarith
  have hM : 0 ≤ M := le_trans (by positivity) hm.le
  have hc : 40*(N+1)^2 < 512*(N+1)^3 := by
    nlinarith [mul_pos hn' (sq_pos_of_pos hn')]
  apply (mul_lt_mul_iff_of_pos_right hn').mp
  nlinarith [mul_lt_mul_of_pos_left hc (show 0 < K by linarith),
    mul_le_mul_of_nonneg_left ht (show 0 ≤ 4*K*(N+1) by positivity),
    mul_le_mul_of_nonneg_left hg hM]

theorem pairProgress (b g c : ℝ) (hb : 0 ≤ b) (hg : 4*c*b ≤ g) :
    3*b*g/4 ≤ b*g-c*b^2 := by
  nlinarith [mul_le_mul_of_nonneg_left hg hb]

theorem certUpper (G root F gap : ℝ) (h : 1 ≤ root) (hg : root ≤ G)
    (hf : F ≤ G+root/4+1/512) (hd : gap ≤ (root+1)/4) :
    3/2*(F+gap+1/64) ≤ 3*G := by linarith

theorem lineAscent (g err a : ℝ) (he : 12*err ≤ g) (ha : 0 ≤ a) :
    a*g/3 ≤ a*(g/2-2*err) := by nlinarith [mul_le_mul_of_nonneg_left he ha]


-- L7. Arbitrary finite unsaturated prefix, with parity clocks A and B.
-- The per-step premise is the Taylor payment using parityStep.
theorem telescope (P A B g : ℕ → ℝ) (n : ℕ)
    (init : P 0 = 0) (a₀ : A 0 = 0) (b₀ : B 0 = 0)
    (pay : ∀ i, i < n → 3*(P (i+1)-P i-g i)
      ≤ 29*(A (i+1)+B (i+1)-(A i+B i))) :
    3*(P n - acc g n) ≤ 29*(A n+B n) := by
  induction n with
  | zero => simp [acc,init,a₀,b₀]
  | succ n ih =>
    have prev := ih (fun i h => pay i (Nat.lt_succ_of_lt h))
    rw [acc]
    linarith only [prev,pay n (Nat.lt_succ_self n)]

theorem unsaturated (P A B g : ℕ → ℝ) (n : ℕ) (q seed dist : ℝ)
    (init : P 0 = 0) (a₀ : A 0 = 0) (b₀ : B 0 = 0)
    (pay : ∀ i, i < n → 3*(P (i+1)-P i-g i)
      ≤ 29*(A (i+1)+B (i+1)-(A i+B i)))
    (hq : 0 ≤ q) (energy : q^2=(A n)^2+(B n)^2)
    (endpoint : dist ≤ P n+2*(seed+q)) :
    dist ≤ acc g n + 16*q + 2*seed := by
  linarith only [endpoint, telescope P A B g n init a₀ b₀ pay,
    parityCombine (A n) (B n) q hq energy]

theorem saturated (before cross next dist : ℝ) (a : -14 ≤ before)
    (b : -2 ≤ cross) (c : -2 ≤ next) (d : dist ≤ 2) :
    dist ≤ before+cross+next+20 := by linarith

-- L9. Discard comparison summed over any finite horizon, including both faces.
theorem discardSum (b p z U : ℕ → ℝ) (n : ℕ)
    (lo : ∀ i, 0 ≤ b i) (hi : ∀ i, b i ≤ 1)
    (up : ∀ i, U (i+1)-U i < z i → p i=1)
    (dn : ∀ i, z i < U (i+1)-U i → p i=0) :
    acc (fun i => (b i-p i)*z i) n ≤
    acc (fun i => b i*(U (i+1)-U i)) n - acc (fun i => p i*(U (i+1)-U i)) n := by
  induction n with
  | zero => simp [acc]
  | succ n ih =>
    rw [acc,acc,acc]
    linarith only [ih,discard (b n) (p n) (z n) (U (n+1)-U n)
       (lo n) (hi n) (up n) (dn n)]

theorem prefixState (U : ℕ → ℝ) (v n : ℕ) :
    acc (fun i => (if i < v then (1:ℝ) else 0)*(U (i+1)-U i)) n =
    U (min n v)-U 0 := by
  induction n with
  | zero => simp [acc]
  | succ n ih =>
    rw [acc,ih]
    by_cases h : n < v
    · rw [if_pos h,min_eq_left h.le,min_eq_left (Nat.succ_le_of_lt h)]
      ring
    · have hv : v ≤ n := Nat.le_of_not_gt h
      rw [if_neg h,min_eq_right hv,min_eq_right (Nat.le.step hv)]
      ring

theorem releasedBound (p z U : ℕ → ℝ) (v n : ℕ) (L : ℝ)
    (init : U 0 = 0) (boundary : U (min n v)-p n*U n ≤ L)
    (up : ∀ i, U (i+1)-U i < z i → p i=1)
    (dn : ∀ i, z i < U (i+1)-U i → p i=0) :
    acc (fun i => ((if i < v then (1:ℝ) else 0)-p i)*z i) n ≤
    L + acc (fun i => U (i+1)*(p (i+1)-p i)) n := by
  have h := discardSum (fun i => if i < v then (1:ℝ) else 0) p z U n
    (by intro i; by_cases h : i < v <;> simp [h]) (by intro i; by_cases h : i < v <;> simp [h]) up dn
  rw [prefixState,abel,init] at h
  linarith only [h,boundary]

-- T2. Expand the forecast ledger at any index, including a realized stopped prefix.
theorem forecast (Z c err overflow D : ℕ → ℝ) (n : ℕ)
    (recZ : ∀ i, Z (i+1)=Z i-(c i-1+err i+overflow i)+D i) :
    acc (fun i => c i-1) n = Z 0-Z n-(acc err n+acc overflow n)+acc D n := by
  induction n with
  | zero => simp [acc]
  | succ i ih => rw [acc,acc,acc,acc,ih,recZ i]; ring

-- T10. The positive and negative gain cases of the price conversion.
theorem nonnegativeGain (gainDiff feeDiff μ ε : ℝ)
    (h : gainDiff ≤ μ) (hf : 0 ≤ feeDiff) (he : 0 ≤ ε) :
    gainDiff+μ*(0-1) ≤ ε*feeDiff := by nlinarith

theorem negativeGain (μ fee ε : ℝ) (h : fee ≤ 2+ε) (hp : 0 ≤ μ) :
    -μ+μ*(fee-1) ≤ ε*μ := by nlinarith

-- T13. Root bracket from the exact squared tests, including the equality case.
theorem rootBracket (r a δ : ℝ) (hr : 0 ≤ r) (ha : 0 ≤ a)
    (lo : (a-δ)^2 < r^2 ∨ a < δ) (hi : r^2 ≤ a^2) :
    r ≤ a ∧ a < r+δ := by
  constructor
  · nlinarith
  · rcases lo with h|h
    · nlinarith
    · linarith
end GD30
#print axioms GD30.sameSide
#print axioms GD30.sameBound
#print axioms GD30.crossingBound
#print axioms GD30.parityStep
#print axioms GD30.parityCombine
#print axioms GD30.abel
#print axioms GD30.discard
#print axioms GD30.quadCharge
#print axioms GD30.tailPenalty
#print axioms GD30.stoppedSquare
#print axioms GD30.stoppedCover
#print axioms GD30.clipLoss
#print axioms GD30.overflowLoss
#print axioms GD30.tangentIdentity
#print axioms GD30.tangentSign
#print axioms GD30.priceError
#print axioms GD30.meshUnit
#print axioms GD30.pairProgress
#print axioms GD30.certUpper
#print axioms GD30.lineAscent
#print axioms GD30.telescope
#print axioms GD30.unsaturated
#print axioms GD30.saturated
#print axioms GD30.discardSum
#print axioms GD30.prefixState
#print axioms GD30.releasedBound
#print axioms GD30.forecast
#print axioms GD30.nonnegativeGain
#print axioms GD30.negativeGain
#print axioms GD30.rootBracket
