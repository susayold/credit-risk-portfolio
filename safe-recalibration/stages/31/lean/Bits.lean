import Mathlib.Analysis.NormedSpace.HahnBanach.Separation
import Mathlib.Data.Nat.Sqrt
import Mathlib.Data.Nat.Log
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace GD31
-- A signed, unreduced numerator and a positive denominator.
structure Fr where
  num : ℤ
  den : ℕ

def Fits (x : Fr) (b : ℕ) :=
  0 < x.den ∧ x.num.natAbs < 2^b ∧ x.den < 2^b

def plus (x y : Fr) : Fr :=
  ⟨x.num * (y.den:ℤ) + y.num * (x.den:ℤ),x.den*y.den⟩
def times (x y : Fr) : Fr := ⟨x.num*y.num,x.den*y.den⟩
def invPos (x : Fr) : Fr := ⟨(x.den:ℤ),x.num.natAbs⟩
def one : Fr := ⟨1,1⟩
def nilFr : Fr := ⟨0,1⟩

theorem widen {x : Fr} {a b : ℕ} (hx : Fits x a) (h : a ≤ b) : Fits x b := by
  have k : 2^a ≤ (2:ℕ)^b := Nat.pow_le_pow_right (by decide) h
  exact ⟨hx.1,hx.2.1.trans_le k,hx.2.2.trans_le k⟩

theorem productWidth {x y : Fr} {a b : ℕ} (hx : Fits x a) (hy : Fits y b) :
    Fits (times x y) (a+b) := by
  unfold Fits times
  simp only [Int.natAbs_mul,pow_add]
  exact ⟨Nat.mul_pos hx.1 hy.1,Nat.mul_lt_mul_of_lt_of_lt hx.2.1 hy.2.1,
    Nat.mul_lt_mul_of_lt_of_lt hx.2.2 hy.2.2⟩

theorem sumWidth {x y : Fr} {a b : ℕ} (hx : Fits x a) (hy : Fits y b) :
    Fits (plus x y) (a+b+1) := by
  refine ⟨Nat.mul_pos hx.1 hy.1,?_,?_⟩
  · apply lt_of_le_of_lt (Int.natAbs_add_le _ _)
    simp only [Int.natAbs_mul,Int.natAbs_ofNat,pow_succ,pow_add]
    have h1 := Nat.mul_lt_mul_of_lt_of_lt hx.2.1 hy.2.2
    have h2 := Nat.mul_lt_mul_of_lt_of_lt hy.2.1 hx.2.2
    rw [mul_comm (2^b : ℕ)] at h2
    omega
  · exact (productWidth hx hy).2.2.trans_le (Nat.pow_le_pow_right (by decide) (by omega))

theorem reciprocalWidth {x : Fr} {a : ℕ} (hx : Fits x a) (hn : 0 < x.num) :
    Fits (invPos x) a :=
  ⟨Int.natAbs_pos.mpr (ne_of_gt hn),hx.2.2,hx.2.1⟩

def batch : List Fr → Fr
  | [] => nilFr
  | x::xs => plus x (batch xs)

theorem batchWidth (xs : List Fr) (b : ℕ) (h : ∀ x ∈ xs, Fits x b) :
    Fits (batch xs) (1+xs.length*(b+1)) := by
  induction xs with
  | nil => simp [Fits,batch,nilFr]
  | cons x xs ih =>
    have s := sumWidth (h x (by simp)) (ih (fun y hy => h y (by simp [hy])))
    rw [batch,List.length_cons]
    exact widen s (by nlinarith)

-- Each block of K*N terms has a fresh bounded-depth representation.
-- No numerator in earlier blocks becomes a factor of a later input.
theorem nestedWidth (fees : List (List Fr)) (K N b : ℕ) (hn : fees.length ≤ N)
    (hx : ∀ row ∈ fees, row.length ≤ K*N ∧ ∀ x ∈ row, Fits x b) :
    Fits (batch (fees.map batch)) (1+N*(2+K*N*(b+1))) := by
  have r : ∀ x ∈ fees.map batch, Fits x (1+K*N*(b+1)) := by
    intro x h
    obtain ⟨row,hr,rfl⟩ := List.mem_map.mp h
    exact widen (batchWidth row b (hx row hr).2)
      (Nat.add_le_add_left (Nat.mul_le_mul_right _ (hx row hr).1) _)
  apply widen (batchWidth _ _ r)
  rw [List.length_map,show 1+K*N*(b+1)+1 = 2+K*N*(b+1) by omega]
  exact Nat.add_le_add_left (Nat.mul_le_mul_right _ hn) _

-- Homogeneous grids. A restart point with old denominator d and step 2^(-j)
-- has denominator dividing d * 2^j at the next iteration.
def dyadicDen (t : ℕ) (js : List ℕ) := t*2^js.sum

theorem dyadicWidth (t B q : ℕ) (ht : t < 2^B) (js : List ℕ)
    (h : ∀ j ∈ js, j ≤ q) : dyadicDen t js < 2^(B+js.length*q) := by
  have hs : js.sum ≤ js.length*q := by
    induction js with
    | nil => simp
    | cons j js ih =>
      rw [List.sum_cons,List.length_cons,Nat.succ_mul]
      have hj := h j (by simp)
      have ht' := ih (fun i hi => h i (by simp [hi]))
      omega
  rw [dyadicDen,pow_add]
  exact lt_of_lt_of_le (Nat.mul_lt_mul_of_pos_right ht (by positivity))
    (Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by decide) hs))

-- Numerator a already contains the squared grid denominator.
def ceilRoot (a b : ℕ) :=
  let r := Nat.sqrt (a/b)
  if r*r*b < a then r+1 else r

theorem rootSpec (a b : ℕ) (hb : 0 < b) :
    a ≤ ceilRoot a b * ceilRoot a b * b ∧
    ∀ j, j < ceilRoot a b → j*j*b < a := by
  let r := Nat.sqrt (a/b)
  have low : r*r*b ≤ a := (Nat.le_div_iff_mul_le hb).mp (Nat.sqrt_le _)
  have high : a < (r+1)*(r+1)*b :=
    (Nat.div_lt_iff_lt_mul hb).mp (Nat.sqrt_lt.mp (Nat.lt_succ_self r))
  change a ≤ (if r*r*b < a then r+1 else r)*(if r*r*b < a then r+1 else r)*b ∧
    ∀ j, j < (if r*r*b < a then r+1 else r) → j*j*b < a
  split
  · rename_i h
    refine ⟨high.le,?_⟩
    intro j hj
    exact lt_of_le_of_lt (Nat.mul_le_mul_right b
      (Nat.mul_self_le_mul_self (Nat.le_of_lt_succ hj))) h
  · rename_i h
    refine ⟨le_of_not_gt h,?_⟩
    intro j hj
    exact lt_of_lt_of_le (Nat.mul_lt_mul_of_pos_right
      (Nat.mul_self_lt_mul_self hj) hb) low

theorem bitCap (x b : ℕ) (hb : 0 < b) (h : x < 2^b) :
    Nat.log 2 x + 1 ≤ b := by
  by_cases hx : x = 0
  · simpa [hx] using hb
  exact Nat.succ_le_of_lt (Nat.log_lt_of_lt_pow hx h)

def above (a : ℕ) := 2^(Nat.log 2 a+1)

theorem aboveBounds (a : ℕ) (ha : 0 < a) : a < above a ∧ above a ≤ 2*a := by
  refine ⟨Nat.lt_pow_succ_log_self (by decide) _,?_⟩
  unfold above
  rw [pow_succ,mul_comm]
  exact Nat.mul_le_mul_left 2 (Nat.pow_log_le_self 2 ha.ne')

theorem gridSize (K N : ℕ) (hk : 0 < K) :
    above (512*K*(N+1)^3) ≤ 1024*K*(N+1)^3 := by
  have h := (aboveBounds (512*K*(N+1)^3) (by positivity)).2
  linarith only [h]

-- A lower improvement δ per transfer and a finite range imply termination.
theorem transferCount (f : ℕ → ℝ) (M N R : ℝ) (n : ℕ)
    (pos : 0 < M*(N+1)) (cap : f n - f 0 ≤ R)
    (step : ∀ i, i < n → 3 ≤ 4*(M*(N+1))*(f (i+1)-f i)) :
    3*(n:ℝ) ≤ 4*(M*(N+1))*R := by
  have h : ∀ j : ℕ, j ≤ n → 3*(j:ℝ) ≤ 4*(M*(N+1))*(f j-f 0) := by
    intro j
    induction j with
    | zero => intro; simp
    | succ j ih =>
      intro hj
      rw [Nat.cast_succ]
      linarith only [ih (by omega),step j hj]
  exact (h n le_rfl).trans (mul_le_mul_of_nonneg_left cap (by positivity))

-- A dyadic update toward a vertex has an integer numerator over d * 2^j.
theorem updateFraction (u d j e : ℕ) (hd : 0 < d) :
    (u:ℝ)/d + ((e:ℝ) - (u:ℝ)/d)/2^j =
      (((2:ℝ)^j-1)*u+(e:ℝ)*d)/((d:ℝ)*2^j) := by
  field_simp
  ring

-- Conditional on the objective range and the per-transfer lower bound derived
-- from the local improvement inequality. This counts transfers, not bit operations.
theorem gridTransferBound (K N n : ℕ) (hk : 0 < K) (f : ℕ → ℝ) (R : ℝ)
    (hr : 0 ≤ R) (cap : f n - f 0 ≤ R)
    (step : ∀ i, i < n → 3 ≤
        4*((above (512*K*(N+1)^3):ℝ)*((N:ℝ)+1))*(f (i+1)-f i)) :
    3*(n:ℝ) ≤ 4096*(K:ℝ)*((N:ℝ)+1)^4*R := by
  have hx : 0 < above (512*K*(N+1)^3) :=
    lt_trans (by positivity) (aboveBounds _ (by positivity)).1
  have hp : 0 < ((above (512*K*(N+1)^3):ℝ)*((N:ℝ)+1)) := by positivity
  have hM : (above (512*K*(N+1)^3):ℝ) ≤ 1024*(K:ℝ)*((N:ℝ)+1)^3 := by
    exact_mod_cast gridSize K N hk
  refine (transferCount f _ _ R n hp cap step).trans ?_
  have h := mul_le_mul_of_nonneg_right hM (show 0 ≤ 4*((N:ℝ)+1)*R by positivity)
  linarith only [h]

end GD31
#print axioms GD31.widen
#print axioms GD31.productWidth
#print axioms GD31.sumWidth
#print axioms GD31.reciprocalWidth
#print axioms GD31.batchWidth
#print axioms GD31.nestedWidth
#print axioms GD31.dyadicWidth
#print axioms GD31.rootSpec
#print axioms GD31.bitCap
#print axioms GD31.aboveBounds
#print axioms GD31.gridSize
#print axioms GD31.transferCount
#print axioms GD31.updateFraction
#print axioms GD31.gridTransferBound
