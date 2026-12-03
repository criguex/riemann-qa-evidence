Spanish original: [RESULTADOS.md](RESULTADOS.md). Translated with AI assistance; if they differ, the Spanish original prevails.

# B1 · Results: Alpöge's proof compiles in full (in B1-b)

Pre-registrations:
- B1: [prereg/B1-build-completo-alpoge-war.md](../../prereg/B1-build-completo-alpoge-war.md), commit `2b39293`.
- B1-b: [prereg/B1-b-build-completo-con-48gb.md](../../prereg/B1-b-build-completo-con-48gb.md), commit `fb1c59c`.
- B1-c: [prereg/B1-c-build-con-40gb-y-9-hilos.md](../../prereg/B1-c-build-con-40gb-y-9-hilos.md), commit `0a8fe4b`.

Readable version: [features/en/alpoge/08-build-completo.feature](../../features/en/alpoge/08-build-completo.feature).

AI use: an AI assistant (Claude Code, Opus 5.5) designed it, launched it and summarizes it, at Cristian Guerra's request. **It is not an independent reproduction.**

## In one line

**With B1-b, the 175,187 modules of Alpöge's proof compile on war with exit 0 and 0 `error:` lines; H1 to H5 PASS, and H5b too.** It took two runs: B1 was cut on Nov 28 by WSL's memory, and B1-b resumed from the `.olean` files B1 left. **Compiling is not proving**: which axioms it uses, whether an independent kernel accepts it and whether it proves exactly the statement are decided by TC017 to TC021.

## Where and with what it ran

- **Machine:** war, WSL2 Ubuntu 24.04 (kernel `6.18.33.2-microsoft-standard-WSL2`), 12 threads. Lean `v4.33.1` (`819816b2`), Lake `5.0.0`, Mathlib `0df444a` with its official cache.
- **Directory:** B0's, `/home/nse/alpoge_build/lean`, with 2,020 `.olean` files when B1 started (`evidence/B1/B1/entorno.txt`).
- **How it was launched:** each run as a Windows scheduled task (`lanzar.sh`, `lanzar_b.sh`, `lanzar_c.sh`).

| Run | WSL memory | Threads | Receipt | From → to (UTC) | End |
|---|---|---|---|---|---|
| B1 | 30 GB (no `.wslconfig`) | default (12) | **none**: it was cut | 2026-11-25 21:26 → 2026-11-28 ~20:13 (last sample) | cut at 160,830 `.olean`, 0 errors |
| **B1-b** | 48 GB | `LEAN_NUM_THREADS=6` | `evidence/B1/B1-b/B1-b.run.json` (repo at `476f1f0`, `cambios_sin_commit: true`) | 2026-11-28 20:15:32 → 2026-11-29 07:00:49 | **exit 0, 175,187 of 175,187** |
| B1-c | 40 GB, `autoMemoryReclaim=dropcache` | `LEAN_NUM_THREADS=9` | not in the repo yet | launched on Nov 29, after B1-b finished | confirmation; no results in the repo yet |

**`cambios_sin_commit: true` in B1-b:** the repo on war had the `evidence/B1/` folder uncommitted, with B1's files and what B1-b was writing. The four inputs of the receipt (`build_b.sh`, `barrendero.py`, `resumen.py`, `sellar.py`) have the same SHA-256 in this commit as in the receipt.

**Hashes:** I brought `evidence/B1/B1/` and `evidence/B1/B1-b/` from war with `tar` on Nov 29. The SHA-256 of the 24 files match a `sha256sum` done on war, and the 12 files named by `B1-b.run.json` (2 outputs and 10 results) match the receipt.

## B1: cut on Nov 28 (declared)

- **What happened:**
  - B1 started on 2026-11-25 at 21:26:46 UTC.
  - On 2026-11-28, around 19:45 UTC, WSL did not respond even to `/bin/echo`, and `vmmemWSL` was at **30.8 GB**, WSL's cap without `.wslconfig`.
  - WSL was restarted with `wsl --shutdown`, which cut B1. This is declared in `prereg/B1-b-…`, before relaunching.
- **What it left:**
  - B1 left no receipt and no `resumen.json`. `B1.out` only has the start line.
  - `oom.txt` has only the initial reading (0), because the final one never got written.
- **Up to the cut:**
  - The last sample in `recursos.csv` is from 20:13 UTC on Nov 28: **160,830 `.olean`**. B1-b started with that same figure (`evidence/B1/B1-b/entorno.txt`). The `.feature` said 142,401: that was the last reading on Nov 27 at 16:44 UTC, and B1 kept advancing slowly after that.
  - The log (`build.tsv`) has **158,810 `Built` modules, 0 `error:` lines and 0 repeated modules**.
  - The brake did not trip: C: never dropped below **129.2 GB** free.
  - The sweeper deleted 160,826 `setup.json` files, about **984 GB**: what B0 had estimated would not fit.
  - Used RAM in WSL reached **19.8 GB** and swap **8.0 GB** (`recursos.csv`). The total swap size was not recorded. That the cut was due to memory is the most likely reading, and it is not proven.
- **Rate:**
  - In the first 13 hours, measured hour by hour, 67 to 94 `.olean`/min, above B0's 62 to 68.
  - From Nov 27 it kept dropping, and in the last 5 hours it was at 1 per minute.
- **Three changes in the repo copy, form only:**
  - `build.tsv` (182 MB), `build.typescript` (164 MB) and `build.timing` (16 MB) were compressed with `gzip -9 -n` before the commit. That makes them like B1-b's: `resumen.py` already reads `build.tsv.gz`.
  - `.corriendo` was deleted, an empty file the run uses to know it is still alive. It was left over because B1 was cut.
  - **B1 has no receipt, so no registered hash changes.** The SHA-256 of the three uncompressed files, as they were on war:

| File on war | Uncompressed SHA-256 | In the repo |
|---|---|---|
| `build.tsv` | `aaeab64a247149ffa4ef530848bff6d7e312ea2681807d2f9b4132fcc99aff2b` | `build.tsv.gz` |
| `build.typescript` | `75f0afd30c183a4c08a59b46140c424b42113c8fa75eeb70cf53fa3d69cdef1c` | `build.typescript.gz` |
| `build.timing` | `a224eb955a4e14253d2f1464e0020e78288824751f9329edf5c9ebb84ac2065a` | `build.timing.gz` |

(`gunzip -c build.tsv.gz | sha256sum` gives the same hash.)

**B1 verdicts as a run:**
- H1 and H2 FAIL because it was cut, not because of errors: there is no exit code, and 160,830 of 175,187 `.olean` files were left.
- H3 and H4 held up to the cut.
- H5 cannot be decided, because the final `oom_kill` reading is missing.

## B1-b: verdicts (`evidence/B1/B1-b/resumen.json`)

| Id | Prediction | Observed | Verdict |
|---|---|---|---|
| H1 | `lake build` ends with exit 0 and 0 `error:` lines | exit 0; 0 `error:` lines in 2,336,314 log lines | **PASS** |
| H2 | 175,187 `.olean`, one per `.lean` in `src/` | 175,187 `.olean` and 175,187 `.lean` (`oleans_final.txt`) | **PASS** |
| H3 | The brake does not trip (C: ≥ 30 GB free) | `freno` null; minimum free on C: **108.7 GB** | **PASS** |
| H4 | No module `Built` twice within B1-b | 14,357 `Built` modules, 0 repeated | **PASS** |
| H5 | `oom_kill` does not change | delta 0 (`oom.txt`: 0 and 0) | **PASS** |
| H5b | Available memory never drops below 2 GB: `memoria.txt` does not exist | `memoria.txt` **does not exist**. Minimum in `recursos.csv`: **36.2 GB** available | **PASS** |

`resumen.py` does not evaluate H5b: the pre-registration put it inside H5. It is added here by hand, from the files.

**Reconciliation with B1:**
- There are 14,357 `Built` modules in B1-b, 158,810 in B1 and B0's 2,020, which add up to 175,187.
- B1-b started at 160,830 `.olean` and ended at 175,187: the difference is 14,357.
- No module appears as `Built` in B1 **and** in B1-b. The sweeper did not cause recompilations between runs.

## Measurements (M1)

| Measure | B1-b | Where it comes from |
|---|---|---|
| Duration | **38,717 s** in the receipt (10.75 h); the `lake build`, 38,634 s | `B1-b.run.json`, `resumen.json` |
| Mean rate | 14,357 modules in 643.9 min: **22.3 per minute** | `resumen.json` |
| Hourly rate | 36, 16, 13, 32, 45, 47 and 43 per minute in the first 7 hours. Then 5.5, and **almost 0 in the last 3 h 40 min** | `recursos.csv` |
| The last modules | 30 to 36 min each, one after another: `CharacterBoxes.MainConclusion` 2,016 s, `Supplements.Kernels.MainTheorems` 1,858 s, `…MainTheoremsCritical` 1,865 s, `…MainTheoremsAll` 1,797 s and **`Main` 1,947 s** | `build.tsv.gz` |
| Maximum RAM used in WSL | **10.8 GB** of 48 | `resumen.json` |
| Maximum swap | 6.5 GB, with 36 GB or more always available | `recursos.csv` |
| `lean` processes at once | at most **6**, the same number as `LEAN_NUM_THREADS` (the pre-registration doubted that this variable would limit them) | `recursos.csv` |
| Minimum free on C: | **108.7 GB** | `resumen.json` |
| Sweeper | **14,361** `setup.json` files deleted, **105.1 GB** | `resumen.json`, `barrendero.csv` |
| `.lake/build` at the end | 101,245,814,471 bytes (**101.2 GB**), plus 7.6 GB of `.lake/packages` | `lake_du.txt` |

**Against B0's estimate:**
- **Time:** B0 estimated 42 to 47 h. Adding B1 (about 70.8 h up to the cut) and B1-b (10.75 h), the build took about **81 h**. The rate did not hold, as B0 had warned.
- **Disk:** B0 estimated about 160 GB without `setup.json`. Measured: about **109 GB** (101.2 of `build` and 7.6 of `packages`).

**About the «8 per minute» in B1-c's pre-registration:**
- It was a short reading, around 23:00 UTC on Nov 28. By the hour, B1-b was at 13 or 16 per minute in that stretch.
- B1-c's pre-registration said WSL would be restarted and that this would cut B1-b. **It did not happen**: `B1-b.out` has a single start, `recursos.csv` has no gaps and B1-b finished on its own.

## B1-c: confirmation, no results yet

- **When it was launched:** on Nov 29, after B1-b finished. There was nothing to compile: it only walks the already compiled tree, and it stands as a **confirmation**.
- **What is missing:** its `evidence/B1/B1-c/` folder is not in the repo yet. When it is brought over, it will be noted here.
- **H6 and H7 do not apply:** H6 (compile rate higher than B1-b's) and H7 (Windows with 8 GB or more free while compiling) assumed modules left to compile, and there were none. This is declared here, before bringing its evidence.
- **The scenario** `@CA-B1c.1` stays `@pendiente`.

## What this does NOT show

- **Compiling is not proving.** In this repo, `sorry` and theorems of type `False` have already compiled with exit 0 (FINDINGS). Exit 0 and 0 errors say that Lean accepted each module with what the module declares. They do not say whether it uses hidden «trust me»s: extra axioms, `sorry` or `native_decide`. That is decided by:
  - **TC017:** the axioms, recomputed from the proofs.
  - **TC019-b:** Comparator, against the challenge.
  - **TC020:** the traps at the bottom of the closure.
  - **TC021:** independent kernels.
- **Anything about the Mathlib cache:** the official one was used, and that is TC022.
- **That the cause of B1's cut was memory:** it is the most likely reading, unproven.
- **Anything about other machines:** it is a build on one machine (war), with a directory that comes from the B0 pilot.
- **It is not an independent reproduction:** an AI ran it.
