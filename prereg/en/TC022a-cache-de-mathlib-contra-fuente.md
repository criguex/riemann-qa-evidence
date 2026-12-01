Translation of [prereg/TC022a-cache-de-mathlib-contra-fuente.md](../TC022a-cache-de-mathlib-contra-fuente.md), registered on 2026-11-25. Translated with AI assistance after registration; the Spanish original is the registered document and prevails.

# Test TC022a · Is the official Mathlib cache the same as compiling Mathlib from source?

Registered on 2026-11-25, after a short pilot (declared below) and before the registered run. It is the first part of TC022, "poisoned cache" ([`docs/BRIEF-fase-build-alpoge.md`](../../docs/BRIEF-fase-build-alpoge.md)).
The readable version is in [`features/alpoge/10-cache-de-mathlib.feature`](../../features/alpoge/10-cache-de-mathlib.feature).

AI use: designed, written and run by an AI assistant (Claude Code, Opus 5.5, as a subagent on Cristian's MacBook) at the request of Cristian Guerra. The predictions come from the assistant's reasoning. **It is not an independent reproduction.**

## Why

TC018 and TC023 used the Mathlib `.olean` files downloaded by `lake exe cache get`: files compiled in Mathlib's CI (Linux x86_64) and served from `lakecache.blob.core.windows.net`. Nobody in this repo compiled them. `#print axioms` and the kernel read what those `.olean` files say; if the cache carried something different from what comes out of the source, everything that relies on it would inherit the difference. Here the cache is compared with a build of Mathlib from source, on the same machine, with the same toolchain.

## Fixed inputs

- **Machine:** Cristian's Mac mini (Apple M2 Pro, 10 cores, 16 GB, macOS 26.2, arm64). The cache comes from Linux x86_64: the comparison is **across platforms** as well as between cache and source.
- Lean `v4.33.1` (elan toolchain, the same binary for A and B), Mathlib `0df444a360eaa60ab8c11dca51a86af692955474` and the 9 packages of the `lake-manifest.json` of `lean-alpoge/` (TC018), at the same commits.
- Project `lean-tc022a/`: `Statements.lean` and `lean-toolchain` copied byte for byte from `lean-alpoge/`, the same `lake-manifest.json` (only the `name` field changes) and the same `leanOptions`. A single target: `Statements` (which does `import Mathlib`).
- **Sources of the two copies:** the git checkouts of `~/Projects/riemann-qa-evidence-tc018/lean-alpoge/.lake/packages`, cloned with `cp -cR` (APFS copy) and cleaned with `git clean -ffdxq`, which deletes `.lake/` and everything unversioned or ignored. The `fuentes_*_antes` step requires each package to be at the manifest's commit, `git status --porcelain --ignored` to come out empty and **no** build artifact (`.olean`, `.ilean`, `.c`, `.ir`…) to be in the copy.
- **Copy A (official cache):** `~/Projects/tc022a-lean/A`. `lake exe cache get` with `XDG_CACHE_HOME` pointing to an empty folder (`xdg-A`), so it **downloads again** the whole cache from the official server and does not use the one in `~/.cache/mathlib` left by TC018. Then `lake build Statements` (only compiles `Statements`).
- **Copy B (from source):** `~/Projects/tc022a-lean/B`. `lake build --no-cache Statements` with `XDG_CACHE_HOME` and `MATHLIB_CACHE_DIR` in an empty folder (`xdg-B`), `LAKE_CACHE_DIR=` (empty: disables Lake's system cache), `LAKE_NO_CACHE=1` and `LAKE_ARTIFACT_CACHE=false`. `cache` is never called. Both copies run with `env -i` and only `HOME`, `PATH`, `LANG`, `USER` plus those variables.
- **Threads:** `auto` (what Lake decides). In the pilot Lake ran up to 10 `lean` processes at once, free memory did not drop below 60 % and swap did not grow. If the disk brake fires or the run crashes because of memory, it is repeated as `TC022a-b` with a lower `LEAN_NUM_THREADS` and this is declared.
- **Brake:** every 30 s the disk is measured; if it drops below **10 GB free**, `SIGINT` to `lake` and this is noted in `freno.txt`.
- Each step is sealed line by line with `experiments/B0/sellar.py`, the whole run inside `tools/evidencia.py` and the terminal recorded with asciinema.

## What is compared

`experiments/TC022a/comparar.py` walks `lib/lean` and `ir` of the `.lake/build` of each package and of the project, in A and in B, and compares each file by SHA-256 (key: package + relative path). Excluded, and counted separately: the `.trace` and `.log.json` files (build log and inputs), the `.setup.json` files (the input Lake passes to `lean`, with absolute paths), and what the compilation of the `cache` executable leaves in A (mathlib `Cache.*` modules, `.o`, `.rsp`). For each different `.olean` it measures sizes, whether the header changes (88 bytes: magic, version, githash and base address) and the first different byte.

## Hypotheses

| Id | What | Prediction | Confidence | Rule |
|---|---|---|---|---|
| S | Both copies start clean | PASS | 0.95 | `fuentes_A_antes` and `fuentes_B_antes` with code 0 |
| H1 | Both compile | A: `cache get` and `build` with 0; B: `build --no-cache` with 0 | 0.90 | Exit codes |
| H2 | Same set of modules | The set of `.olean` files is the same in A and in B (not counting `Cache.*`) | 0.85 | None "only in A" or "only in B" |
| H3a | `.olean`, `.olean.server` and `.olean.private` | **Byte-for-byte identical** | **0.55** | 0 different. If not, it is published how many differ, in which packages and in which part of the file |
| H3b | The other compared artifacts (`.ilean`, `.c`, `.ir`, `.ir.sig`, `.hash`…) | Byte-for-byte identical | 0.50 | 0 different, by extension |
| H4 | `#print axioms` of the 4 statements in `Statements` and of 8 Mathlib theorems (`Axiomas.lean`) | Same output in A and in B | 0.95 | Identical text and code 0 in both |
| H5 | Fingerprint of the whole environment (`Huella.lean`: name, declaration kind, universes and structural hash of the type and value of **each** constant of `import Mathlib` + `Statements`) | Same fingerprint | 0.90 | Equal SHA-256 of the sorted list |
| F-A | Dates of A's artifacts | None earlier than the start of `cache get` | 0.70 | `fechas_A` |
| F-B | Dates of B's artifacts | None earlier than the start of the build: everything was compiled in this run | 0.97 | `fechas_B` |
| C-vacía | B used no cache | `xdg-B` is still empty at the end | 0.95 | `caches` step |
| K0 | Control: A against A | 0 different | 0.99 | `control.py` |
| K1 | Control: in a clone of A, **one** byte of `Mathlib/NumberTheory/LSeries/RiemannZeta.olean` is changed and `HurwitzZeta.ilean` is deleted | The comparator flags exactly that `.olean` (1 byte, at that position) and that `.ilean`, and nothing else; A's `.olean` does not change | 0.95 | `control.py` |
| M · measurement | Time of `build_B`, modules compiled, disk of A and of B, RAM and load | No verdict prediction; estimate below | — | Published as is |

### Why 0.55 for H3a

For "identical": Mathlib's `lakefile.lean` declares `platformIndependent := true` ("Mathlib oleans are built on Linux CI and used across platforms"), both platforms are 64-bit and little-endian, the header carries the same Lean githash and a base address that comes from the module name, and the CI compiles with the same options (`lake build -q --iofail Mathlib …`). Against: Lean 4 elaborates in parallel and I do not know whether the order of the entries of the environment extensions or the auxiliary names stay fixed under any thread order; I do not know whether any data depends on the platform or on the path. If they come out different, I predict (with less confidence, 0.6) that H5 stays the same: differences of form, not of content.

## Estimate (from the pilot, conservative)

- **Time of B:** the pilot compiled 2,575 modules in 12.2 min (the first ones, the lightest). The full build is about 8,700. With the rest at 1 module/s it would be 1.7 h more; with 0.6 modules/s, 2.8 h. **I estimate 2 to 4 h; conservative bound, 5 h.**
- **Disk:** the pilot took 3.1 GB for those 2,575 modules (mathlib: 2.74 GB, of which ~0.28 MB per module in `.setup.json`). Projected: **B ≈ 9 to 11 GB**. A ≈ 6.9 GB of artifacts (what the TC018 copy takes today) plus ~0.9 GB of compressed cache in `xdg-A`. Total ≈ 17 to 19 GB out of 34 GB free: about 15 GB remain, above the 10 GB brake.

## Rules

- **No step is skipped because another fails.** The summary (`resumen.py`) exits with 0 if the run counts as a measurement (necessary steps with 0 and controls K0 and K1 in PASS) and with 1 if not. Whether each prediction was met is stated by the `todo_como_se_predijo` field, not by the exit code.
- If a run goes wrong, it is repeated with another id (`TC022a-b`, …) and this is declared. **No file of a receipt is moved** (FINDINGS F9). The predictions are not adjusted after seeing results.
- If H3a fails, the analysis of how the `.olean` files differ beyond what `comparar.py` measures is **exploratory, with no prediction**, and is marked as such.

## What this does NOT show

- **Nothing about Alpöge's proof** or about RH: `Main` is not compiled here.
- If A and B come out identical, it says that **this** cache, for **this** commit, today, is what the source gives on this machine. It does not say that the server cannot serve something else tomorrow or for another commit, and it does not cover the TC022b attack (an `.olean` planted in the local cache).
- Compiling from source trusts the same Lean v4.33.1 binary (downloaded by elan) and its `.olean` files for `Init`, `Std` and `Lean`, which come precompiled with the toolchain and are not compared.
- The sources of A and B are clones of the TC018 git checkouts: the commit and a clean tree are checked; they are not cloned again from GitHub.
- H5 uses a 32-bit structural hash per expression, not a cryptographic one.
- An AI runs it: it is not an independent reproduction.

## Seen before registering (declared)

- **Pilot** (`experiments/TC022a/piloto/`): a clean copy, set up the same way as B, ran `lake build --no-cache Statements` for 12 minutes and was cut with `SIGINT`. It compiled 2,575 modules without errors and measured pace, RAM, load and disk. **I did not compare any file from the pilot with the cache** and it was deleted afterwards.
- In the TC018 copy (cache): 8,322 `.olean` files in mathlib (8,312 plus 10 `Cache.*`), 378 in the dependencies, 8,690 files in the cache download, the header of an `.olean` (`olean`, version, `4.33.1`, githash `819816b2…`, base address) and Mathlib's `lakefile.lean` (`platformIndependent := true`, `restoreAllArtifacts := true`, ProofWidgets with `errorOnBuild` if it has to recompile its JS).
- I tested `Huella.lean` against the TC018 copy: it runs and gives 771,134 constants. I tested the names in `Axiomas.lean` with `#check` (not with `#print axioms`) against that same copy.
- I have not compiled any Mathlib `.olean` from source that could be compared, and I have not seen any comparison.
