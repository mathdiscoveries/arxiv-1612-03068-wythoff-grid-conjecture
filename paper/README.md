# Programs of the paper

These are the programs of the paper, with the files they read and write. The Lean proofs are in the folder above and do not use them.

| Program | What it does | Named in | Time |
| --- | --- | --- | --- |
| `paper/compute.py` | Hermetic exact computation script for the (a, a) Wythoff Grid Conjecture refutation. | Sections 2, 3, 4 | 1 s |
| `paper/figures/make_hero_wythoff47.py` | Generate hero_wythoff47.png (two-panel compact hero figure for Wythoff a=47 refutation). | not named in the text | 2 s |
| `paper/figures/make_wythoff_mechanism.py` | Generate wythoff_mechanism.png (difference envelope & row-2187 diagonal obstruction). | not named in the text | 1 s |
| `paper/ouropen_emit.py` | Zero-dependency value emitter for hermetic `compute.py` scripts. | not named in the text | used by `compute.py` |

## What rests on a program

The paper's list of its claims ties no statement to a program.

## How to run

Go to the folder of a program and start it there with `python3`. The programs with a time were run so, in a fresh copy without their recorded output. They ended without an error and gave the recorded text files here again byte for byte. Pictures were not compared: they, their file sizes and their checksums depend on the drawing library.
They need Python 3 and matplotlib, numpy.

These files belong to the edition 2026-12-25-v4 of the paper.

## Checksums

`SHA256SUMS` lists every file here; check with `shasum -a 256 -c SHA256SUMS`. These files are copies that differ from the originals the paper was built with:

- `numbers.json`: the name of the file format is neutral and notes of the build are left out. SHA-256 of the original: `9fcd4ee148bca2c3820836ad3e2681ae9d3f64b555051d95c978c5a6d84336c9`; of this copy: `fcc731f02356ed013627556bd12249766ab5d5c2d16c3ce1b6617f71bfab0719`.
- `ouropen_emit.py`: internal names in comments and messages are neutral, and the output always goes beside the script. SHA-256 of the original: `f5a947a8a647e84e2a21dee47c8337de977d36fbbb3e87255c241f7c8753f99d`; of this copy: `941c61859267edf4387ad4a1dba83687dce4241a965b7f071ce4a191ed51f254`.
