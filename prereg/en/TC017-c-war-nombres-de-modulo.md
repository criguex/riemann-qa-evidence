Translation of [prereg/TC017-c-war-nombres-de-modulo.md](../TC017-c-war-nombres-de-modulo.md), registered on 2026-11-30. Translated with AI assistance after registration; the Spanish original is the registered document and prevails.

# TC017-c · The war part for the third time: `axiomas-entorno` without the second bottleneck, and A3 with the lakefile options

Registered on 2026-11-30 (UTC), **after** stopping step A2 of `TC017-b` on war and before running `TC017-c`. It complements [TC017-alpoge-axiomas.md](TC017-alpoge-axiomas.md) and [TC017-b-war-axiomas-entorno-lineal.md](TC017-b-war-axiomas-entorno-lineal.md), which are not edited.

AI use: written and run by an AI assistant (Claude Code, Opus 5.5, subagent on Cristian's MacBook, with ssh to war and to the Mac mini) at the request of Cristian Guerra. **It is not an independent reproduction.**

## What happened in TC017-b (war)

`TC017-b` (task `AlpogeTC017b`, `lanzar_war_b.sh`, commit `ce4e6b5`) started on 2026-11-30 at 06:35 UTC, with `read_ahead_kb` at 128 (see TC017-b).

- **A1 finished** in 7.5 min (in TC017 it took 59 min; the difference is `read_ahead_kb`): the 5 theorems, `[propext, Classical.choice, Quot.sound]`, the same as in TC017.
- **A2 could not finish either.** `axiomas-entorno-b` imported `Main` in 335 s, counted 2,701,132 constants and built the graph (236,322,623 edges, 15 axioms) at 2,015 s, and then spent **more than 70 min** without writing anything, with about 10,000 minor page faults per second.
- **The cause, measured on the Mac mini:** `moduloDe` (the module of a constant) uses `env.header.moduleNames`, and in Lean v4.33.1 that is a function, not a field: `EnvironmentHeader.moduleNames header = header.modules.map (·.module)` (`Lean/Environment.lean`, line 182). **It builds an array with all modules on every call**, and `moduloDe` is called once per constant in each walk (counting by origin for each axiom, the closure, the generated modules, the count by origin and the dump). Measured with a walk over all constants: `getModuleIdxFor?` alone, 17 ms with 289,661 constants and 70 ms with 771,134; with `moduloDe`, 5,980 ms and 90,243 ms. `Main` has 186,200 modules: each call copies 186,200 pointers, and a walk over 2.7 million constants would take days.
- I stopped `axiomas-entorno-b` on 2026-11-30 at 08:29:31 UTC. **My error when stopping it:** the `pgrep -f` I used found four processes (the binary and, because of their command lines, also `/usr/bin/time`, `sellar.py` and `lake env`) and `kill -TERM` reached all four. That is why TC017-b's `a2_entorno.tsv` does not have the final lines (`# fin_s`, `# codigo_salida`) and `a2_entorno.time` was left empty; `codigos.txt` does say 143. `correr_b.sh` continued with A3, `copiadas` and `resumen`.

On the Mac mini it was not noticed because `Statements` has 10,499 modules and the smoke test fewer: with 186,200, the cost per call is 18 times larger and the number of calls 3.5 times.

## What changes

- **`experiments/TC017/axiomas-entorno-c/`**: a copy of `axiomas-entorno-b/` with **one more change**, in `main`, right after importing: `let nombresMod := env.header.moduleNames` (only once) and a local `moduloDe` that shadows the global one and uses that array (`match env.getModuleIdxFor? c with | some i => nombresMod[i.toNat]! | none => .anonymous`, the same as the global one). No other code change.
- **`experiments/TC017/guardian_b.py`**: a copy of `experiments/TC011-lean/guardian.py` that accepts `--opcion=<arg>` (repeatable) and passes those arguments to `lean` in the GA step. Nothing else. The original is not touched.
- **`experiments/TC017/correr_c.sh`**: a copy of `correr_b.sh`. The `a2_entorno` step uses `axiomas-entorno-c`; the `entorno` step stores the SHA-256 of its source and its binary and that of `guardian_b.py`; and there is **a new step, `a3b_guardian_opciones`**, after `a3_guardian`: `guardian_b.py` on the same three files with the options from Alpöge's lakefile (`-DautoImplicit=false -DrelaxedAutoImplicit=false -DmaxSynthPendingDepth=3 -Dpp.unicode.fun=true -DmaxHeartbeats=4000000 --tstack=400000`), in `$HOME/tc017-guardian-tmp-b`. The steps of `correr.sh` stay the same and in the same order; `resumen.py` does not change and does not read the new step.
- **`experiments/TC017/lanzar_war_c.sh`**: a copy of `lanzar_war_b.sh` with this pre-registration, `correr_c.sh`, `axiomas-entorno-c` and `guardian_b.py` as inputs, and `a3b_guardian.json` as a result. Id `TC017-c`, output `evidence/TC017-c/`, scheduled task `AlpogeTC017c`.

### Why the new step

In TC017, A3 gave an elaboration error in `CutMainCpt.lean` at line 862 (`norm_nonneg`: "Application type mismatch", `SeminormedAddGroup.toNorm` against `ContinuousLinearMap.hasOpNorm`) and, because of that error, `sorryAx` in 4 `…Cpt` declarations. B1-b compiled that same file without errors. The difference: `guardian.py` elaborates with `lake env lean`, which **does not apply** the `leanOptions` from Alpöge's lakefile (among them `maxSynthPendingDepth = 3`), and `lake build` does. The new step measures A3 with those options. A3 as is (without options) is still run and H7 is judged with it, as registered.

## Seen before this pre-registration

- Everything from TC017 and TC017-b (see their pre-registrations): A1 of both runs; A2 up to the graph (2,701,132 constants, 236,322,623 edges, 15 axioms; no names or recomputed axioms); all of TC017's A3: `Main.lean`, GA flags only `riemannHypothesis` (RH type) and GB PASS; `MainTheorems.lean`, GA flags only `rhOfAll` (RH type) and GB PASS; `CutMainCpt.lean`, the error at line 862 and `sorryAx` in `…block_growth_bound_of_compact_coefCpt`, `…germ_data_top_levelCpt`, `…germ_truncation_positiveCpt` and `…GT.germDataTopAll_of_partsCpt`. With that, H7 as registered **is already known to fail**. TC017's `copiadas`: "copied 21 declarations" in the B1-b log and 24 `…Cpt` theorems written by hand.
- **Diagnosis without a receipt (war, 2026-11-30 06:3x UTC):** the same `Guardian/F2.lean` that `guardian.py` built (the copy of `CutMainCpt.lean` with the epilogue), elaborated with the six options above: code 0, 0 errors, 82 declarations audited, no `sorryAx` (75 with the three allowed axioms and 7 with only `propext`), in 15 s; without the options: code 1, the error at line 862 and `sorryAx` in 4. `leanchecker -v Guardian.F2` on the `.olean` elaborated with options: code 0 in 62 s.
- **Equivalence of `axiomas-entorno-c`, on the Mac mini** (binary `2d7c053d…dfd5`): with the same arguments, the JSON (without `segundos`) comes out identical to the original's on the K1 and K2 control, on `import Statements` (against `evidence/TC017-macmini-b/h6_cache.json`) and on `Mathlib.Logic.Basic`, `Mathlib.Topology.Basic` and `Mathlib.Analysis.Normed.Field.Basic`; the `Statements` dump has the same SHA-256 (`b64a60e5…432c`). `Statements` takes 94 s in total (the original, 926 s; the `-b`, 474 s).

## Predictions

Those of [TC017-alpoge-axiomas.md](TC017-alpoge-axiomas.md), **unchanged**, for A1, A2 and A3 (H1 to H5, H7, K3 and M). For the new step, A3-b, with what has already been seen:

| Id | What | Prediction | Confidence |
|---|---|---|---|
| H7b-1 | `Main.lean` and `MainTheorems.lean` with options | GA flags only the RH-type declaration of each (`riemannHypothesis`, `rhOfAll`), with no errors or non-allowed axioms; GB PASS | 0.9 |
| H7b-2 | `CutMainCpt.lean` with options | GA: code 0, 0 errors, 82 declarations, only allowed axioms; GB PASS | 0.9 |
| H7b-3 | Exit code of `guardian_b.py` | 2, because its baseline control requires no flags and there are two of RH type | 0.9 |

## Rules

Those of TC017 and TC017-b. This time, to stop a process its exact PID is used, not `pgrep -f`. If TC017-c crashes, it is repeated with another id (`TC017-d`) and another pre-registration. The predictions are not adjusted after seeing results. No file of a receipt is moved.

## What this does NOT show

The same as TC017. Also: that the original tools gave wrong results (they give the same ones, in a time that is useless with 2.7 million constants and 186,200 modules), or that `guardian.py` is wrong in the project it was made for (TC011, which has no `leanOptions`).
