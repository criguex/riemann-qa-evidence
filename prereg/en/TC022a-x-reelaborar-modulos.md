Translation of [prereg/TC022a-x-reelaborar-modulos.md](../TC022a-x-reelaborar-modulos.md), registered on 2026-11-25. Translated with AI assistance after registration; the Spanish original is the registered document and prevails.

# Test TC022a-x · Exploratory: do the TC022a differences come from the cache or from the build not being deterministic?

Registered on 2026-11-25, **after seeing the TC022a results** and before running this. It is exploratory: the TC022a rule says that the analysis of how the `.olean` files differ goes without a verdict prediction. Even so, I leave the predictions below, with their confidence, so it can be seen whether I got it right.

AI use: designed and run by an AI assistant (Claude Code, Opus 5.5, as a subagent) at the request of Cristian Guerra. **It is not an independent reproduction.**

## What I already saw (TC022a, declared)

- The 8,691 public `.olean` files, the 8,690 `.olean.server` files, the `.c` and the `.ir` files of A (cache) and B (source) are identical.
- 10 `.olean.private` files differ (with their `.hash`), and 11 `.ilean` files: the same 10 modules plus `Mathlib/Tactic/NormNum/Ineq`.
- The environment fingerprint differs in 20 lines: B has 771,140 constants and A 771,134. The differences are private auxiliary lemmas (`_simp_1_N`, `_abel_1_N`) with different numbering or duplicated, and the value (the proof) of the theorems that use them. The types of the public theorems have the same hash.
- I tried the `lean` command below once with `Mathlib/Logic/Basic` (it is not on the list): it reproduced B's hashes.

## What is done

For each of the 11 differing modules and for 4 control modules that came out equal (`NumberTheory/LSeries/RiemannZeta`, `Data/Nat/Prime/Infinite`, `Analysis/Real/Pi/Bounds`, `Algebra/Homology/Bifunctor`), the same command Lake uses (`lean <M.lean> -o … -i … -c … --setup <M.setup.json> --json`, with `lake env` from copy B) is run **3 times**, one after another, with the output in a temporary folder. The `.olean`, `.olean.server`, `.olean.private`, `.ilean`, `.c` and `.ir` of each repetition are hashed and compared with A and with B. Copies A and B are not touched. It is run by `experiments/TC022a/correr_x.sh` inside `tools/evidencia.py`, with asciinema.

## Predictions

| Id | What | Prediction | Confidence |
|---|---|---|---|
| X1 | The 11 differing modules, on the same machine | In at least one, the `.olean.private` comes out different between repetitions, or different from B's: the build is not deterministic | 0.6 |
| X2 | Public `.olean` of the 15 modules | The same in A, B and the 3 repetitions | 0.9 |
| X3 | The 4 control modules | All extensions the same in A, B and the 3 repetitions | 0.9 |
| X4 · measurement | How many repetitions of the 11 match A (the cache) and how many match B | No prediction | — |

## What this does NOT show

- If X1 comes out, it says that **on this machine** the same `lean` with the same inputs can give different `.olean.private` files; it does not say what Mathlib's CI does.
- Elaborating a module alone, without 9 other `lean` processes alongside, does not reproduce the load of a full build; a "deterministic" result here does not rule out races under more load.
- Nothing about Alpöge's proof.
