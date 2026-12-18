/-
Copyright (c) 2026 Tyler B. Hughes. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: Tyler B. Hughes
-/
module

public import Wythoff

/-!
# Sanity Tests and Binder-Inhabitation Checks (`Wythoff.Sanity`)

Concrete affirmative and negative unit tests for the specification definitions
in `Challenge.lean` (`Cold`, `Inside`, and `GridConjecture`), plus a
binder-inhabitation check (`occupied_axes_binder_inhabited`) for the
`Nat`-quantified compared theorems `occupied_columns` and `occupied_rows`.
-/

@[expose] public section

namespace Wythoff.Sanity

open Wythoff

/-- Binder-inhabitation check for `occupied_columns` and `occupied_rows`
(`∃ n : Nat, True`). -/
theorem occupied_axes_binder_inhabited : ∃ _ : Nat, True :=
  ⟨0, trivial⟩

/-- Affirmative `Cold` check at `a = 1`: `(0, 0)` has no legal moves and is cold. -/
theorem cold_1_0_0 : Cold 1 0 0 := by
  rw [Cold]
  exact ⟨fun _ hu => by omega, fun _ hv => by omega,
    fun _ hd _ hx _ => by omega⟩

/-- Negative `Cold` check at `a = 1`: `(1, 1)` reaches `(0, 0)` by the diagonal
move `d = 1` and is therefore not cold. -/
theorem not_cold_1_1_1 : ¬ Cold 1 1 1 := by
  intro h
  rw [Cold] at h
  exact h.2.2 1 (by decide) ⟨1, rfl⟩ (by decide) (by decide) cold_1_0_0

/-- Affirmative `Cold` check at `a = 2`: `(0, 0)` is cold. -/
theorem cold_2_0_0 : Cold 2 0 0 := by
  rw [Cold]
  exact ⟨fun _ hu => by omega, fun _ hv => by omega,
    fun _ hd _ hx _ => by omega⟩

/-- Negative `Cold` check at `a = 2`: `(1, 0)` reaches `(0, 0)` by reducing the
first heap. -/
theorem not_cold_2_1_0 : ¬ Cold 2 1 0 := by
  intro h
  rw [Cold] at h
  exact h.1 0 (by omega) cold_2_0_0

/-- Negative `Cold` check at `a = 2`: `(0, 1)` reaches `(0, 0)` by reducing the
second heap. -/
theorem not_cold_2_0_1 : ¬ Cold 2 0 1 := by
  intro h
  rw [Cold] at h
  exact h.2.1 0 (by omega) cold_2_0_0

/-- Affirmative `Cold` check at `a = 2`: `(1, 1)` is cold because `d = 1` is not
divisible by `2` (`arXiv:1612.03068v2`, Table 1). -/
theorem cold_2_1_1 : Cold 2 1 1 := by
  rw [Cold]
  refine ⟨fun u hu => ?_, fun v hv => ?_, fun d hd ⟨k, hk⟩ hx _ => by omega⟩
  · have hu0 : u = 0 := by omega
    subst hu0
    exact not_cold_2_0_1
  · have hv0 : v = 0 := by omega
    subst hv0
    exact not_cold_2_1_0

/-- Negative `Cold` check at `a = 2`: `(2, 2)` reaches `(0, 0)` by the diagonal
move `d = 2` (`2 ∣ 2`). -/
theorem not_cold_2_2_2 : ¬ Cold 2 2 2 := by
  intro h
  rw [Cold] at h
  exact h.2.2 2 (by decide) ⟨1, rfl⟩ (by decide) (by decide) cold_2_0_0

/-- Affirmative `Cold` check at `a = 47`: `(0, 0)` is cold. -/
theorem cold_47_0_0 : Cold 47 0 0 := by
  rw [Cold]
  exact ⟨fun _ hu => by omega, fun _ hv => by omega,
    fun _ hd _ hx _ => by omega⟩

/-- Affirmative `Cold` check at `a = 47`: escaping position `(2187, 2209)` is cold. -/
theorem cold_47_escape_first : Cold 47 2187 2209 :=
  escape_pairs.1

/-- Negative `Cold` check at `a = 47`: `(2187, 0)` is not cold. -/
theorem not_cold_47_2187_0 : ¬ Cold 47 2187 0 :=
  empty_row 0 (by decide)

/-- Affirmative `Inside` check at `a = 2`: `(0, 0)` lies in `[0, 2²)²` and is cold. -/
theorem inside_2_0_0 : Inside 2 (0, 0) :=
  ⟨by decide, by decide, cold_2_0_0⟩

/-- Affirmative `Inside` check at `a = 2`: `(1, 1)` lies in `[0, 2²)²` and is cold. -/
theorem inside_2_1_1 : Inside 2 (1, 1) :=
  ⟨by decide, by decide, cold_2_1_1⟩

/-- Negative `Inside` check at `a = 2`: `(2, 2)` is inside `[0, 2²)²` but not cold. -/
theorem not_inside_2_2_2 : ¬ Inside 2 (2, 2) :=
  fun h => not_cold_2_2_2 h.2.2

/-- Affirmative `Inside` check at `a = 47`: `(0, 0)` lies in `[0, 47²)²` and is cold. -/
theorem inside_47_0_0 : Inside 47 (0, 0) :=
  ⟨by decide, by decide, cold_47_0_0⟩

/-- Negative `Inside` check at `a = 47`: `(2187, 2209)` is cold but lies outside
`[0, 47²)²` since `2209 = 47 * 47`. -/
theorem not_inside_47_escape : ¬ Inside 47 (2187, 2209) := by
  intro h
  have hy := h.2.1
  omega

/-- Negative `Inside` check at `a = 47`: row `2187` has no cold position inside
`[0, 47²)²`. -/
theorem not_inside_47_row_2187 (y : Nat) : ¬ Inside 47 (2187, y) :=
  fun h => empty_row y h.2.1 h.2.2

/-- Affirmative `Inside` enumeration check at `a = 1`: `[(0, 0)]` realizes the
exact count `1 * 1 = 1` inside `[0, 1²)²`. -/
theorem inside_1_exact_card :
    ∃ l : List (Nat × Nat), l.Nodup ∧ l.length = 1 * 1 ∧ ∀ p, p ∈ l ↔ Inside 1 p := by
  refine ⟨[(0, 0)], ?_, rfl, ?_⟩
  · rw [List.Nodup]
    exact List.Pairwise.cons (fun _ h => nomatch h) List.Pairwise.nil
  intro ⟨x, y⟩
  constructor
  · intro h
    simp only [List.mem_singleton] at h
    rw [h]
    exact ⟨by decide, by decide, cold_1_0_0⟩
  · rintro ⟨hx, hy, _⟩
    have hx0 : x = 0 := by omega
    have hy0 : y = 0 := by omega
    subst hx0
    subst hy0
    simp

/-- Negative `GridConjecture` check directly referencing the compared disproof. -/
theorem not_grid_conjecture_check : ¬ GridConjecture :=
  grid_false

end Wythoff.Sanity
