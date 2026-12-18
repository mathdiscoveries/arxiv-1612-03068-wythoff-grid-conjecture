/-
Copyright (c) 2026 Tyler B. Hughes. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: Tyler B. Hughes
-/
module

public import Std

/-!
# Specification Definitions for the `(a, a)` Wythoff Game (`Wythoff.Defs`)

Defines `Cold`, `Inside`, and `GridConjecture` verbatim as in `Challenge.lean`
and the archived standalone source `GridExact.lean` for the `(a, a)` Wythoff
game and General Grid Conjecture of Aggarwal, Geller, Sadhuka, and Yu
(`arXiv:1612.03068v2`, Definition 3.1 and Section 4, bullet 2).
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

end Wythoff
