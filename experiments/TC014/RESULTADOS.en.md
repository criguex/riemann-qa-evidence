Spanish original: [RESULTADOS.md](RESULTADOS.md). Translated with AI assistance; if they differ, the Spanish original prevails.

# Test TC014 · Results

Pre-registration: [prereg/TC014-alpoge-cifras-y-cierre-de-imports.md](../../prereg/TC014-alpoge-cifras-y-cierre-de-imports.md), commit `be3942f`, made before writing and running the script.
Run on 2026-11-25 (16:50 UTC, 56 s) on Cristian's MacBook Pro (macOS 26.6.2 arm64, Python 3.14.7). An AI assistant (Claude Code, Opus 5.5) ran it at Cristian Guerra's request. Receipt: `evidence/TC014/TC014.run.json` (commit `4b0af37`). Outputs: `TC014.out`, `.err` and `.json`.

Input: the `lean/src` tree extracted from alpo.ge's `lean.tar.gz` (SHA-256 `9631b4f0…49c7fc`).

## Declarations

- **`cambios_sin_commit: true`:** at the time of the run there were uncommitted evidence folders (`evidence/TC013/`, which was running, and `evidence/TC016/`). The `cierre.py` script was committed and its hash is in the receipt.
- **Deviation from the pre-registration in C2 and C3:** the pre-registration said «mutant on a copy of the tree». They were done by changing in memory the import list of `Main`, already read by the same parser. They test the closure computation, not the reading of the mutated file. File reading is covered by C1.

## Hypotheses

| | Prediction | Observed | Verdict |
|---|---|---|---|
| H1 · figures | 175,187 `.lean` and 17,374,215 lines | 175,187 and 17,374,215 | **PASS** |
| H2 · declarations | Between 0.9 M and 1.2 M (textual count) | **1,061,425**, same as the published «~1.06 M» | **PASS** |
| H3 · imports | 0 unresolved | 0. External ones used: `Mathlib`, `Lean` and `Batteries` | **PASS** |
| H4 · dead modules | The closure from `Main` has fewer than 175,187 | **175,187: all modules are in the closure of `Main`**, 0 outside | **FAIL: the prediction failed** |
| H5 · generated code | `CutCptCopy` is in the closure | Yes | **PASS** |

## Controls

| | Should give | Observed | Result |
|---|---|---|---|
| C1 · synthetic tree | Closure from A = {A, B, C, D}; 1 unresolved (F → NoExiste) | Same | responds |
| C2 · without `import Supplements.Kernels.MainTheoremsAll` | Closure = {Main, Statements} | Same | responds |
| C3 · `import Supplements.NoExiste` | 1 more unresolved | Same | responds |

## What we learn

- The press figures for files, lines and declarations **match** alpo.ge's archive. The declaration figures only as a textual count.
- **There is no dead code at module level:** the whole archive is on the import path of `Main`. My prediction failed. An audit cannot set aside any part of the archive as «unused»: all 17.4 M lines are in.
- The code that `CutCptCopy` generates by metaprogramming (`addDecl`) is on `Main`'s path, so what is not visible in the text must be checked too. That needs the build (`transitiveConsts` or `#print axioms` on the environment).

## What this does NOT show

- The import closure is not the dependency closure of the declarations: an imported module may contribute nothing to the theorem. The figure «1,484,729 declarations checked by nanoda» (Waterloo) remains **INCONCLUSIVE** without a build.
- Anything about the correctness of the proof.
