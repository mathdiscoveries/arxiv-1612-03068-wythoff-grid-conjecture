/-
Copyright (c) 2026 Tyler B. Hughes. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: Tyler B. Hughes
-/
module

public import Wythoff.Defs
import Std

/-!
# Bitset-Recurrence Proof of the `a = 47` Grid Conjecture Refutation and Exact Count (`Wythoff.Proof`)

Carries the verbatim proof machinery and 19 public theorems of the archived
standalone source `GridExact.lean` (`import Std` only, zero Mathlib dependency,
zero `sorry`, zero `native_decide`, standard axioms only):
- Bitset recurrence `State`, `row`, `step`, `run` proved sound against `Cold 47`
  (`valid`, `row_correct`).
- Pure-kernel bitset evaluations via `decide +kernel` (`witness`, `board_mask`,
  `second_witness`).
- The 5 compared theorems matched against `Challenge.lean` via `comparator.json`:
  `grid_false`, `grid_exact`, `occupied_columns`, `occupied_rows`, `escape_pairs`.
-/

@[expose] public section

namespace Wythoff

set_option maxRecDepth 100000
set_option exponentiation.threshold 4096
set_option maxHeartbeats 4000000

def Col (x y : Nat) := ∃ t, t < x ∧ Cold 47 t y

def Diag (x y : Nat) :=
  ∃ d, 0 < d ∧ 47 ∣ d ∧ d ≤ x ∧ d ≤ y ∧ Cold 47 (x-d) (y-d)

def Blocked (x y : Nat) := Col x y ∨ Diag x y

theorem rule (x y : Nat) :
    Cold 47 x y ↔ ¬Blocked x y ∧ ∀ z, z < y → ¬Cold 47 x z := by
  rw [Cold]
  simp only [Blocked, Col, Diag, not_or, not_exists, not_and]
  exact ⟨fun h => ⟨⟨h.1, h.2.2⟩, h.2.1⟩,
    fun h => ⟨h.1.1, h.2, h.1.2⟩⟩

theorem first (x y : Nat) :
    Cold 47 x y ↔ ¬Blocked x y ∧ ∀ z, z < y → Blocked x z := by
  rw [rule]
  constructor
  · rintro ⟨h, h'⟩
    refine ⟨h, fun z hz => ?_⟩
    apply Classical.byContradiction
    intro bad
    exact h' z hz ((rule x z).2 ⟨bad, fun w hw => h' w (by omega)⟩)
  · rintro ⟨h, h'⟩
    exact ⟨h, fun z hz hc => ((rule x z).1 hc).1 (h' z hz)⟩

theorem diag_next (x y : Nat) :
    Diag (x+47) y ↔ 47 ≤ y ∧ (Diag x (y-47) ∨ Cold 47 x (y-47)) := by
  constructor
  · rintro ⟨d, hd, ⟨k, rfl⟩, hx, hy, hc⟩
    match k with
    | 0 => omega
    | 1 =>
      refine ⟨by omega, .inr ?_⟩
      simpa using hc
    | k+2 =>
      refine ⟨by omega, .inl ⟨47*(k+1), by omega, ⟨k+1,rfl⟩,
        by omega, by omega, ?_⟩⟩
      rw [show x - 47*(k+1) = x+47 - 47*(k+2) by omega,
          show y-47 - 47*(k+1) = y - 47*(k+2) by omega]
      exact hc
  · rintro ⟨hy, h | h⟩
    · obtain ⟨d, hd, ⟨k,rfl⟩, hx, hy', hc⟩ := h
      refine ⟨47*(k+1), by omega, ⟨k+1,rfl⟩, by omega, by omega, ?_⟩
      rw [show x+47 - 47*(k+1) = x - 47*k by omega,
          show y - 47*(k+1) = y-47 - 47*k by omega]
      exact hc
    · exact ⟨47, by decide, Nat.dvd_refl _, by omega, hy, by simpa using h⟩

/-- The single bit that turns on during a binary increment. -/
def pick (b : Nat) := (b+1) &&& ((b+1) ^^^ b)

theorem carry (b y : Nat) :
    ((b+1).testBit y = true ∧ b.testBit y = false) ↔
    (b.testBit y = false ∧ ∀ z, z < y → b.testBit z = true) := by
  induction y generalizing b with
  | zero =>
    simp [Nat.testBit_zero]
    omega
  | succ y ih =>
    have lo : (∀ z, z < y+1 → b.testBit z = true) ↔
        (b.testBit 0 = true ∧ ∀ z, z < y → (b/2).testBit z = true) := by
      constructor
      · intro h
        exact ⟨h 0 (by omega), fun z hz => by
          rw [← Nat.testBit_succ]
          exact h (z+1) (by omega)⟩
      · rintro ⟨h, h'⟩ (_ | z) hz
        · exact h
        · rw [Nat.testBit_succ]
          exact h' z (by omega)
    rw [lo, Nat.testBit_succ, Nat.testBit_succ]
    by_cases odd : b % 2 = 1
    · rw [show (b+1)/2 = b/2 + 1 by omega]
      simpa [Nat.testBit_zero, odd] using ih (b/2)
    · rw [show (b+1)/2 = b/2 by omega]
      simp [Nat.testBit_zero, odd]

theorem pick_spec (b y : Nat) :
    (pick b).testBit y = true ↔
      (¬ b.testBit y = true) ∧ ∀ z, z < y → b.testBit z = true := by
  have h : (pick b).testBit y = true ↔
      ((b+1).testBit y = true ∧ b.testBit y = false) := by
    unfold pick
    rw [Nat.testBit_and, Nat.testBit_xor]
    cases (b+1).testBit y <;> cases b.testBit y <;> decide
  rw [h, carry]
  simp

structure State where
  cols : Nat
  diag : Nat → Nat

def row (s : State) := pick (s.cols ||| s.diag 0)

def step (s : State) : State :=
  ⟨s.cols ||| row s, fun j =>
    if j = 46 then (s.diag 0 ||| row s) <<< 47 else s.diag (j+1)⟩

def run (x : Nat) : State := Nat.rec (motive := fun _ => State) ⟨0, fun _ => 0⟩ (fun _ s => step s) x

def Correct (x : Nat) (s : State) : Prop :=
  (∀ y, s.cols.testBit y = true ↔ Col x y) ∧
  (∀ j, j < 47 → ∀ y, (s.diag j).testBit y = true ↔ Diag (x+j) y)

theorem row_correct {x : Nat} {s : State} (h : Correct x s) (y : Nat) :
    (row s).testBit y = true ↔ Cold 47 x y := by
  simp only [row, pick_spec, first x y, Nat.testBit_or, Bool.or_eq_true,
    h.1, h.2 0 (by decide), Nat.add_zero, Blocked]

theorem valid (x : Nat) : Correct x (run x) := by
  induction x with
  | zero =>
    constructor
    · intro y
      change (0 : Nat).testBit y = true ↔ Col 0 y
      simp [Col]
    · intro j hj y
      change (0 : Nat).testBit y = true ↔ Diag (0+j) y
      simp only [Nat.zero_testBit, Bool.false_eq_true, false_iff]
      rintro ⟨d, hd, ⟨k, rfl⟩, hx, _⟩
      omega
  | succ x ih =>
    change Correct (x+1) (step (run x))
    constructor
    · intro y
      simp only [step, Nat.testBit_or, Bool.or_eq_true, ih.1,
        row_correct ih]
      constructor
      · rintro (⟨t, ht, hc⟩ | hc)
        · exact ⟨t, by omega, hc⟩
        · exact ⟨x, by omega, hc⟩
      · rintro ⟨t, ht, hc⟩
        by_cases e : t = x
        · exact .inr (e ▸ hc)
        · exact .inl ⟨t, by omega, hc⟩
    · intro j hj y
      by_cases e : j = 46
      · subst j
        rw [show x+1+46 = x+47 by omega, diag_next]
        simp only [step, ite_true, Nat.testBit_shiftLeft, Bool.and_eq_true,
          decide_eq_true_eq, Nat.testBit_or, Bool.or_eq_true,
          ih.2 0 (by decide), Nat.add_zero, row_correct ih]
      · rw [show x+1+j = x+(j+1) by omega]
        simp only [step, ite_eq_right e]
        exact ih.2 (j+1) (by omega) y

set_option maxHeartbeats 0 in
theorem witness : row (run 2187) = 2^2209 := by decide +kernel

theorem empty_row (y : Nat) (hy : y < 47*47) : ¬Cold 47 2187 y := by
  rw [← row_correct (valid 2187), witness, Nat.testBit_two_pow]
  simp only [decide_eq_true_eq]
  omega

def compress (p : Nat × Nat) : Nat :=
  if p.1 < 2187 then p.1 else p.1 - 1

theorem bound (l : List (Nat × Nat)) (hn : l.Nodup)
    (h : ∀ p ∈ l, Inside 47 p) : l.length ≤ 2208 := by
  have sane (p : Nat × Nat) (hp : p ∈ l) :
      p.1 < 2209 ∧ p.1 ≠ 2187 := by
    obtain ⟨hx, hy, hc⟩ := h p hp
    refine ⟨hx, fun e => ?_⟩
    rw [e] at hc
    exact empty_row p.2 hy hc
  have inj : (l.map compress).Nodup := by
    rw [List.Nodup, List.pairwise_map]
    refine List.Pairwise.imp_of_mem ?_ hn
    intro p q hp hq ne same
    have sp := sane p hp
    have sq := sane q hq
    unfold compress at same
    have ex : p.1 = q.1 := by split at same <;> split at same <;> omega
    have cp := (h p hp).2.2
    have cq := (h q hq).2.2
    rw [← ex] at cq
    have eq : p.2 = q.2 := by
      by_cases lt : p.2 < q.2
      · exact False.elim (((rule _ _).1 cq).2 _ lt cp)
      by_cases gt : q.2 < p.2
      · exact False.elim (((rule _ _).1 cp).2 _ gt cq)
      omega
    exact ne (Prod.ext ex eq)
  have sub : l.map compress ⊆ List.range 2208 := by
    intro z hz
    obtain ⟨p, hp, rfl⟩ := List.mem_map.mp hz
    rw [List.mem_range]
    have sp := sane p hp
    unfold compress
    split <;> omega
  simpa using inj.length_le_of_subset sub

theorem grid_false : ¬GridConjecture := by
  intro g
  obtain ⟨l, hn, size, hl⟩ := g 47 (by decide)
  have small := bound l hn (fun p hp => (hl p).1 hp)
  omega

/-- Interchanging the two heap labels preserves coldness. -/
theorem cold_swap (a x y : Nat) (h : Cold a x y) : Cold a y x := by
  rw [Cold] at h ⊢
  exact ⟨fun z hz c => h.2.1 z hz (cold_swap a z x c),
    fun z hz c => h.1 z hz (cold_swap a y z c),
    fun d hd ha hy hx c =>
      h.2.2 d hd ha hx hy (cold_swap a (y-d) (x-d) c)⟩
termination_by x + y
decreasing_by all_goals omega

set_option maxHeartbeats 0 in
/-- All in-board columns after the first 47² rows. -/
theorem board_mask :
    (run 2209).cols % 2^2209 =
      ((2^2209 - 1) ^^^ (2^2187 ||| 2^2203)) := by decide +kernel

set_option maxHeartbeats 0 in
theorem second_witness : row (run 2203) = 2^2224 := by decide +kernel

theorem escape_pairs : Cold 47 2187 2209 ∧ Cold 47 2203 2224 := by
  rw [← row_correct (valid 2187), ← row_correct (valid 2203),
    witness, second_witness, Nat.testBit_two_pow, Nat.testBit_two_pow]
  decide

theorem occupied_columns (y : Nat) :
    (∃ x, Inside 47 (x,y)) ↔ y < 2209 ∧ y ≠ 2187 ∧ y ≠ 2203 := by
  have hh : (∃ x, Inside 47 (x,y)) ↔
      ((run 2209).cols % 2^2209).testBit y = true := by
    rw [Nat.testBit_mod_two_pow, Bool.and_eq_true, decide_eq_true_eq,
      (valid 2209).1 y]
    constructor
    · rintro ⟨x, hx, hy, hc⟩
      exact ⟨hy, x, hx, hc⟩
    · rintro ⟨hy, x, hx, hc⟩
      exact ⟨x, hx, hy, hc⟩
  rw [hh, board_mask, Nat.testBit_xor, Nat.testBit_two_pow_sub_one,
    Nat.testBit_or, Nat.testBit_two_pow, Nat.testBit_two_pow]
  by_cases a : y = 2187
  · subst y
    decide
  by_cases b : y = 2203
  · subst y
    decide
  rw [decide_eq_false (Ne.symm a), decide_eq_false (Ne.symm b)]
  by_cases h : y < 2209
  · rw [decide_eq_true h]
    exact ⟨fun _ => ⟨h, a, b⟩, fun _ => rfl⟩
  · rw [decide_eq_false h]
    exact ⟨fun e => False.elim (Bool.false_ne_true e),
      fun e => False.elim (h e.1)⟩

theorem occupied_rows (x : Nat) :
    (∃ y, Inside 47 (x,y)) ↔ x < 2209 ∧ x ≠ 2187 ∧ x ≠ 2203 := by
  rw [← occupied_columns]
  constructor
  · rintro ⟨y, hx, hy, c⟩
    exact ⟨y, hy, hx, cold_swap 47 x y c⟩
  · rintro ⟨y, hy, hx, c⟩
    exact ⟨y, hx, hy, cold_swap 47 y x c⟩

theorem same_column {x z y : Nat}
    (a : Cold 47 x y) (b : Cold 47 z y) : x = z := by
  have h : ¬ x < z := fun lt => ((rule _ _).1 b).1 (.inl ⟨x, lt, a⟩)
  have k : ¬ z < x := fun lt => ((rule _ _).1 a).1 (.inl ⟨z, lt, b⟩)
  omega

/-- Exact cardinality in the ordered, half-open square in GridConjecture. -/
theorem grid_exact :
    ∃ l : List (Nat × Nat), l.Nodup ∧ l.length = 2207 ∧
      ∀ p, p ∈ l ↔ Inside 47 p := by
  let cols := ((List.range 2209).erase 2187).erase 2203
  have hr : (List.range 2209).Nodup := List.nodup_range
  have ha := hr.erase 2187
  have hn : cols.Nodup := ha.erase 2203
  have hm (y : Nat) : y ∈ cols ↔ ∃ x, Inside 47 (x,y) := by
    unfold cols
    rw [ha.mem_erase_iff, hr.mem_erase_iff, List.mem_range, occupied_columns]
    exact ⟨fun h => ⟨h.2.2, h.2.1, h.1⟩, fun h => ⟨h.2.2, h.2.1, h.1⟩⟩
  have hs : cols.length = 2207 := by
    have u : 2187 ∈ List.range 2209 := List.mem_range.mpr (by decide)
    have v : 2203 ∈ (List.range 2209).erase 2187 :=
      hr.mem_erase_iff.mpr ⟨by decide, List.mem_range.mpr (by decide)⟩
    unfold cols
    rw [List.length_erase_of_mem v, List.length_erase_of_mem u,
        List.length_range]
  have exists_row : ∀ y : Nat, ∃ x, y ∈ cols → Inside 47 (x,y) := by
    intro y
    by_cases hy : y ∈ cols
    · obtain ⟨x, hx⟩ := (hm y).mp hy
      exact ⟨x, fun _ => hx⟩
    · exact ⟨0, fun h => False.elim (hy h)⟩
  obtain ⟨f, hf⟩ := Classical.axiomOfChoice exists_row
  refine ⟨cols.map (fun y => (f y,y)), ?_, ?_, ?_⟩
  · rw [List.Nodup, List.pairwise_map]
    exact List.Pairwise.imp (fun ne eq => ne (congrArg Prod.snd eq)) hn
  · rw [List.length_map, hs]
  · rintro ⟨x, y⟩
    rw [List.mem_map]
    constructor
    · rintro ⟨z, hz, e⟩
      exact e ▸ hf z hz
    · intro h
      have hy := (hm y).mpr ⟨x, h⟩
      have eq : f y = x := same_column (hf y hy).2.2 h.2.2
      exact ⟨y, hy, Prod.ext eq rfl⟩

end Wythoff
