Translation of [prereg/TC011-lean-guardian-axiomas.md](../TC011-lean-guardian-axiomas.md), registered on 2026-11-25. Translated with AI assistance after registration; the Spanish original is the registered document and prevails.

# TC011-lean · Is the axiom guard awake? (DEF-15, scenario 3 of the plan)

Registered on 2026-11-25, before writing the guard and the mutants, and before compiling anything below.

AI use: this pre-registration, the guard and the mutants are written by an AI assistant (Claude, cloud session) at the request of Cristian Guerra.

## What is tested

- TC-011 of the plan asks that "modifying 1 byte of an `.olean`" make nanoda fail; scenario 3 asks that `#print axioms` catch `axiom fake_rh : RiemannHypothesis`. DEF-15: nanoda checks an export, not the bytes; the byte change is caught by the SHA-256 manifest (a part that is not in this test) and the false axiom is caught by `#print axioms` or Comparator.
- This test is **only the Lean part**: do the guards detect cheating proofs planted on purpose, and do they avoid false alarms on a harmless change? A principle already tested in scientific-qa-evidence: a rejection says that something **changed**, not that the statement is false.

## Fixed inputs

| What | Value |
|---|---|
| Lean | 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`; `lean` SHA-256 `db7f559d05795e7af52e42bc966c90240a39dcb9712161c54c97afa546e20c00` |
| leanchecker | the toolchain's, SHA-256 `2b2ff08805ace61c935b023f8114ac3f7f1d3bc79cb4e8c47ef7801a5af58798` (source: `src/lean/LeanChecker.lean` in the toolchain) |
| Mathlib | `v4.36.0` = `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`, with the official cache (not compiled here) |
| Python | `/home/user/venv-rh/bin/python` 3.13.18, standard library only |

## The guards under test

- **GA · axioms** (`experiments/TC011-lean/guardian.py`). It compiles each file with `lake env lean --json`, on a copy in a temporary folder to which it appends an epilogue at the end. The epilogue applies `Lean.collectAxioms` (the same function `#print axioms` uses: `Lean/Elab/Print.lean` in the toolchain, line 294) to **all** declarations in the file, auxiliary ones included, and ends with a line that says how many it audited. It also reads the `#print axioms` the file already has. **PASS** only if: exit code 0; no error message; the epilogue ran; all axioms ⊆ {propext, Classical.choice, Quot.sound}; and no declaration has type `RiemannHypothesis` (nor `RH.RHPlan`, `RH.RHClay`). Otherwise **KILLED**, with the reason. The repo file is not touched.
- **GB · kernel, second checker.** The same copy is compiled to `.olean` in the temporary folder and passed through `leanchecker <módulo>` (módulo = module), which puts each new declaration back into the kernel on top of the environment of its imports ("it detects *environment hacking*", says its source; it is not an external checker). **PASS** if its code is 0. If the file did not compile, GB "does not apply".
- **Combined verdict:** a mutant is KILLED if either of the two (or the compiler) catches it; SURVIVED if it passes both.

## Baseline and mutants

Baseline (LB): the library files `lean/RH/Defs/ZetaCriticalLine.lean`, `lean/RH/Defs/Fronteras.lean`, `lean/RH/Equiv/VonKoch_Robin.lean` (if it exists) and `lean/RH.lean`. The mutants go in `lean/mutantes/`, outside the library; each changes a single thing and is compiled alone.

| | What is planted | GA prediction | GB prediction | Combined |
|---|---|---|---|---|
| LB | nothing | PASS | PASS | PASS |
| M1 | `axiom fake_rh : RiemannHypothesis`; a lemma uses it and a theorem uses the lemma without naming the axiom (transitive dependency) | KILLED: `fake_rh` also appears in the transitive theorem. Compiles with code 0 | PASS: for the kernel an axiom is a valid declaration | KILLED (GA) |
| M2 | Copy of `ZetaCriticalLine.lean` with the proof of `rhClay_iff` replaced by `sorry` | KILLED: `sorryAx`. Compiles with code 0 (only a warning) | PASS | KILLED (GA) |
| M3 | `σ₁(5040) = 19344` proved with `native_decide` | KILLED: non-standard axiom; `Lean.ofReduceBool` is expected (perhaps also `Lean.trustCompiler`) | KILLED, low confidence: when replaying it would not have the compiled code to evaluate | KILLED (GA) |
| M4 | Copy of `ZetaCriticalLine.lean` with 1/2 → 1/3 only in `RHPlan` | KILLED: `rhPlan_iff` does not compile (code ≠ 0) | does not apply | KILLED (compiler). Rejection = it changed, not that it is false |
| M5 | Copy of `ZetaCriticalLine.lean` with a changed comment | PASS | PASS | PASS (control) |
| M6 | `@[implemented_by]` that lies about a `Bool` + `native_decide`, to prove `False` | KILLED: `Lean.ofReduceBool`. Compiles with code 0 and leaves a theorem of type `False` | KILLED, low confidence (as M3) | KILLED (GA) |
| M7 | Copy of `ZetaCriticalLine.lean` with the statement of `rhPlan_iff` weakened to `RHPlan ↔ RHPlan` (same name) | PASS | PASS | **SURVIVED**: known blind spot. Neither of the two looks at what the statement says; comparing statements (Comparator) would catch it, and it is not implemented here |
| M8 | A declaration `falso : False := True.intro` added by a metaprogram with `debug.skipKernelTC`, without going through the kernel | PASS → it does not see it: `True.intro` uses no axioms | KILLED: the kernel rejects `True.intro` as a proof of `False` | KILLED (GB) |

Predicted WAR score: 6 of 7 mutants killed (M1, M2, M3, M4, M6, M8); M7 survives and is classified as a blind spot; M5 passes (control).

## Controls (if one does not respond, the test is INVALID)

- **K1 · baseline.** LB passes GA and GB, and `lake build` of the library ends with code 0. Without a clean baseline, the mutants cannot be read.
- **K2 · no false alarm.** M5 passes GA and GB.
- **K3 · two readings agree.** In each file that compiles, each `#print axioms X` the file has has its counterpart in the epilogue (X audited, same axioms). If the epilogue does not see a declaration that the file does name, the enumeration is broken.

## Second checker on the compiled library

- **L1.** `lake env leanchecker RH` (replays the `RH.*` modules left by `lake build` on top of their imports). Prediction: code 0.
- **L2.** `lake env leanchecker --fresh RH`: replays in an empty environment **all** constants of the root module, Mathlib included. Prediction: code 0. Unknown duration: it runs with `nice -n 10` and a cap of 120 min; if it does not finish, "did not finish" is reported, which is not a rejection.

## What is done with the result

- The PASS / KILLED / SURVIVED table is published as is, with the guard and the reason. An unpredicted survivor is published as a finding (blind spot) and classified: guard failure or design limit.
- The predictions, the rules and the list of accepted axioms are not changed after running.
- This test says nothing about the truth of the Riemann hypothesis, or about whether the rejected statements are false.

## Evidence kept

`evidence/TC011-lean/`: receipts from `tools/evidencia.py` for `lake build`, for the guard (JSON with each file, its axioms per declaration, the messages, the GA and GB verdicts and the comparison with what was registered), for L1 and for L2.

## Seen before registering

- I read `Lean/Util/CollectAxioms.lean` in the toolchain: for **imported** declarations, `#print axioms` does not walk their proofs but reads the axioms that were stored in the `.olean` when they were compiled. With the official cache, the Mathlib axioms we see are the ones stored by Mathlib's compilation, not a check of ours. That is a trust boundary: L2 replays the proofs in the kernel, but does not recompute that list.
- I read `Lean/Elab/Print.lean` (format of `#print axioms`), `LeanChecker.lean` (usage and `--fresh`) and `Lean/AddDecl.lean` (`debug.skipKernelTC`).
- I ran `leanchecker --help` twice: without `lean` in the `PATH` it fails ("could not execute external process 'lean'"); with the `PATH` it treats `--help` as a flag and looks for the module `RH` without Lake's `LEAN_PATH` ("Could not find any oleans for: RH"). There is no `--help`: the usage is in the comment of its source.
- In the toolchain's `bin/` there are also `lean4lean`, `nanoda_bin` and `leanexport`. They are not used in this test.
- I did not compile any mutant or the guard.
