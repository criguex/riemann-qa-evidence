Translation of [prereg/B1-build-completo-alpoge-war.md](../B1-build-completo-alpoge-war.md), registered on 2026-11-25. Translated with AI assistance after registration; the Spanish original is the registered document and prevails.

# Test B1 · Full build of Alpöge's proof on war

Registered on 2026-11-25, after the B0 pilot and before launching the full build.
Readable version: [`features/alpoge/08-build-completo.feature`](../../features/alpoge/08-build-completo.feature).

AI use: written and launched by an AI assistant (Claude Code on Cristian's Mac, Opus 5.5) at the request of Cristian Guerra, who approved launching it («sí, dale con eso», "yes, go ahead with that"). **It is not an independent reproduction.**

## Why

The full build is the base for TC017 (axioms), TC019 (Comparator), TC020 (planted traps), TC021 (independent kernel) and TC022 (poisoned cache).
B0 measured that it takes about 42 to 47 h on war, that the RAM is enough (10.2 GB of 30) and that the disk is only enough if the `*.setup.json` files of already compiled modules are deleted.

## Fixed inputs

- **The same working directory as B0** (`/home/nse/alpoge_build/lean`), which is a copy of the tree `9631b4f0…49c7fc` and already has 2,014 compiled modules and the Mathlib cache. **The build continues from there; it does not start from scratch.** This is declared.
- Lean `v4.33.1`, Mathlib `0df444a`, official Mathlib cache (the test without cache is TC022).
- It is launched as a **Windows scheduled task**, so that it does not depend on the Mac or on an ssh session.
- **Sweeper** (`barrendero.py`): every 5 minutes it deletes the `*.setup.json` files whose `.olean` already exists and is newer, and that are more than 2 minutes old. It logs how many it deleted and how many bytes. It relies on what was measured in B0-posterior: `lake` does not need them after compiling.
- **Brake:** if Windows' C: drive (seen from `/mnt/c`) drops below **30 GB free**, `SIGINT` is sent to `lake` and this is noted in `freno.txt`. `lake` resumes what is missing if launched again, as B1-b.

## Hypotheses

| Id | What | Prediction | Rule |
|---|---|---|---|
| H1 | `lake build` (the 11 default targets) | Ends with exit 0 and **0 `error:` lines** | PASS if both hold |
| H2 | Modules | At the end there is one `.olean` for each of the **175,187** `.lean` files in `src/` (figure from TC014) | PASS if equal; if not, the difference is published |
| H3 | Disk | The brake never fires: C: does not drop below 30 GB free | PASS if `freno.txt` does not exist |
| H4 | Sweeper | Causes no recompilations: no module appears twice as `Built` in the log | PASS if there are 0 repeats |
| H5 | Memory | No process killed for lack of memory (`oom_kill` unchanged) | PASS if the delta is 0 |
| M1 · measurement | Duration, pace per hour, peak RAM, minimum free on C:, bytes deleted by the sweeper | No numeric prediction. B0 estimated 42 to 47 h and ~160 GB | Published as is |

## What this does NOT show

- **Exit 0 is not "proved"**: in this repo, `sorry` and theorems of type `False` have already compiled with exit 0 (FINDINGS). Which axioms the proof uses is TC017, and it is measured on this build.
- Nothing about the Mathlib cache (TC022) or about an independent kernel (TC021).
- If the build is cut (by the brake, a Windows restart or a power outage), this is declared and the work continues under another id.
