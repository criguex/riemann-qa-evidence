Spanish original: [RESULTADOS.md](RESULTADOS.md). Translated with AI assistance; if they differ, the Spanish original prevails.

# TC022a-L · Results: the 11 TC022a modules elaborated on Linux x86_64

Pre-registration: [prereg/TC022a-L-linux.md](../../prereg/TC022a-L-linux.md), commit `c76a060`, with the scenarios (`features/alpoge/10-cache-de-mathlib.feature`, CA-ALP10.11 to 10.14) and the scripts in this folder, before running.

AI use: an AI assistant (Claude Code, Opus 5.5, as a subagent on Cristian's MacBook) designed, wrote and ran it at Cristian Guerra's request. **It is not an independent reproduction.**

## In one line

**Linux x86_64 gives the same as the Mac mini, not what the cache has.** The 11 modules, in the 2 repetitions, produce exactly the `.olean.private` and `.ilean` of TC022a's Mac mini build. The difference with the cache **is not about platform**: it is something on the side of how the cache was built. And Lake sees on guerra the same inputs as in CI (the trace's `depHash` matches in the 12 modules), so it is not the options or the sources that Lake records either. **L1 failed** (I predicted «equal to the cache» with 0.55); everything else came out as predicted.

## Where and with what it ran

guerra (Windows with WSL2, Ubuntu 24.04.5, kernel `6.18.54.1-microsoft-standard-WSL2`, Intel i7-12650H, 16 threads, WSL with 7.6 GB of RAM, 4 KB pages, glibc 2.39). Lean `v4.33.1` from elan (`x86_64-unknown-linux-gnu`, commit `819816b2e0a3…`, the same as in the header of TC022a's `.olean` files), Lake `5.0.0-src+819816b`. Mathlib `0df444a360ea…` and the other 8 packages from TC022a's manifest, in depth-1 clones. Python 3.12.3.

| Receipt | What it runs | Code | Duration | `cambios_sin_commit` |
|---|---|---|---|---|
| `evidence/TC022a-L/TC022a-L.run.json` | `script -q -e -T … -c "bash experiments/TC022a-L/correr.sh evidence/TC022a-L"` | 0 | 524.79 s (8.7 min) | false |

It was launched as a Windows scheduled task (`TC022a-L`: `conhost.exe --headless wsl.exe -u cris -e bash -l ~/tc022al/lanzar_guerra.sh TC022a-L tc022a-linux`, `ExecutionTimeLimit` 0, interactive session of `criguex`; `LastTaskResult` 0) on a clone of the branch's `git bundle`, at the pre-registration commit. The task was deleted when done. The 9 steps gave 0 (`codigos.txt`). The evidence was brought to the MacBook in a `tar`; there I checked the SHA-256 of the receipt's inputs, outputs and 9 results: all match. A single run, no repeats.

## Declarations

- **Trials before the pre-registration** (declared in it): installing elan and Lean, depth-1 clones, `cache get` of `Mathlib.Logic.Basic`, a Lake build of that module (equal to the cache, as expected: it was identical in TC022a) and the whole `correr.sh` with two other modules. They were deleted before the run.
- **Partial cache:** `lake exe cache get` with the 12 modules downloaded 2,376 files (their import closure: 2,129 Mathlib `.olean`), not the whole cache, because disk space on guerra is scarce. C0 shows that, for the 12 modules, it is the same one the Mac mini downloaded.
- **No asciinema on guerra:** the terminal was recorded with `script -T` (as in B0) and the video was made on the MacBook with `tools/video_terminal.py`.
- **The first build took 115.5 s** (`BifunctorHomotopy`, r1; r2 took 11.4 s): it is the first read of the 1,159 `.olean` files of its closure from a cold disk. It changes nothing in the result.
- **`hashes_copias.sha256` and `verificar.py` (FINDINGS F21):** because of its extension, check 1 reads it as a list to verify, and the copies it lists were deleted on guerra: it gave FALLA with 564 «missing». It was declared in `experiments/G2/listas-ajenas.tsv` (origin: guerra, copies deleted) and now those files give a warning. The receipt's file was not touched.
- **«Replayed»** in `reelaborar.json` counts the log lines that say it; it is not the number of Lake jobs.

## Hypotheses

| Id | What | Prediction (confidence) | Observed | Verdict |
|---|---|---|---|---|
| C0 · control | The cache downloaded on Linux is the Mac mini's (12 modules × 6 extensions) | Equal (0.95) | Equal in all 72 | PASS |
| V · control | 24 valid repetitions and cache restored | PASS (0.9) | All 24 with code 0, a single «Built» line (the module's), no downloads, outputs later than the deletion; the cache was restored in all 12 | PASS |
| K · control | `Algebra/Homology/Bifunctor` equal to the cache and to the Mac mini | Equal (0.9) | Equal in the 6 extensions, 2 of 2 times | PASS |
| P | What was equal in TC022a stays equal | Equal (0.9) | `.olean`, `.olean.server`, `.c`, `.ir` of the 11 (and the `.olean.private` of `NormNum/Ineq`) equal to both, in each repetition | As predicted |
| D | Linux is deterministic | Equal (0.85) | The 2 repetitions of each module give the same in the 6 extensions | As predicted |
| T | The `depHash` of Lake's trace is the cache's | Equal in the 12 (0.85) | Equal in the 12, in both repetitions | As predicted |
| **L1** | The 21 differing extensions of TC022a, elaborated on Linux | **= cache (0.55)**; = Mac mini (0.25); something else (0.20) | **= Mac mini** in the 11 modules, 42 of 42 comparisons (21 extensions × 2 repetitions) | **FAILS** |
| M | C: does not drop below 8 GB free; the brake does not trip | Yes (0.8) | Minimum 9.63 GB; the brake did not trip | As predicted |
| M | The run takes less than 60 min | Yes (0.85) | 8.7 min | As predicted |

**8 of 9 as predicted; L1 failed.** The run is valid: C0, V and K pass.

### Module by module

SHA-256 (first 12 characters) of the cache (A, the same on the Mac mini and on Linux), of the Mac mini build (B) and of the 2 repetitions on Linux. Full table in `evidence/TC022a-L/tabla.tsv`.

| Module | Extension | Cache | Mac mini | Linux r1 = r2 | Result |
|---|---|---|---|---|---|
| `Algebra/Homology/BifunctorHomotopy` | `.olean.private` | `a245d6b89f9d` | `93f3683a72a1` | `93f3683a72a1` | = Mac mini |
| | `.ilean` | `f0af46e7bc25` | `89f1620bdfa1` | `89f1620bdfa1` | = Mac mini |
| `Algebra/MvPolynomial/Rename` | `.olean.private` | `8115285b1f4d` | `dfea7ec24c5f` | `dfea7ec24c5f` | = Mac mini |
| | `.ilean` | `c72110016238` | `f9eb8c46c369` | `f9eb8c46c369` | = Mac mini |
| `Analysis/Calculus/ContDiff/FaaDiBruno` | `.olean.private` | `9cc71d78c3ee` | `e46e4bd4327b` | `e46e4bd4327b` | = Mac mini |
| | `.ilean` | `10b70a85274c` | `fd62916a0098` | `fd62916a0098` | = Mac mini |
| `Analysis/Calculus/IteratedDeriv/FaaDiBruno` | `.olean.private` | `23b80dea2b63` | `523e770d7a52` | `523e770d7a52` | = Mac mini |
| | `.ilean` | `92b2ffb57c07` | `29becad153e6` | `29becad153e6` | = Mac mini |
| `Analysis/Normed/Module/Alternating/Basic` | `.olean.private` | `19515ce39aca` | `c5c1f18c1299` | `c5c1f18c1299` | = Mac mini |
| | `.ilean` | `8623ff254daf` | `db1d2b08161a` | `db1d2b08161a` | = Mac mini |
| `CategoryTheory/GuitartExact/VerticalComposition` | `.olean.private` | `4671264b88b0` | `62ca460f91df` | `62ca460f91df` | = Mac mini |
| | `.ilean` | `75e3b335626d` | `43e6567ae87b` | `43e6567ae87b` | = Mac mini |
| `Computability/PartrecCode` | `.olean.private` | `46cf5d26562e` | `1a1f4740233b` | `1a1f4740233b` | = Mac mini |
| | `.ilean` | `691f0d8f8d87` | `1ada98e8f2ef` | `1ada98e8f2ef` | = Mac mini |
| `Data/WSeq/Basic` | `.olean.private` | `525d80b25dc4` | `c9e41e9bd7fb` | `c9e41e9bd7fb` | = Mac mini |
| | `.ilean` | `b542168a5db9` | `c24f06ad3b5d` | `c24f06ad3b5d` | = Mac mini |
| `Data/WSeq/Relation` | `.olean.private` | `9fee08ed99e6` | `5d930dcb8975` | `5d930dcb8975` | = Mac mini |
| | `.ilean` | `856835c7d8ea` | `3b27e33271fc` | `3b27e33271fc` | = Mac mini |
| `RingTheory/MvPolynomial/MonomialOrder` | `.olean.private` | `1970ebfca3a7` | `cc1aa82b6025` | `cc1aa82b6025` | = Mac mini |
| | `.ilean` | `a31b60674fa6` | `0733ef090559` | `0733ef090559` | = Mac mini |
| `Tactic/NormNum/Ineq` | `.ilean` | `37053633dd82` | `040f88d61796` | `040f88d61796` | = Mac mini |
| `Algebra/Homology/Bifunctor` (control) | all 6 | (equal to each other) | equal to the cache | equal to both | equal |

The 4 modules whose import closure includes another of the differing ones (`ContDiff/FaaDiBruno`, `IteratedDeriv/FaaDiBruno`, `WSeq/Relation`, `MonomialOrder`; none with `import all`) were elaborated here on top of the cache's dependencies and on the Mac mini on top of B's. They give the same as the Mac mini anyway: in these modules, the private part of the dependencies does not change the result.

## What this says, by the pre-registration's rule

- **The 11 «= Mac mini»: it is not the platform.** With the same Lean, the same sources and the same dependency cache, macOS arm64 (Mac mini) and Linux x86_64 (guerra) give the same byte for byte; the official cache gives something else. The `lean` binary, the toolchain's `.olean` files, the `libc`, the page size and the memory allocator are ruled out as the cause, for these 11 modules.
- **T says that Lake sees the same inputs as in CI:** the `depHash` that the cache stores in each `.trace` (computed where the cache was compiled) is the one Lake computes on guerra, in all 12. That covers the Lean version, the source hash, the `-D…` options Lake passes to `lean` and the imported artifacts. Whatever explains it must lie outside what Lake records.
- What remains, **untested**: how CI builds the cache. For example, that those artifacts come from a build with a different `lean` binary under the same version name, with environment variables or options that do not enter the trace (`--wfail`, `-K…`, `LEAN_…`), under conditions that change the numbering (load, order), or that they were uploaded from another run. The Mac mini exploratory runs had already ruled out `lean`'s threads and machine randomness, and B's full build (with 10 processes at once and load 31) also gave B.

## Measurement: what it cost

| | Value |
|---|---|
| Whole run | **524.8 s (8.7 min)**: `preparar` 18.9 s, `cache_get` 243.4 s (compile the `cache` executable and download and unpack 2,376 files), `reelaborar` 246.5 s, the rest under 2 s |
| Each elaboration (r1 / r2) | From 2.5 s (`VerticalComposition`) to 15.6 s (`ContDiff/FaaDiBruno`); the first build, 115.5 s (cold disk) |
| Memory | Minimum available WSL memory 6.50 GB of 7.6; the largest `lean`, 1.27 GB of RSS |
| Project disk (`du`) | 2.79 GB in total: Mathlib artifacts 2.11 GB, compressed cache 0.16 GB, copies 0.08 GB, mathlib sources 0.15 GB |
| Free disk on C: | 13.18 GB at the start of the run, **minimum 9.63 GB**, 10.10 GB at the end. The brake (4 GB) did not trip |
| What stayed used on C: | The WSL disk does not shrink: `ext4.vhdx` went from 12.34 GB (before this work) to 17.14 GB, and C: from 15.26 GB free to 10.27 GB (toolchain, trials and run). Inside WSL ≈ 7 GB were left free for reuse, after deleting everything |

## What was left on guerra

- Deleted: the project (`~/tc022al/w`: sources, cache, copies), the repo clone, the bundle, the staging files in `C:\Users\criguex` and the scheduled task `TC022a-L`. The v4.33.1 toolchain was uninstalled (`elan toolchain uninstall`); elan stayed (14 MB, no toolchains).
- Left, in `~/tc022al` (312 KB): `lanzar_guerra.sh`, `instalar-elan.log`, `TC022a-L.lanzador.log`, `TC022a-L.hecho` and `repetir/` with the 6 scripts, `reelaborar.json`, `veredictos.json`, `tabla.tsv` and `hashes_copias.sha256` (the SHA-256 of the 564 copies of the cache and of the repetitions). With that it can be repeated without Mathlib: Lean v4.33.1 has to be installed again.
- Nothing in `predictor-debugger`, `sqe-prueba-linux`, `run_r1_linux.sh`, `tc024`, `tc025` or `node` was touched.

## Video

`evidence/TC022a-L/video/TC022a-L.mp4` (and `.gif` and `.cast`), made on the MacBook with `tools/video_terminal.py` from the `script -T` recording: **5× and with pauses trimmed to 1.5 s**, 18 s of video for 524.8 real seconds. It does not show the real time; the data are in `TC022a-L.video.json`.

## What this shows and what it does NOT show

- **Shows:** for Mathlib `0df444a` with Lean v4.33.1, the 10 `.olean.private` and 11 `.ilean` files that in TC022a differ between the official cache and the Mac mini come out on Linux x86_64 (guerra, WSL2) equal to the Mac mini's, byte for byte and reproducibly, and different from the cache. With the same Lake `depHash` as the cache.
- **Does NOT show:**
  - What Mathlib's CI does differently. It only rules out the platform (macOS arm64 versus Linux x86_64) and what Lake records in the trace.
  - That the cache is right or wrong. The kernel was not run. The public types were equal (TC022a); these are different proofs of the same statements.
  - That it holds for other modules or other versions of Mathlib: these 12 were looked at.
  - WSL is not a native Linux (the kernel is Microsoft's). For Lean it is Linux x86_64, but it was not compared with a native machine.
  - Elaborating a single module on top of the cache does not reproduce a full CI build.
  - Anything about Alpöge's proof or about RH.
  - An AI ran it: it is not an independent reproduction.
