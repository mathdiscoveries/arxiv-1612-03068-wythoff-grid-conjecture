/-
Copyright (c) 2026 Tyler B. Hughes. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: Tyler B. Hughes
-/
module

public import Wythoff

/-!
# Axiom Verification (`Wythoff.Verify`)

Audits the 19 explicitly listed public theorems in the import closure of
`Wythoff` (including the 5 compared theorems in `comparator.json`:
`Wythoff.grid_false`, `Wythoff.grid_exact`, `Wythoff.occupied_columns`,
`Wythoff.occupied_rows`, and `Wythoff.escape_pairs`) via `#print axioms`
(compiler-generated auxiliary theorems such as `*.eq_1`, public definitions,
and `Wythoff.Sanity` unit tests are not separately queried).
-/

#print axioms Wythoff.rule
#print axioms Wythoff.first
#print axioms Wythoff.diag_next
#print axioms Wythoff.carry
#print axioms Wythoff.pick_spec
#print axioms Wythoff.row_correct
#print axioms Wythoff.valid
#print axioms Wythoff.witness
#print axioms Wythoff.empty_row
#print axioms Wythoff.bound
#print axioms Wythoff.grid_false
#print axioms Wythoff.cold_swap
#print axioms Wythoff.board_mask
#print axioms Wythoff.second_witness
#print axioms Wythoff.escape_pairs
#print axioms Wythoff.occupied_columns
#print axioms Wythoff.occupied_rows
#print axioms Wythoff.same_column
#print axioms Wythoff.grid_exact
