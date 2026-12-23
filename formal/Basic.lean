import Std
/- Tables of modular collision multiplicities. Only the finite counts and
   the arithmetic behind them are formalized. See paper.pdf for the
   reduction of the geometric problem to these tables. -/
namespace Sixty

def cosines (a d len : Nat) : List Nat :=
  (List.range len).map fun i =>
    (259^(a + d*i) + 259^(60 - (a + d*i))) % 4021
-- Keys represent 360 times a difference of traces divided by the
-- positive gap weight. The branch omitting equality removes zero.
def keys (x y : List Nat) (k : Nat) : List Nat :=
  x.flatMap fun i => y.filterMap fun j =>
    if i == j then none else some (((i + 4021 - j) * (360 / k)) % 4021)
-- Upper/lower pairs (1,0), (2,0), (2,1), (3,0), (3,1), (3,2).
def mix (x y : List Nat) : List Nat :=
  keys y x 1 ++ keys x x 4 ++ keys x y 3 ++
  keys y x 9 ++ keys y y 8 ++ keys y x 5
def tab0 := keys (cosines 0 1 31) (cosines 0 1 31) 1
def tab1 := mix (cosines 0 2 16) (cosines 1 2 15)
def tab2 := mix (cosines 0 4 8) (cosines 2 4 8)
-- One base-4096 digit per key. The length bound prevents carries.
def pack : List Nat → Nat
 | [] => 0
 | x :: xs => 4096^x + pack xs
def bounded (b : Nat) : Nat → Nat → Bool
 | 0, _ => true
 | n+1, h => decide (h%4096 ≤ b) && bounded b n (h/4096)
set_option maxRecDepth 20000
set_option maxHeartbeats 3200000
theorem test0 : bounded 6 4021 (pack tab0) = true := by decide +kernel
theorem test1 : bounded 5 4021 (pack tab1) = true := by decide +kernel
theorem test2 : bounded 3 4021 (pack tab2) = true := by decide +kernel

/-- Digits below `j` can only have a combined value at most
    the length times one copy of the preceding place. -/
theorem splitPack (xs : List Nat) (j : Nat) :
    ∃ a c : Nat, pack xs = a + 4096^j * (xs.count j + 4096*c) ∧
                   4096*a ≤ xs.length * 4096^j := by
  induction xs with
  | nil => exact ⟨0, 0, by simp [pack]⟩
  | cons x xs ih =>
    obtain ⟨a, c, hp, ha⟩ := ih
    rw [pack, hp, List.length_cons, Nat.succ_mul xs.length]
    by_cases h : x = j
    · subst x
      refine ⟨a,c,?_,Nat.le_trans ha (Nat.le_add_right _ _)⟩
      simp only [List.count_cons, beq_self_eq_true, ite_true, Nat.mul_add, Nat.mul_one]
      omega
    rw [List.count_cons_of_ne h]
    by_cases h' : x < j
    · refine ⟨4096^x+a,c,by omega,?_⟩
      have hh := Nat.pow_le_pow_right (n:=4096) (by decide) (Nat.succ_le_of_lt h')
      rw [Nat.pow_succ, Nat.mul_comm] at hh
      rw [Nat.mul_add]
      omega
    · obtain ⟨k, hk⟩ := Nat.exists_eq_add_of_le (show j+1 ≤ x by omega)
      refine ⟨a,4096^k+c,?_,Nat.le_trans ha (Nat.le_add_right _ _)⟩
      rw [hk, Nat.pow_add, Nat.pow_succ, Nat.mul_add 4096 (4096^k)]
      simp only [Nat.mul_add, Nat.mul_assoc]
      omega

theorem packCount (xs : List Nat) (j : Nat) (h : xs.length < 4096) :
    (pack xs / 4096^j) % 4096 = xs.count j := by
  obtain ⟨a,c,hp,ha⟩ := splitPack xs j
  have hb : 0 < 4096^j := Nat.pow_pos (by decide)
  have hc := Nat.lt_of_le_of_lt ha (Nat.mul_lt_mul_of_pos_right h hb)
  have hd : a < 4096^j := by omega
  rw [hp, Nat.add_mul_div_left _ _ hb, Nat.div_eq_of_lt hd, Nat.zero_add,
      Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt (Nat.lt_of_le_of_lt List.count_le_length h)]

theorem digits (b n h j : Nat) (hj : j < n) (ok : bounded b n h = true) :
    (h / 4096^j) % 4096 ≤ b := by
  induction n generalizing h j with
  | zero => omega
  | succ n ih =>
    simp only [bounded, Bool.and_eq_true, decide_eq_true_eq] at ok
    cases j with
    | zero => simpa using ok.1
    | succ j =>
      have ht := ih (h/4096) j (by omega) ok.2
      rw [Nat.div_div_eq_div_mul, Nat.mul_comm 4096] at ht
      rwa [Nat.pow_succ]

theorem binBound (xs : List Nat) (b : Nat) (h : xs.length < 4096)
    (ok : bounded b 4021 (pack xs) = true) :
    ∀ j : Nat, j < 4021 → xs.count j ≤ b := by
  intro j hj
  rw [← packCount xs j h]
  exact digits b 4021 (pack xs) j hj ok

theorem aligned : ∀ j : Nat, j < 4021 → tab0.count j ≤ 6 :=
  binBound tab0 6 (by decide +kernel) test0
theorem twistedEven : ∀ j : Nat, j < 4021 → tab1.count j ≤ 5 :=
  binBound tab1 5 (by decide +kernel) test1
theorem twistedOdd : ∀ j : Nat, j < 4021 → tab2.count j ≤ 3 :=
  binBound tab2 3 (by decide +kernel) test2

def shortTwist := keys (cosines 1 2 15) (cosines 0 2 16) 1
theorem test3 : bounded 2 4021 (pack shortTwist) = true := by decide +kernel
theorem twistedTwo : ∀ j : Nat, j < 4021 → shortTwist.count j ≤ 2 :=
  binBound shortTwist 2 (by decide +kernel) test3

def exceptional : List Nat := [242, 360, 602, 3419, 3661, 3779]
def other (x : Nat) : Bool := !exceptional.contains x
theorem keepCount (xs : List Nat) (j : Nat) (hj : other j = true) :
    (xs.filter other).count j = xs.count j := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    rw [List.filter_cons]
    split
    · simp [List.count_cons, ih]
    · have h : x ≠ j := by intro h; subst x; contradiction
      rw [List.count_cons_of_ne h, ih]

theorem test4 : bounded 5 4021 (pack (tab0.filter other)) = true := by decide +kernel

theorem sixKeys : ∀ j : Nat, j < 4021 → other j = true → tab0.count j ≤ 5 := by
  intro j hj hi
  rw [← keepCount tab0 j hi]
  exact binBound (tab0.filter other) 5 (by decide +kernel) test4 j hj

theorem denominators :
    ∀ d ∈ [1,3,4,5,8,9], (360 / d) * d = (360 : Nat) := by
  intro d hd
  simp at hd
  rcases hd with h|h|h|h|h|h <;> subst d <;> decide

theorem orderCheck :
    259^60 % 4021 = (1:Nat) ∧ 259^30 % 4021 ≠ (1:Nat) ∧
    259^20 % 4021 ≠ (1:Nat) ∧ 259^12 % 4021 ≠ (1:Nat) := by decide +kernel
end Sixty
