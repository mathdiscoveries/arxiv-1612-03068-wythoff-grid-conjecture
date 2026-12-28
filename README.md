# Wythoff (Lean 4.35.0, Standard Library Only)

> **Disclosure:** Generated and mechanically checked by AI systems, with an automated statement-fidelity assessment (`5` of `5` compared theorems exact, `3` of `3` specification definitions exact, `0` blocking reds). No human mathematician has yet refereed the proof.

Standalone Lean 4 (`v4.35.0`, `import Std` only, zero Mathlib dependency) formalization refuting the **General Grid Conjecture** (§4, bullet 2) of Shubham Aggarwal, Jared Geller, Shuvom Sadhuka, and Max Yu, *Generalized Algorithm for Wythoff's Game with Basis Vector $(2^b, 2^b)$* ([arXiv:1612.03068v2](https://arxiv.org/abs/1612.03068v2), submitted 2016-12-09, revised 2017-02-15; Zbl `arXiv:1612.03068`) at parameter $a = 47$ ($47^2 = 2209$).

## Mathematical Statement (`arXiv:1612.03068v2`, Definition 3.1 & Section 4, bullet 2)

Let $a \ge 1$ be a positive integer. In the $(a, a)$ Wythoff game (Definition 3.1), two players play normal-play impartial moves on ordered heap pairs $(x, y) \in \mathbb{N}^2$ (with zero allowed), removing any positive number of stones from one heap or any positive multiple of $a$ stones from both heaps simultaneously without making either heap negative.

- **`Wythoff.Cold`**: an ordered pair $(x, y) \in \mathbb{N}^2$ is *cold* (a $\mathcal{P}$-position) if and only if every legal move leads to a non-cold position.
- **`Wythoff.Inside`**: $(x, y)$ satisfies `Inside a (x, y)` if and only if $x < a^2$, $y < a^2$, and `Cold a x y`.
- **`Wythoff.GridConjecture`**: for every positive integer $a$, there exists a duplicate-free list of ordered pairs of length $a^2$ whose elements are precisely the pairs satisfying `Inside a`.

**Compared Theorems (5 of 5 in `Challenge.lean` / `Solution.lean` / `comparator.json`):**

1. **`Wythoff.grid_false`**: `¬GridConjecture` — refutes the General Grid Conjecture at $a = 47$.
2. **`Wythoff.grid_exact`**: existence of a duplicate-free list of length $2207$ ($47^2 - 2$) whose elements are precisely the ordered cold positions in $[0, 47^2)^2$ (`Inside 47`).
3. **`Wythoff.occupied_columns`**: for every $y \in \mathbb{N}$, `(∃ x, Inside 47 (x, y)) ↔ y < 2209 ∧ y ≠ 2187 ∧ y ≠ 2203`.
4. **`Wythoff.occupied_rows`**: for every $x \in \mathbb{N}$, `(∃ y, Inside 47 (x, y)) ↔ x < 2209 ∧ x ≠ 2187 ∧ x ≠ 2203`.
5. **`Wythoff.escape_pairs`**: `Cold 47 2187 2209 ∧ Cold 47 2203 2224` on the unrestricted board $\mathbb{N}^2$ (with symmetric twins `(2209, 2187)` and `(2224, 2203)` following by `Wythoff.cold_swap`).

All 5 compared theorems are proved in `Solution.lean` and the `Wythoff` library modules outside `Challenge.lean` with zero `sorry`, zero `native_decide`, and standard axioms `[propext, Classical.choice, Quot.sound]` only (by design of the Palomar Comparator interface, `Challenge.lean` intentionally holds `sorry` placeholders).

## Package Layout

- `Challenge.lean` — standalone specification (`Wythoff.Cold`, `Wythoff.Inside`, `Wythoff.GridConjecture`, and the 5 compared theorem statements, byte-identical to the archived standalone source `GridExact.lean`; holds the 5 intentional Comparator `sorry` placeholders).
- `Solution.lean` — re-exports `Wythoff` matching `Challenge.lean` for comparison via `comparator.json`.
- `comparator.json` — Palomar comparator configuration (`5` compared theorems, permitted axioms `[propext, Classical.choice, Quot.sound]`).
- `Wythoff.lean` — root library barrel (`Wythoff.Defs` and `Wythoff.Proof`).
- `Wythoff/Defs.lean` — definitions `Cold`, `Inside`, and `GridConjecture` verbatim as in `Challenge.lean`.
- `Wythoff/Proof.lean` — verified bitset recurrence (`State`, `row`, `step`, `run`, `valid`), pure-kernel bitset evaluations via `decide +kernel` (`witness`, `board_mask`, `second_witness`), symmetry (`cold_swap`), and proofs of all 5 compared theorems.
- `Wythoff/Verify.lean` — `#print axioms` audit for the 19 explicitly listed public theorems in the import closure of `Wythoff` (compiler-generated auxiliary theorems such as `*.eq_1`, public definitions, and `Wythoff.Sanity` unit tests are not separately queried).
- `Wythoff/Sanity.lean` — binder-inhabitation check (`occupied_axes_binder_inhabited`) and concrete affirmative and negative unit tests for `Cold`, `Inside`, and `GridConjecture`.
- `Wythoff/BARRIERS.md` — formalization scope notes (`0` external hypotheses, `0` unformalized main claims).
- `formalization.yaml`, `CITATION.cff`, `.zenodo.json`, `LICENSE`, `.github/workflows/palomar-preflight.yml`.

## Scope and Prior-Work Notes

- **Scope of Lean claims:** The Lean theorems settle the counterexample and exact in-box count `2207` at $a = 47$ (including missing axes `2187`, `2203` and escaping pairs `(2187, 2209)`, `(2203, 2224)`). Minimality across $a = 1, \dots, 46$, additional counterexamples ($a = 81, 89, 91$), and the §3.2 cyclic algorithm for powers of two $a = 2^b$ lie outside the formalized Lean claims.
- **Primary source of the conjecture:** Shubham Aggarwal, Jared Geller, Shuvom Sadhuka, and Max Yu, *Generalized Algorithm for Wythoff's Game with Basis Vector $(2^b, 2^b)$*, [arXiv:1612.03068v2](https://arxiv.org/abs/1612.03068v2) (submitted 2016-12-09, revised 2017-02-15; Zbl `arXiv:1612.03068`; source TeX and PDF read directly), Definition 3.1 and §4, bullet 2.
- **Related conjecture in §4 (Bullet 1 vs. Bullet 2):** Yanxi Li and Wen Wu, *Self-similarity of $\mathcal{P}$-positions of $(2n+1)$-dimensional Wythoff's game*, *Fractals* **29**(3):2150061 (2021), doi:`10.1142/S0218348X21500614`, [arXiv:2008.03503v2](https://arxiv.org/abs/2008.03503v2) — settles §4 bullet 1 (3D Sierpinski Sponge Conjecture); direct reading of its source TeX confirms it does not study or resolve bullet 2 (the Grid Conjecture).
- **Geometrical Wythoff background:** Éric Duchêne and Sylvain Gravier, *Geometrical extensions of Wythoff's game*, *Discrete Mathematics* **309**(11):3595–3608 (2009), [doi:10.1016/j.disc.2007.12.089](https://doi.org/10.1016/j.disc.2007.12.089) (cited indirectly via `arXiv:1612.03068v2`; full text unread) — background geometrical extensions of Wythoff's game cited for the $(a, a)$ Wythoff variant.
- **Verification status:** Mechanical Lean 4.35.0 kernel build, `#print axioms` check (`Wythoff/Verify.lean`), and automated statement-fidelity assessment (`5` of `5` compared theorems exact, `3` of `3` specification definitions exact, `2` of `2` footgun signoffs safe, `0` blocking reds). Independent Palomar Comparator verification takes place in the Palomar submission pipeline after submission.

## Building

```bash
lake build Wythoff Challenge Solution Wythoff.Sanity
lake env lean Wythoff/Verify.lean
```

## Prior Work and Antecedents

- **Shubham Aggarwal, Jared Geller, Shuvom Sadhuka, and Max Yu** (2016), *"Generalized Algorithm for Wythoff's Game with Basis Vector (2^b, 2^b)"* (`https://arxiv.org/abs/1612.03068v2`) — Primary source arXiv:1612.03068v2 (submitted 2016-12-09, revised 2017-02-15; Zbl arXiv:1612.03068; source TeX and PDF read directly): Definition 3.1 defines the (a, a) Wythoff game, Section 3.2 treats power-of-two parameters a = 2^b (unaffected by this refutation), and Section 4 bullet 2 poses the open Grid Conjecture refuted here at a = 47.
- **Yanxi Li and Wen Wu** (2021), *"Self-similarity of P-positions of (2n+1)-dimensional Wythoff's game"* (`https://doi.org/10.1142/S0218348X21500614`) — Fractals 29(3):2150061 (2021), arXiv:2008.03503v2 (source TeX read directly): settles Section 4 bullet 1 of arXiv:1612.03068v2 (the 3D Sierpinski Sponge Conjecture) and does not study or resolve bullet 2 (the Grid Conjecture).
- **Eric Duchene and Sylvain Gravier** (2009), *"Geometrical extensions of Wythoff's game"* (`https://doi.org/10.1016/j.disc.2007.12.089`) — Discrete Mathematics 309(11):3595-3608 (2009), doi:10.1016/j.disc.2007.12.089 (cited indirectly via arXiv:1612.03068v2; full text unread): background geometrical extensions of Wythoff's game cited for the (a, a) Wythoff variant.

Note: Checksums printed in the paper or companion dossier identify the audited source files as of that document's build. `READER_CHECKSUMS.json` maps each shipped file whose bytes differ from those digests to the copy supplied here: `reader_sha256` is the digest of the shipped file in this repository, `source_sha256` is the pre-export source digest before reader-copy edits, and `dossier_sha256` records the pre-edit dossier digest for Lean files whose comments changed after the dossier was built while their Lean code stayed identical. Verification receipts and fidelity manifests (`receipt.json`, `fidelity.json`) are reissued on recertification and do not carry `dossier_sha256` entries in `READER_CHECKSUMS.json` (and appear there only when reader-copy sanitization modifies them), so their digests can differ from the printed ones.
- A.S. Fraenkel, I. Borosh, "A generalization of Wythoff's game" ([doi:10.1016/s0097-3165(73)80005-6](https://doi.org/10.1016/s0097-3165(73)80005-6)).
