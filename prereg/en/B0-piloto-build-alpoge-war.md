Translation of [prereg/B0-piloto-build-alpoge-war.md](../B0-piloto-build-alpoge-war.md), registered on 2026-11-25. Translated with AI assistance after registration; the Spanish original is the registered document and prevails.

# Test B0 · Pilot build of Alpöge's proof on war

Registered on 2026-11-25, before writing `experiments/B0/` and before compiling anything from the tree on war.
The readable version is in [`features/alpoge/01-piloto-build.feature`](../../features/alpoge/01-piloto-build.feature).

AI use: written and run by an AI assistant (Claude Code on Cristian's Mac, Opus 5.5) at the request of Cristian Guerra. **It is not an independent reproduction.**

## Why

Before the build phase (TC017 to TC023), the brief (`docs/BRIEF-fase-build-alpoge.md`, item 1) asks to **measure first, not estimate from memory**:
how long it takes to compile, how much disk and how much RAM it uses. With that, the full build is estimated and Cristian is asked before launching it.

## Fixed inputs

- **Tree:** the one from TC015, extracted from the `.tar.gz` `9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc`. It is compiled in a **copy**, so that the original tree stays clean for TC020.
- **Toolchain:** `leanprover/lean4:v4.33.1`, according to the tree's `lean-toolchain`. Mathlib `0df444a360eaa60ab8c11dca51a86af692955474`, according to `lakefile.toml` and `lake-manifest.json`. The hashes of the three files are kept.
- **Machine:** war, WSL2 Ubuntu 24.04, with 12 threads and 30 GB of RAM visible in WSL. `lake` uses all threads, which is its default behavior.
- **Cache:** this pilot **uses the official Mathlib cache** (`lake exe cache get`). Compiling without the cache is TC022.

## Hypotheses

| Id | What is done | Prediction | Rule |
|---|---|---|---|
| H1 | `lake exe cache get` | Ends with exit 0 | PASS if exit 0 |
| H2 | `lake build Statements` (imports only Mathlib) | Ends with exit 0 | PASS if exit 0 |
| H3 | `lake build` (the 11 default targets) for **30 minutes**, cut with `timeout -s INT` | No compilation error in that window and no process killed for lack of memory | PASS if 0 `error:` lines and 0 OOM in `dmesg`. The time cut is expected and does not count as a failure |
| M1 · measurement | Pace: modules finished per minute, total N that `lake` reports, peak RAM, disk used and load | No numeric prediction: this is what is measured | Published as is |
| M2 · estimate | Remaining time = (N − done) ÷ pace of the last 20 minutes | No prediction | Published with its assumption: that the pace is even, which it is not |

## Evidence it leaves

- `evidence/B0/B0.run.json`: the receipt from `tools/evidencia.py`, run **on war**.
- Terminal recording of each step with `script` (text and timings), to make the video on the Mac.
- Log of each step, with the time of each line (`*.tsv`).
- `recursos.csv`: RAM, swap, disk, load and `.olean` files done, every 15 seconds.
- `resumen.json`: the verdicts and the measurements.
- On the Mac, afterwards: the terminal video (GIF and MP4, sped up and declared as such) and the resource chart.

## What this does NOT show

- Nothing about whether Alpöge's proof is correct: this is a cost pilot. Correctness is checked from TC017 to TC023.
- The 30-minute pace cannot be extrapolated safely: modules do not weigh the same.
- That the Mathlib cache is faithful: that is TC022.
