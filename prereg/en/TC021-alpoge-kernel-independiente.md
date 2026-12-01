Translation of [prereg/TC021-alpoge-kernel-independiente.md](../TC021-alpoge-kernel-independiente.md), registered on 2026-11-25. Translated with AI assistance after registration; the Spanish original is the registered document and prevails.

# Test TC021 · Alpöge's proof: replay on independent kernels

Registered on 2026-11-25, **before the full build exists** (B1 is still on war). The smoke tests of the tools, with a small project that only uses Mathlib, are declared at the end with their times and RAM.
The readable version is in [`features/alpoge/14-kernel-independiente.feature`](../../features/alpoge/14-kernel-independiente.feature). Order and commands: [`docs/PLAN-fase-build.md`](../../docs/PLAN-fase-build.md).

AI use: designed, written and to be run by an AI assistant (Claude Code, Opus 5.5, subagent on Cristian's MacBook, with ssh to the Mac mini and to war) at the request of Cristian Guerra. **It is not an independent reproduction.**

## What is checked

That what `Main` proves is accepted by kernels other than the one that compiled it. The closure of the 5 theorems of `Main` (every constant they depend on, with its type and its value) is exported with lean4export and replayed on three checkers, plus Lean's own `leanchecker --fresh` on the `.olean` files. **First**, the brief's control: the kernel has to **reject** a mutated export.

## The tools, and how independent they are

| Checker | What it is | Reads | Independent of Lean's kernel? |
|---|---|---|---|
| L0 · `leanchecker --fresh Main` | Lean v4.33.1's C++ kernel, from an empty environment | The `.olean` files | No: it is the same kernel that compiled. It serves as a reference |
| L1 · `ReplayExport.lean` | Lean's C++ kernel (`Environment.replay`), from the export | The export, with lean4export's `Export.Parse` parser | No: same kernel; the input changes (export instead of `.olean`) |
| N · nanoda (`nanoda_lib` `0da9f98`, v0.4.32) | Kernel written in Rust by another person | The export, with its own parser | **Yes**, except that it shares the input: lean4export's export |
| L4L · lean4lean `--import` (branch `arena-v4.33.0`, `f38a450`) | Kernel in Lean; its README says it is "derived directly from the C++ implementation … not really an independent implementation" | The export, with **the same** `Export.Parse` as L1 and Comparator | Partial: other code, same design and same parser as L1 |

The brief's lesson applied: "three kernels" are not counted. There is **one** truly independent one (nanoda) and one partial (lean4lean). con-leche and con-ron (Lean FRO, "Lean now ships with verified kernels", October 2026) are **not** used here: they come with Lean versions later than v4.33.1 and I did not check whether they read this export; moreover con-ron is a translation of con-leche, so they would not be two independent ones either. It is left pending (TC021-c).

### Versions for Lean v4.33.1

No tool has a version for v4.33.1 (the brief said «solo hay rc2, 4.34.0 y 4.35.0», "there are only rc2, 4.34.0 and 4.35.0"; in fact there are `v4.33.0` tags of lean4export and Comparator, and the `arena-v4.33.0` branch of lean4lean). The v4.33.0 version is used and **only** its `lean-toolchain` is changed to `v4.33.1`: Lean rejects an `.olean` from another githash, so a tool that reads the B1 `.olean` files has to be compiled with the same Lean. lean4lean `arena-v4.33.0` brings Batteries `4488d40`, the same as Alpöge's manifest. nanoda does not depend on the Lean version, but on the export format: lean4export v4.33.0 writes format 3.1.0 and nanoda accepts 3.1.0 to 3.2.0 (exclusive). Everything is installed with `experiments/TC021/herramientas.sh`.

## Fixed inputs

- The B1 tree on war (Lean `v4.33.1`, Mathlib `0df444a` from the cache, project compiled from source). TC021 runs only if B1 ended with H1 and H2 in PASS.
- The tools above, compiled **on war** with `herramientas.sh` (the SHA-256 of the binaries go to the receipt). On the Mac mini the same versions stay installed for the smoke tests and for small controls.
- `mutate_export.py` from `scientific-qa-evidence` (`kernel_validation`, commit `d815cd9`, SHA-256 `6c8712ea…ac77`), copied into `experiments/TC021/` with a single change: `--target` and `--wrong` (by default, the previous ones).
- `mutar_export_flujo.py`: the same mutation, reading the export as a stream. It is needed because `mutate_export.py` loads the whole export into memory. It is verified against `mutate_export.py` on the small export (equal records).
- `ReplayExport.lean` from `kernel_validation` (SHA-256 `1e8427a0…6b`), adapted to v4.33.1 (`Environment.replay` instead of `Kernel.Environment.replay`, which is from v4.34; `Quot.mk`, `Quot.lift` and `Quot.ind` are removed from the map, as Comparator does) and reading the file as a stream.
- `KernelFixture.lean` (`target : 0 = 0 := rfl` and `wrong : True := True.intro`), the same as in the original control.
- nanoda configuration: allowed axioms `propext`, `Classical.choice` and `Quot.sound`, `unpermitted_axiom_hard_error: true`, extensions `Nat` and `String`, `print_axioms: true`, 4 threads.

## Steps and predictions

| Id | What | Prediction | Confidence |
|---|---|---|---|
| K0 | Fixture control, on war: export of `target` and `wrong`, `mutate_export.py` (no behavior changes), and the base and the mutant through N, L4L and L1 | All three **accept** the base and **reject** the mutant (N: code ≠ 0; L4L: "declaration type mismatch"; L1: `LEAN_KERNEL_REJECT … type mismatch`) | 0.95 |
| X | `lean4export Main -- <los 5 teoremas>` (the 5 theorems; the closure) | Ends with 0. Size: see the estimate | 0.8 |
| K1 | Control on the real export: `mutar_export_flujo.py --target riemannHypothesis --wrong LFunction_ne_zero_of_half_lt_re` (same record kind, another theorem type) | N, L4L and L1 **reject** the mutant with a type error in `riemannHypothesis` | 0.9 |
| H1 | N on the base | Accepts (`Checked N declarations with no errors`) and its printed axioms are the three allowed ones | 0.75 |
| H2 | L4L `--import` on the base | Accepts (`checked N declarations`) | 0.65 (time and memory; it is the slowest of the three in the smoke test) |
| H3 | L1 on the base | `LEAN_KERNEL_ACCEPT` | 0.8 |
| H4 | L0 `leanchecker --fresh Main` | Code 0 | 0.75 |
| R | Memory | None dies for lack of memory in WSL (30 GB visible) | 0.6 |
| M | Measurement | Size of the export, declarations counted by each checker, time and RAM of each step. They are compared with the third-party figure "nanoda checked 1,484,729 declarations" (Waterloo), with no prediction | — |

If K0 or K1 do not respond (a kernel accepts a mutant), that checker does not count in this run and it is published as such. If a checker **rejects** the base, it is a finding and is published before anything else, with the message and the declaration; "rejecting is not refuting": it may be a limit of the checker (for example, an extension it does not support), and it is investigated before concluding.

## Estimate (from the smoke tests, below)

- **Export:** on the Mac mini, the closure of two theorems (52,688 declarations) weighed 362 MB, about 6.9 KB per declaration; the whole environment of `import Mathlib`, cut at 29 min, had 664,810 declarations in 5.92 GB (8.9 KB per declaration). The closure of the 5 theorems of `Main` is not known until TC017 (step M). **If there are 1.5 million declarations, the export weighs 10 to 14 GB**; the whole environment of `Main`, about 20 GB. Compressed with `zstd` (the NDJSON repeats a lot) 1 to 3 GB is expected, which is what would have to be moved from war to the Mac mini.
- **It is not moved to the Mac mini.** The RAM of the three checkers grew with the export: 0.74 GB (N), 0.74 GB (L4L) and 2.0 GB (L1) for 52,688 declarations. Linearly, for 1.5 million that is about 20 GB **each**: they do not fit in the 16 GB of the Mac mini shared with another agent. That is why TC021 runs entirely on war, one after another.
- **Time on war:** export 30 to 90 min; N 10 to 60 min (7.8 s in the smoke test, with 4 threads); L4L 1 to 4 h (47.6 s in the smoke test, one thread); L1 1 to 2 h (96 s); L0 1 to 3 h (TC011 L2: 501,208 constants in 652 s). Total: **4 to 10 h**, plus the controls.
- **Disk on war:** the export (10 to 20 GB) plus the base and the mutant of control K1 (two more copies of the same size): **up to 60 GB**. The normalized base and mutant are deleted when K1 finishes (their SHA-256 stay in the receipt); the original export is kept compressed.

## Rules

- Order: K0, X, K1, H1, H2, H3, H4. K1 goes **before** the bases: a kernel that accepts the mutant cannot count as an acceptance.
- Each checker with `/usr/bin/time -v` and `timeout` (24 h for L4L and L0, 12 h for the others). A `timeout` is INFRA, not a verdict.
- Before each step the free RAM of WSL is checked; if there are less than 3 GB free, it waits.
- If something crashes, it is repeated with another id and this is declared. The predictions are not adjusted after seeing results.

## What this does NOT show

- That the proof is correct in a mathematical sense: it says that the checkers accept the exported closure of the 5 theorems. What is not in the closure (code that `Main` does not use) is not checked here; that is TC017 and TC020.
- That nanoda, lean4lean or Lean's kernel are correct. If all three accept, an error would have to be in all three, or in the export that N, L4L and L1 share (L0 reads the `.olean` files directly).
- That the statements say what they should (TC018 and TC019).
- An AI runs it: it is not an independent reproduction.

## Seen before registering (smoke tests on the Mac mini, not registered runs)

Mac mini (M2 Pro, 10 cores, 16 GB, macOS 26.2), `LEAN_NUM_THREADS=4`, with another agent using the machine. Project `~/Projects/fase-build-humo/proyecto` (APFS clone of `~/Projects/tc022a-lean/B`, Mathlib `0df444a` compiled from source), module `Humo`: `import Statements`, `humo_rh_iff : RiemannZetaZerosOnLine ↔ RiemannHypothesis := Iff.rfl` and `humo_zeta_dos : riemannZeta 2 = π² / 6 := riemannZeta_two`. Script: `experiments/TC021/humo_macmini.sh`. Wall time and max RSS (`/usr/bin/time -l`):

| Step | Result | Time | Max RSS |
|---|---|---|---|
| Fixture export (`target`, `wrong`) | 212 records, 12,437 bytes | 2.5 s | 0.91 GB |
| Export of `Humo` (2 theorems and their closure) | 6,716,216 lines, 362 MB, 52,688 declarations | 148.8 s | 5.17 GB |
| `mutate_export.py` (fixture) | `MUTATED_TYPE_MISMATCH` | 0.3 s | 0.02 GB |
| `mutate_export.py --target humo_rh_iff --wrong humo_zeta_dos` | `MUTATED_TYPE_MISMATCH` | 273.7 s | 4.80 GB |
| `mutar_export_flujo.py`, the same | Records equal to those of `mutate_export.py` in base and mutant (fixture and `Humo`) | 79.9 s (with the comparison) | 0.09 GB |
| N, fixture base / mutant | Accepts (18 declarations) / **rejects**: code 101, `assertion failed: self.def_eq(u, v)` | 0.4 s / 0.0 s | 0.003 GB |
| L4L, fixture base / mutant | Accepts (9) / **rejects**: code 1, "declaration type mismatch" (with `PANIC … invalid environment extension` warnings when printing) | 4.1 s / 0.2 s | 0.06 GB |
| L1, fixture base / mutant | `LEAN_KERNEL_ACCEPT` / **`LEAN_KERNEL_REJECT`**, code 2 | 7.8 s / 1.7 s | 1.31 GB |
| N, `Humo` base / mutant | Accepts (54,722 declarations; axioms: the three) / **rejects**, code 101 | 7.8 s / 7.8 s | 0.74 GB |
| L4L, `Humo` base / mutant | Accepts (52,685) / **rejects**, code 1 | 47.6 s / 47.6 s | 0.74 GB |
| L1, `Humo` base / mutant | Accepts / **rejects**, code 2 | 96.3 s / 95.6 s | 2.02 GB |
| Export of the **whole** environment of `Statements` (`import Mathlib`) | Cut by me at 29 min (the Mac mini started to use swap): 5.92 GB and 664,810 declarations written | > 29 min | 6.4 GB |

Notes from the smoke test:
- The first version of `ReplayExport.lean` did not compile with v4.33.1 (v4.34 API) and the step gave code 1 in all four cases; it was adapted and run again (the L1 rows are from the adapted version).
- N and L4L count the same declarations differently (54,722 and 52,685).
- `herramientas.sh` was tested in full in a new folder on the Mac mini: it gave byte-for-byte identical binaries (lean4export, comparator, lean4lean and `axiomas-entorno`) to those installed by hand, except `nanoda_bin`, which does not come out the same between two Rust compilations in different folders.
- I did not export or check anything from Alpöge's tree.
