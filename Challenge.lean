/-
Copyright (c) 2026 Tyler B. Hughes. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: Tyler B. Hughes
-/
module

public import Std

/-!
# Palomar Challenge: Refutation of the General Grid Conjecture for the `(a, a)` Wythoff Game at `a = 47` (`arXiv:1612.03068v2`)

Standalone Lean 4 specification (definitions verbatim as in `Wythoff/Defs.lean`,
matched by `Solution.lean` via `comparator.json`) using `import Std` only
(zero Mathlib dependency). By design of the Palomar Comparator interface, the
five compared theorems in `Challenge.lean` intentionally hold `sorry`
placeholders; `Solution.lean` and the library modules outside `Challenge.lean`
prove all 5 compared theorems with zero `sorry`, zero `native_decide`, and
standard axioms only.

Primary source: S. Aggarwal, J. Geller, S. Sadhuka, and M. Yu, *Generalized
Algorithm for Wythoff's Game with Basis Vector `(2^b, 2^b)`*,
`arXiv:1612.03068v2` (submitted 2016-12-09, revised 2017-02-15):
- `Cold`: Definition 3.1 (normal-play impartial `(a, a)` Wythoff game on ordered
  pairs `(x, y) ∈ ℕ²`; an ordered pair of heap sizes is cold precisely when
  every legal move leads to a non-cold position).
- `Inside`: membership in the ordered half-open grid `[0, a²)²` of cold pairs.
- `GridConjecture`: Section 4, bullet 2 (Grid Conjecture: for every positive
  integer `a`, there are exactly `a²` ordered cold positions in `{0, ..., a² - 1}²`).
- `grid_false`: refutation of `GridConjecture` at `a = 47`.
- `grid_exact`: exact cardinality `2207` (out of `47² = 2209`) for the ordered
  cold positions in `[0, 47²)²` (existence of a duplicate-free list of length
  `2207` matching `Inside 47`).
- `occupied_columns` / `occupied_rows`: exact characterization of the occupied
  columns and rows in `[0, 2209)`, omitting `2187` and `2203`.
- `escape_pairs`: the two escaping cold pairs `(2187, 2209)` and `(2203, 2224)`
  on the unrestricted board.
-/

@[expose] public section

namespace Wythoff

/-- An ordered pair `(x, y)` of nonnegative heap sizes is cold (a P-position) in
the `(a, a)` Wythoff game (`arXiv:1612.03068v2`, Definition 3.1) precisely when
every legal single-heap or positive-multiple-of-`a` diagonal move leads to a
non-cold position. -/
def Cold (a x y : Nat) : Prop :=
  (∀ u, u < x → ¬ Cold a u y) ∧
  (∀ v, v < y → ¬ Cold a x v) ∧
  (∀ d, 0 < d → a ∣ d → d ≤ x → d ≤ y → ¬ Cold a (x-d) (y-d))
termination_by x + y
decreasing_by all_goals omega

/-- Membership of an ordered pair `p = (x, y)` among the cold positions of the
`(a, a)` Wythoff game lying strictly inside the square `{0, ..., a² - 1}²`. -/
def Inside (a : Nat) (p : Nat × Nat) : Prop :=
  p.1 < a*a ∧ p.2 < a*a ∧ Cold a p.1 p.2

/-- The General Grid Conjecture (`arXiv:1612.03068v2`, Section 4, bullet 2): for
every positive integer `a`, there are exactly `a²` ordered cold positions in
`{0, ..., a² - 1}²`. -/
def GridConjecture : Prop :=
  ∀ a : Nat, 0 < a → ∃ l : List (Nat × Nat),
    l.Nodup ∧ l.length = a*a ∧ ∀ p, p ∈ l ↔ Inside a p

/-- Refutation of the General Grid Conjecture (`arXiv:1612.03068v2`, Section 4,
bullet 2), witnessed at `a = 47`. -/
theorem grid_false : ¬GridConjecture := by
  sorry

/-- Exact count of ordered cold positions in `[0, 47²)²` for the `(47, 47)`
Wythoff game: existence of a duplicate-free list of length `2207` (`47² - 2`)
whose elements are precisely `Inside 47`. -/
theorem grid_exact :
    ∃ l : List (Nat × Nat), l.Nodup ∧ l.length = 2207 ∧
      ∀ p, p ∈ l ↔ Inside 47 p := by
  sorry

/-- Exact set of columns in `[0, 47²)` containing a cold position of the
`(47, 47)` Wythoff game inside `[0, 47²)²`: every `y < 2209` except `2187` and
`2203`. -/
theorem occupied_columns (y : Nat) :
    (∃ x, Inside 47 (x,y)) ↔ y < 2209 ∧ y ≠ 2187 ∧ y ≠ 2203 := by
  sorry

/-- Exact set of rows in `[0, 47²)` containing a cold position of the `(47, 47)`
Wythoff game inside `[0, 47²)²`: every `x < 2209` except `2187` and `2203`. -/
theorem occupied_rows (x : Nat) :
    (∃ y, Inside 47 (x,y)) ↔ x < 2209 ∧ x ≠ 2187 ∧ x ≠ 2203 := by
  sorry

/-- The two escaping cold positions `(2187, 2209)` and `(2203, 2224)` for the
`(47, 47)` Wythoff game on the unrestricted board `ℕ²`. -/
theorem escape_pairs : Cold 47 2187 2209 ∧ Cold 47 2203 2224 := by
  sorry

end Wythoff
