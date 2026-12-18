# Formalization Scope and Barriers

## Formalized Claims

- **5 of 5 compared theorems** in `Challenge.lean`, `Solution.lean`, and `comparator.json` (`Wythoff.grid_false`, `Wythoff.grid_exact`, `Wythoff.occupied_columns`, `Wythoff.occupied_rows`, and `Wythoff.escape_pairs`): unconditionally refute the General Grid Conjecture (`arXiv:1612.03068v2`, Section 4, bullet 2) at `a = 47` (`47² = 2209`) and establish the exact in-box count `2207` (`47² - 2`), the exact omitted rows and columns (`2187` and `2203`), and the escaping cold positions `(2187, 2209)` and `(2203, 2224)` in pure-kernel Lean 4 (`v4.35.0`, `import Std` only, zero Mathlib dependency), with zero `sorry` in `Solution.lean` and the library modules outside `Challenge.lean`, zero `native_decide`, zero custom axioms, and zero external-theorem hypothesis parameters.
- **Exact statement preservation:** `Wythoff.Cold`, `Wythoff.Inside`, `Wythoff.GridConjecture`, and all 5 compared theorem signatures in `Challenge.lean` and `Wythoff/Defs.lean` are byte-identical to the archived standalone source `GridExact.lean` (`sha256: da780c68724383ee14b4d65ec43b9d6bbd9d559d80582cee76e9413e4eafd3e2`), so no statement refactor or translation bridge is required (`Iff.rfl`).

## External Hypotheses and Unformalized Main Claims

- **External hypotheses in `Challenge.lean`:** 0.
- **Unformalized main claims:** 0 (every main theorem claimed by this Lean package is formalized and compared).

## Scope Notes

1. **Parameter scope (`a = 47` only in Lean):** The Lean theorems establish the counterexample and exact board structure at `a = 47` (which suffices to prove `¬Wythoff.GridConjecture`). Minimality across `a = 1, ..., 46`, additional counterexamples (`a = 81, 89, 91` for `a ≤ 100`), and the Section 3.2 cyclic algorithm for power-of-two parameters `a = 2^b` lie outside the formalized Lean claims and are not proved in this package.
2. **Existential formulation of `Wythoff.grid_exact`:** `Wythoff.grid_exact` asserts existence (`∃ l : List (Nat × Nat), l.Nodup ∧ l.length = 2207 ∧ ∀ p, p ∈ l ↔ Inside 47 p`); the exact omitted rows and columns (`2187`, `2203`) and escaping pairs (`(2187, 2209)`, `(2203, 2224)`) are stated non-existentially in `Wythoff.occupied_columns`, `Wythoff.occupied_rows`, and `Wythoff.escape_pairs` (with symmetric twins following by `Wythoff.cold_swap`).
3. **Related conjectures in `arXiv:1612.03068v2` Section 4:** Bullet 1 (the 3D Sierpinski Sponge Conjecture) was settled by Yanxi Li and Wen Wu (*Fractals* 29(3):2150061, 2021, doi:`10.1142/S0218348X21500614`, `arXiv:2008.03503v2`), whose source TeX does not study or resolve Bullet 2 (the Grid Conjecture). Bullets 3 and 4 of Section 4 (Asymptote Conjecture and Cyclic Games Conjecture) are outside the scope of this formalization.
4. **Source editions and background citations:** Definitions and section references follow `arXiv:1612.03068v2` (source TeX and PDF read directly) and `arXiv:2008.03503v2` (source TeX read directly). Éric Duchêne and Sylvain Gravier (*Geometrical extensions of Wythoff's game*, *Discrete Mathematics* 309(11):3595–3608, 2009, doi:`10.1016/j.disc.2007.12.089`) is cited indirectly via `arXiv:1612.03068v2` as geometrical Wythoff background (full text unread).
5. **Queued future hardening (general-`a` structural lemmas):** The companion manuscript's general-`a` structural lemmas — row/column uniqueness and partner existence, diagonal fixed-point classification (`Cold a x x ↔ x < a`), and the even-deficit parity law (`D_a ∈ 2 ℤ_{≥0}`) — have no irreducible formalization barrier (all are self-contained standard-library Lean 4). They are not yet included in this release's 5 compared `a = 47` theorems and are queued for pure-kernel Lean 4 formalization and comparison in a subsequent revision of this package.
