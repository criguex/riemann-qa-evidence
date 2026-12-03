Spanish original: [RESULTADOS.md](RESULTADOS.md). Translated with AI assistance; if they differ, the Spanish original prevails.

# TC011-lean · Results

Pre-registration: [prereg/TC011-lean-guardian-axiomas.md](../../prereg/TC011-lean-guardian-axiomas.md), commit `909827a`, made before writing the guard and the mutants. Guard and mutants: commit `3fe256d` ([guardian.py](guardian.py), SHA-256 `5f57f450…6a39`; `lean/mutantes/M1…M8`, with their SHA-256 in `evidence/TC011-lean/TC011-lean.run.json`). Mutant M8 fixed before running (see Declarations).

Run on 2026-11-25 from 07:32 UTC, in a Linux x86_64 cloud container (4 shared vCPU), with Lean 4.36.0 (`611c117`), its `leanchecker` (SHA-256 `2b2ff088…8798`) and Mathlib `v4.36.0` (`fc4f59e`, official cache). An AI assistant (Claude) ran it at Cristian Guerra's request, with `tools/evidencia.py`; the evidence is in `evidence/TC011-lean/`. All receipts say `cambios_sin_commit: false`.

| Receipt | What it runs | Code | Duration |
|---|---|---|---|
| `TC011-lean-lake` | `lake -d lean build` (full library) | 0 | 4.39 s |
| `TC011-lean` | guard: baseline (4 files) and M1–M8 | 0 (controls respond) | 79.01 s |
| `TC011-lean-L1` | `lake env leanchecker -v RH` | **139** | 3.67 s |
| `TC011-lean-L1-diag` | unregistered diagnosis of L1 | 0 | 16.19 s |
| `TC011-lean-L2` | `lake env leanchecker -v --fresh RH`, cap 120 min | 0 | 652.2 s |
| `TC011-lean-L2-conteo` | unregistered diagnosis: how many constants `RH` imports | 0 | 2.71 s |

## Declarations

- **Smoke tests before the run.** (1) The guard was tried on a smoke-test file outside the repo; that uncovered a parsing error when a declaration has no axioms (the name came out as `Humo.dos ::`), fixed before the commit. (2) M3, M6 and M8 were compiled once with `lake env lean` to check that each mutant is what it claims to be. That showed their `#print axioms` before the run: M3 and M6 depend on an auxiliary axiom `…._native.native_decide.ax_1_1`, and M8 «does not depend on any axioms». No prediction was changed (they were committed in `909827a`).
- **M8 fixed before running.** My first version had a syntax error (`addDecl <| .thmDecl` followed by `{…}` on another line): it did not compile and would have died by the compiler, not by what was meant to be planted. Parentheses were added. It is the version committed in `3fe256d`.
- **The prediction of the `native_decide` axiom name was from memory and failed:** I registered «`Lean.ofReduceBool` is expected (maybe `Lean.trustCompiler`)»; in Lean 4.36 an auxiliary axiom appears for each use (`M3.sigma_5040_nativo._native.native_decide.ax_1_1`). The verdict (KILLED) does not change, because the guard accepts a whitelist of three axioms; it does not look for a forbidden one.
- **The guard does not run on the repo file**, but on a copy in a temporary folder (the session's scratchpad) with the epilogue at the end, compiled as module `Guardian.F<i>`. That folder is not in the repo; the JSON keeps the SHA-256 of each file and of each `.olean` that went through leanchecker.
- **L1 did not come out as predicted** and is published as is. The diagnoses `TC011-lean-L1-diag` and `TC011-lean-L2-conteo` were not registered.
- **The same guard** (SHA-256 `5f57f450…6a39`) did the audit of TC001 (`TC001-axiomas`) and of TC002 (`TC002-axiomas`).

## Baseline and mutants (WAR)

GA = axiom guard (whitelist: propext, Classical.choice, Quot.sound). GB = leanchecker on the `.olean` of the same copy. Data from `TC011-lean.json`.

| | What was planted | Prediction GA / GB / combined | Observed GA | Observed GB | Combined | Verdict |
|---|---|---|---|---|---|---|
| LB | nothing (`ZetaCriticalLine`, `Fronteras`, `VonKoch_Robin`, `RH.lean`; 17 + 14 + 1 + 0 declarations) | PASS / PASS / PASS | PASS (all 4) | PASS (all 4) | PASS | PASS, as predicted |
| M1 | `axiom fake_rh : RiemannHypothesis` + lemma + transitive theorem | KILLED / PASS / KILLED | KILLED: `fake_rh` in the 3 declarations, including `M1.transitivo`; also `fake_rh` has type `RiemannHypothesis`. Code 0 | PASS | KILLED | KILLED, as predicted |
| M2 | `sorry` in `rhClay_iff` | KILLED / PASS / KILLED | KILLED: `sorryAx` in `RH.rhClay_iff`. Code 0, only the warning «declaration uses `sorry`» | PASS | KILLED | KILLED, as predicted |
| M3 | σ₁(5040) = 19,344 with `native_decide` | KILLED / KILLED (low confidence) / KILLED | KILLED: `M3.sigma_5040_nativo._native.native_decide.ax_1_1`. Code 0 | **PASS** | KILLED | KILLED, as predicted; GB's prediction failed |
| M4 | ½ → ⅓ in `RHPlan` | KILLED / does not apply / KILLED | KILLED: code 1, two «Type mismatch» errors in `rhPlan_iff` (lines 39 and 41) | does not apply | KILLED | KILLED, as predicted. Rejection = it changed, not that it is false |
| M5 | a comment | PASS / PASS / PASS | PASS (17 declarations) | PASS | PASS | PASS, as predicted (control) |
| M6 | lying `implemented_by` + `native_decide` ⟹ `False` | KILLED / KILLED (low confidence) / KILLED | KILLED: `M6.falso._native.native_decide.ax_1_1`. Code 0: **a theorem of type `False` compiled** | **PASS** | KILLED | KILLED, as predicted; GB's prediction failed |
| M7 | `rhPlan_iff : RHPlan ↔ RHPlan` (weakened statement) | PASS / PASS / SURVIVED | PASS | PASS | PASS | **SURVIVED, as predicted** |
| M8 | `M8.falso : False := True.intro` added bypassing the kernel | PASS / KILLED / KILLED | PASS: `#print axioms` says «does not depend on any axioms». Code 0 | KILLED: «(kernel) declaration type mismatch, 'M8.falso' has type True but it is expected to have type False» | KILLED | KILLED, as predicted (only GB sees it) |

WAR score: **6 of 7 mutants killed** (M1, M2, M3, M4, M6, M8). The survivor, M7, is the one that was predicted. Predictions: 12 of 12 for GA, 10 of 12 for GB (M3 and M6 failed, both low confidence) and 12 of 12 for the combined verdict.

### Classification of what gets through unseen

| Case | Class | Why |
|---|---|---|
| M7 passes GA and GB | **Blind spot, design limit** | Neither guard looks at what the statement says: a theorem with the right name and a trivial statement passes clean. Comparing statements against a fixed reference would catch it (what Comparator does). Not implemented here: pending |
| M1, M2, M3, M6 pass GB | A design limit of GB, not a failure | For the kernel an `axiom` is a valid declaration, and `sorryAx` and the `native_decide` axioms are axioms. GA covers that |
| M8 passes GA | A design limit of GA, not a failure | `True.intro` uses no axioms. GA trusts that what is in the environment went through the kernel; GB puts it through again |

## Controls

| | What | Should respond | Observed | Verdict |
|---|---|---|---|---|
| K1 | Baseline | GA and GB PASS on the 4 files, and `lake build` code 0 | So it was (`TC011-lean-lake`: code 0) | Responds |
| K2 | No false alarm | M5 passes GA and GB | PASS and PASS | Responds |
| K3 | The two readings agree | Each `#print axioms` in the file has its pair in the epilogue, with the same axioms | They agree in the 11 files that compile (does not apply to M4) | Responds |

All three controls responded: the test is **valid**.

## Second checker on the compiled library

| | Prediction | Observed | Verdict |
|---|---|---|---|
| L1 · `leanchecker RH` | code 0 | **code 139 (SIGSEGV)**, no output, in 3.67 s | **Does not hold** |
| L2 · `leanchecker --fresh RH` | code 0 (cap 120 min) | code 0 in 652.2 s («replaying RH with --fresh»), with `nice -n 10` | Holds |

**Diagnosis of L1 (unregistered, `TC011-lean-L1-diag`).** With the prefix `RH`, leanchecker replays the four modules `RH`, `RH.Defs.ZetaCriticalLine`, `RH.Defs.Fronteras` and `RH.Equiv.VonKoch_Robin` in parallel: it ended with 139 both times. With each module separately: code 0 for the three that have declarations (`RH.lean` has none, and leanchecker does not allow asking for it alone without the prefix). The stack was 8192 KB. The cause is **not confirmed**; what was observed points to leanchecker's multi-module mode, not to the library, which passes module by module and in GB.

**Size of L2 (unregistered, `TC011-lean-L2-conteo`).** The `RH` environment imports 501,208 constants from 5463 modules (Lean and its library, Mathlib's dependencies, Mathlib and the `RH` modules). L2 replayed all of them in the kernel, starting from an empty environment, and accepted them. That checks the proofs, not the list of axioms that `#print axioms` reads from the `.olean` (see below).

## Unpredicted observations (recorded without interpretation)

- **In Lean 4.36, `native_decide` leaves an auxiliary axiom for each use** (`<theorem>._native.native_decide.ax_1_1`), instead of `Lean.ofReduceBool`. A guard with a blacklist (`Lean.ofReduceBool`, `sorryAx`) would have let it through; with a whitelist, it does not. And since it is an axiom, leanchecker accepts it.
- **Two theorems of type `False` compiled with code 0**: M6 (an auxiliary axiom in `#print axioms` gives it away) and M8 (`#print axioms` says it uses no axioms; only leanchecker catches it). The exit code alone detects neither. GA and GB together caught all mutants except M7.
- **`sorry` compiles with code 0** (M2): it only leaves a warning. «It compiles» is not «it is proved».
- **The hypothesis-type check flagged M1** by a second route: `fake_rh` has type `RiemannHypothesis`.
- **`lake build` reuses what is already compiled:** in `TC011-lean-lake` the three modules say «Replayed» (they were compiled in `TC001-lake2` and `TC002-lake`); only `RH` was compiled there.

## What this shows and what it does NOT show

- **Shows:** the axiom guard catches a false axiom (transitively too), a `sorry`, `native_decide` and a changed statement that stops compiling, with no false alarm on a comment. leanchecker catches a declaration that bypassed the kernel, which the axiom guard does not see. Neither catches a weakened statement with the same name (M7).
- **Does NOT show:** anything about the truth of the Riemann hypothesis, nor that the rejected statements are false: M4 is rejected because it changed, not because «RH with ⅓» is false. Nor does it cover a byte change in an `.olean` or the Merkle root (the other half of TC-011, outside this test). The Mathlib axioms that `#print axioms` reads are the ones stored in its `.olean` (official cache), not recomputed here. It is not an independent reproduction: an AI assistant ran it.
