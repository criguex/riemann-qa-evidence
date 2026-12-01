Spanish original: [RESULTADOS.md](RESULTADOS.md). Translated with AI assistance; if they differ, the Spanish original prevails.

# Test B0 · Results

Pre-registration: [prereg/B0-piloto-build-alpoge-war.md](../../prereg/B0-piloto-build-alpoge-war.md), commit `27749c2`.
Readable version: [features/en/alpoge/01-piloto-build.feature](../../features/en/alpoge/01-piloto-build.feature).

- **When and where:** it ran on 2026-11-25, from 19:43 to 20:16 UTC, on **war**: WSL2 Ubuntu 24.04, 12 threads and 30 GB of RAM visible. Lean 4.33.1 (`819816b2`) and Lake 5.0.0.
- **Who:** an AI assistant (Claude Code, Opus 5.5), at Cristian Guerra's request. **It is not an independent reproduction.**
- **Receipt:** `evidence/B0/B0.run.json` (repo at `b133282`, `cambios_sin_commit: false`, machine `War`).

## Verdicts

| Id | What | Result | Verdict |
|---|---|---|---|
| H1 | `lake exe cache get` | exit 0 in 290 s: 8,690 Mathlib cache files downloaded and unpacked | **PASS** |
| H2 | `lake build Statements` | exit 0 in 9 s | **PASS** |
| H3 | `lake build` for 30 min, cut with `timeout -s INT` | exit 124 (the time cutoff, as expected). **0 `error:` lines** in 35,263 lines, of which 7,266 are linter `warning:` lines. `oom_kill` did not change | **PASS** |

## Measurements (M1)

| Measure | Value | Where it comes from |
|---|---|---|
| Modules compiled in the window (project `.olean`) | **2,014** | `recursos.csv`, last sample |
| Rate in the last 20 minutes | **68.3 `.olean`/min** (73.7 in the last 10), by wall clock | `recursos.csv` |
| Maximum RAM used in WSL | **10.2 GB** of 30 | `resumen.json` |
| Swap | practically 0 | `resumen.json` |
| Project `.lake/build` at the end | **13.9 GB** (13,854,273,119 bytes) | `lake_du.txt` |
| `.lake/packages` (Mathlib and its dependencies) | 7.6 GB | `lake_du.txt` |
| Disk growth in WSL during the pilot | 20.8 GB | `resumen.json` |

### What came out different from the prediction (declared before the disk analysis)

1. **The `lake` total is not the total number of modules.**
   - What `lake` says: the `[k/N]` counter grows as it discovers modules. It started at `[1/9]` and ended at `[10724/10798]`. `resumen.py` used that N, and that is why its «remaining estimate» of 0.02 h **is not valid**.
   - The real total: TC014 measured **175,187 modules**, all in the closure of `Main`.
   - What to estimate with: the number of `.olean` files produced.
2. **`rss_lean_max_gb` = 83 GB is not real memory.** It adds up the memory of each `lean` process, and the `.olean` files they share via `mmap` are counted several times. The measure that counts is WSL's used RAM, 10.2 GB.
3. **The WSL clocks do not agree.**
   - By wall clock (`sellar.py` and the receipt), the build lasted **1,662 s**.
   - `timeout`, which uses the monotonic clock, cut it at its **1,800 s**: the exit 124 says so.
   - Most likely Windows adjusted the VM's time during the run, by about 138 s. So the real rate may be up to 8 % lower: **between 62 and 68 `.olean`/min**.

## Estimate (M2), with its assumptions

- **Time:** (175,187 − 2,014) ÷ (62 to 68 per minute) ≈ **42 to 47 hours** of build on war.
  Assumption: that the rate stays even. **It does not**: modules do not weigh the same, and `lake`'s order depends on what is already done. It is an order of magnitude, not a promise.
- **RAM:** 10.2 GB of 30 at the peak, so it is not the limit.
- **Disk:** **it is the limit.** The details are in the later analysis below.

## Later analysis (not in the pre-registration)

It was done after seeing that `.lake/build` weighed 13.9 GB with only 2,014 modules. The evidence is in `evidence/B0/posterior/`, with its own receipt `B0-posterior.run.json`.

It ran on 2026-11-25 at 20:21 UTC on war, with the repo at `8e1235e` and `cambios_sin_commit: false`.

- **Before the receipt:** WSL would not start (`ERROR_SHARING_VIOLATION`). diskpart had its virtual disk mounted while Cristian freed space on C:, which went from 65 to 231 GB free. We waited for it to finish.
- **First it was done by hand, without a receipt:** the `setup.json` of `…Divisors.IsUnifAt`, 6,284,944 bytes, was removed. Because WSL went down it was put back later than planned; it had already been restored before the receipt. Then it was repeated with a receipt on `BuildAid.D2`.

### Size by type in `.lake/build` (`evidence/B0/posterior/disco_por_tipo.tsv`)

| Type | Files | Bytes | Per module |
|---|---|---|---|
| `*.setup.json` | 2,031 | **12,102,875,310** | ~6.0 MB on average. It depends on how many imports the module has: the one for `BuildAid.D2` is 267 bytes |
| `*.olean` | 2,020 | 1,633,496,264 | median 396,032 and mean 808,662 |
| `*.ilean` | 2,020 | 81,390,762 | |
| `*.c` | 2,020 | 26,893,928 | |
| `*.trace` | 2,020 | 9,519,895 | |

### Does `lake` need the `setup.json` after compiling? (`prueba_setup_json.txt`)

- **No.** `.lake/build/ir/BuildAid/D2.setup.json` was removed and `lake build BuildAid.D2` said «Build completed successfully (2 jobs)», same as the control.
- The `.olean` kept the **same size, the same date and the same SHA-256** (`e445b212…`), and the `setup.json` was not created again. It was restored afterwards.

### Extrapolation to the 175,187 modules (assumption: the first 2,020 represent the rest, which is not proven)

| What | Estimate |
|---|---|
| `.olean` | ~142 GB |
| `.ilean`, `.c` and `.trace` | ~10 GB |
| `setup.json`, **if kept** | **~1 TB**: does not fit |
| Total without the `setup.json` files, plus Mathlib's 7.6 GB | **~160 GB** against **231 GB** free on C: |

**Conclusion:** the full build on war fits only if the `setup.json` files of already compiled modules are deleted while it runs. If the remaining modules weigh more than the first ones, the ~70 GB margin can run out. That is why the disk must be measured during the run, and the run stopped if C: drops below a threshold.

## Evidence

| File | What it is |
|---|---|
| `evidence/B0/entorno.txt` | Date, machine, `lean --version`, `lake --version`, and the hashes of `lean-toolchain` (`3aac669c…`), `lakefile.toml` (`b831ad8c…`) and `lake-manifest.json` (`fee57ee9…`) |
| `evidence/B0/{cache,statements,build}.tsv.gz` | The log of each step, with the seconds of each line |
| `evidence/B0/{cache,statements,build}.{typescript,timing}.gz` | The terminal recording (`script -T`) |
| `evidence/B0/recursos.csv` | RAM, swap, load, disk, `.olean` and `lean` RSS, every 15 s (141 samples) |
| `evidence/B0/resumen.json` | The verdicts and measurements from `resumen.py` (see points 1 and 2 above) |
| `evidence/B0/video/b0-build.mp4` and `.gif` | The build on video: 28 real minutes **sped up 60×**, with pauses trimmed to 1 s (`b0-build.video.json`) |
| `evidence/B0/video/b0-cache.mp4` and `.gif` | The cache download: 5 real minutes **sped up 10×** |
| `evidence/B0/video/b0-recursos.svg` | The chart of modules, RAM and disk per minute |
| `evidence/B0/posterior/` | The later analysis: disk by type, the `setup.json` test and its receipt `B0-posterior.run.json` |

![B0 pilot resources](../../evidence/B0/video/b0-recursos.svg)

## What this does NOT show

- Anything about whether Alpöge's proof is correct: the 2,014 modules compiled without errors, but more than 173,000 are missing, and correctness is checked in TC017 to TC023.
- That the Mathlib cache is faithful: that is TC022.
- That the full build will take exactly 42 to 47 h or fit on the disk: these are extrapolations from 28 minutes.
