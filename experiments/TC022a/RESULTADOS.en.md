Spanish original: [RESULTADOS.md](RESULTADOS.md). Translated with AI assistance; if they differ, the Spanish original prevails.

# TC022a · Results: the official Mathlib cache versus compiling Mathlib from source

Pre-registration: [prereg/TC022a-cache-de-mathlib-contra-fuente.md](../../prereg/TC022a-cache-de-mathlib-contra-fuente.md), commit `0734965`, made after the pilot and before the run. Lean project and scripts: commit `6ea957f`, and `9a43fe9` (the `caches` step also looks at `B/.lake/cache`). Exploratory runs registered after seeing the results: [TC022a-x](../../prereg/TC022a-x-reelaborar-modulos.md) (commit `a4b924f`) and [TC022a-y](../../prereg/TC022a-y-hilos.md) (commit `6bb7524`).

AI use: an AI assistant (Claude Code, Opus 5.5, as a subagent on Cristian's MacBook) designed, wrote and ran it at Cristian Guerra's request. **It is not an independent reproduction.**

## In one line

The cache's 8,691 public `.olean` files are **identical byte for byte** to those that come out of compiling Mathlib on the Mac mini, and `#print axioms` gives the same. But **10 `.olean.private` files differ**: in 4 modules the proofs of some theorems use other auxiliary lemmas (`_simp_1_N`, `_abel_1_N`), and the Mac mini generates 6 more private constants. On the Mac mini the result is deterministic (11 elaborations per module, with 1 to 64 threads, all equal to B and none to the cache). **H3a, H3b and H5 failed.**

## Where and with what it ran

Cristian's Mac mini (`Mac-mini-de-CRIS.local`, Apple M2 Pro, 10 cores, 16 GB, macOS 26.2, Darwin 25.2.0 arm64). Lean `v4.33.1` from elan (the githash `819816b2e0a3…` is in the header of each `.olean`), Mathlib `0df444a360eaa60ab8c11dca51a86af692955474`. `tools/evidencia.py`, `sellar.py` and the scripts ran with Homebrew's `python3` (3.15.0).

| Receipt | What it runs | Code | Duration | `cambios_sin_commit` |
|---|---|---|---|---|
| `evidence/TC022a/TC022a.run.json` | `asciinema rec … -c "bash experiments/TC022a/correr.sh evidence/TC022a auto"` | 0 | 4,146.04 s (69 min) | false |
| `evidence/TC022a-x/TC022a-x.run.json` | `correr_x.sh` (exploratory) | **1** (`entorno` step; see below) | 216.03 s | false |
| `evidence/TC022a-x-b/TC022a-x-b.run.json` | `correr_x_b.sh`, the same with the `entorno` step fixed | 0 | 231.73 s | false |
| `evidence/TC022a-y/TC022a-y.run.json` | `correr_y.sh` (thread exploratory run) | 0 | 301.79 s | false |

Each step was sealed line by line (`*.tsv`), the terminal recorded with asciinema and the launchers (outside the repo on the Mac mini) copied unchanged into `lanzadores-macmini/`. The evidence was committed on the Mac mini and reached the MacBook via `git bundle`; there I checked the SHA-256 of the inputs, outputs and results of the four receipts: all match.

## Declarations

- **Pilot before the pre-registration** (`piloto/`): 12 minutes of `lake build --no-cache Statements` on a clean copy, cut with `SIGINT`, 2,575 modules. I compared nothing from the pilot with the cache. It was deleted.
- **Threads:** `auto`. Lake ran up to 10 `lean` processes at once (`recursos.csv`).
- **TC022a's `entorno` step did not record the Lean version:** `lean --version` and `lake --version` failed with «no default toolchain configured» because the repo root has no `lean-toolchain`. The step exited with 0 anyway (the last command on the line was `ls`). The version is given by the `lean-toolchain` of `lean-tc022a/` (an input of the receipt) and by the header of the `.olean` files. In TC022a-x the same error did give code 1; that is why TC022a-x-b exists.
- **`evidence/TC022a/huella_diff.tsv` got mixed up.** The step was called `huella_diff`, so `sellar.py` wrote its log to `huella_diff.tsv`, and the step's command wrote the list of differences to the same file. The receipt's file is a mix of both (its hash in the receipt is that of the mixed file). The full list, as it was left on the Mac mini (`~/Projects/tc022a-lean/huella_diff.tsv`, 20 lines, SHA-256 `53033b6b…08f0`), was copied **afterwards** into `posterior/huella_diff_completo.tsv`. It is not part of any receipt. FINDINGS F15.
- **The free disk that `df` measures is useless for measuring what the test took.** It dropped from 33.9 GB to 16.5 GB during B's build and then **rose** to 32.5 GB with B almost finished: macOS freed space on its own (purgeable space). What each copy took comes from `du` (`disco` step).
- **The `.setup.json` files are excluded from the comparison** (Lake's input to `lean`, with absolute paths). The cache has none: A has 12, from the modules it compiled on the machine (the `cache` executable and `Statements`), and B has 8,691.

## Hypotheses

| Id | What | Prediction (confidence) | Observed | Verdict |
|---|---|---|---|---|
| S | Clean copies at the start | PASS (0.95) | The 9 packages of A and B at their commit, `git status --porcelain --ignored` empty, 0 build artifacts | PASS, as predicted |
| H1 | Both compile | They compile (0.90) | A: `cache get` 0 (downloaded 8,690 files in 50 s), `build Statements` 0. B: `build --no-cache` 0, 8,691 modules «Built» in 3,523.6 s | As predicted |
| H2 | Same set of `.olean` | Same (0.85) | 8,691 in each copy (8,312 from mathlib, 378 from dependencies and `Statements`), none only in A or only in B | As predicted |
| H3a | `.olean`, `.olean.server`, `.olean.private` identical | Identical (**0.55**) | `.olean`: 8,691 of 8,691 equal. `.olean.server`: 8,690 of 8,690 equal. **`.olean.private`: 10 of 8,690 differ** | **FAILS** |
| H3b | Other artifacts identical | Identical (0.50) | `.c`, `.ir`, `.ir.sig` and their `.hash`: all equal. **`.ilean`: 11 of 8,691 differ** (the 10 above and `Mathlib/Tactic/NormNum/Ineq`), with their 11 `.ilean.hash`, and the 10 `.olean.private.hash` | **FAILS** |
| H4 | `#print axioms` (4 statements and 8 Mathlib theorems) | Same output (0.95) | Identical: all 12 give `[propext, Classical.choice, Quot.sound]` in A and in B | As predicted |
| H5 | Fingerprint of the whole environment | Same fingerprint (0.90) | **Different**: A has 771,134 constants and B 771,140; 20 lines differ | **FAILS** |
| — | If H3 fails, H5 stays the same | 0.6 | H5 also fails | **FAILS** |
| F-A | Timestamps of A | 0 earlier (0.70) | 130,472 files, 0 earlier than the start of `cache get` (from 5.6 s to 95.6 s after) | As predicted |
| F-B | Timestamps of B | 0 earlier (0.97) | 139,048 files, 0 earlier than the start of the build (from 6.1 s to 3,524.6 s after) | As predicted |
| C-vacía | B did not use a cache | PASS (0.95) | `xdg-B` empty, `B/.lake/cache` does not exist; `~/.cache/mathlib` still has 17,721 files and the same most recent one | PASS |
| K0 | A against A | PASS (0.99) | 0 differing | PASS |
| K1 | One byte changed and one `.ilean` deleted in a clone of A | PASS (0.95) | Flags only `RiemannZeta.olean` (1 byte, position 29,224) and only `HurwitzZeta.ilean`; A's `.olean` did not change | PASS |

**9 of 13 as predicted; H3a, H3b, H5 and the conditional prediction failed.** The run is valid (`corrida_valida: true`): all necessary steps and the controls passed.

### How many differ and which

All in the `mathlib` package; none in the dependencies or in `Statements`. None changes the header (88 bytes).

| Module | `.olean.private` A → B | What changes in the fingerprint |
|---|---|---|
| `Algebra/Homology/BifunctorHomotopy` | 761,976 → 764,160 bytes (from byte 88) | The proof of `HomologicalComplex.mapBifunctorMapHomotopy.comm₁` (same type, different value). A's private lemma `…comm₁._abel_1_3` is `…_abel_1_4` in B, and B also has `…_simp_1_3` |
| `Algebra/MvPolynomial/Rename` | 777,864 → 779,536 (from 88) | The proof of `MvPolynomial.coeff_killCompl`; B has a `…coeff_killCompl._simp_1_1` that A does not |
| `Computability/PartrecCode` | 1,671,720 → 1,675,688 (from 88) | The auxiliary definition `Nat.Partrec.Code.evaln_mono._f` (same type, different value); B has `…evaln_mono._simp_1_18` and `_simp_1_19` |
| `RingTheory/MvPolynomial/MonomialOrder` | 1,678,112 → 1,681,632 (from 88) | The proof of `MonomialOrder.sPolynomial_decomposition`. A's lemmas `_simp_1_2` and `_simp_1_3` are `_simp_1_4` and `_simp_1_5` in B (same type and value), and B has `_simp_1_1` and another `_simp_1_2` |
| `Analysis/Calculus/ContDiff/FaaDiBruno` | same size, 27 bytes differ | Nothing |
| `Analysis/Calculus/IteratedDeriv/FaaDiBruno` | same size, 1,575 bytes | Nothing |
| `Analysis/Normed/Module/Alternating/Basic` | same size, 27 bytes | Nothing |
| `CategoryTheory/GuitartExact/VerticalComposition` | same size, 9 bytes | Nothing |
| `Data/WSeq/Basic` | same size, 72 bytes | Nothing |
| `Data/WSeq/Relation` | same size, 431 bytes | Nothing |

- In the fingerprint, no **public** theorem changes type: the 4 that change (3 theorems and an auxiliary definition `_f`) have the same type hash and a different value hash. Everything that appears or disappears is private and auxiliary. B has 6 more constants than A.
- In the 6 same-size modules the fingerprint sees nothing: same constants, with the same structural hashes. **I did not measure what changes in those bytes.** `Expr.hash` does not look at everything (for example, I believe it ignores the names of bound variables), but I did not check it.
- `NormNum/Ineq` changes only in the `.ilean`.

## Exploratory runs: cache or machine? (TC022a-x, TC022a-x-b and TC022a-y)

Each of the 11 modules was elaborated again with the same command Lake uses, from B and with the output in a temporary folder: 3 times in TC022a-x, 3 in TC022a-x-b and once each with `LEAN_NUM_THREADS` = 1, 2, 4, 16 and 64 in TC022a-y. That is **11 elaborations per module**. Plus 4 control modules (6 times each).

| Id | Prediction (confidence) | Observed | Verdict |
|---|---|---|---|
| X1 | Some repetition comes out different from the others or from B: the build is not deterministic (0.6) | The 11 × 6 = 66 repetitions of x and x-b give exactly B's `.olean.private` and `.ilean` | **FAILS**: on the Mac mini it is deterministic |
| X2 | Public `.olean` equal in all cases (0.9) | Equal to A and B in the 15 × 6 repetitions | As predicted |
| X3 | The 4 controls, everything equal (0.9) | All extensions equal to A and B, 6 of 6 times | As predicted |
| X4 · measurement | How many repetitions give A's result? | **None**. Of the 10 modules with a differing `.olean.private`, no repetition reproduces the cache's | — |
| Y1 | Some thread count changes the result (0.55) | With 1, 2, 4, 16 and 64 threads, the 11 modules give the same as B | **FAILS** |
| Y2 | Some thread count reproduces A's (0.45) | None | I predicted «yes» with 0.45: **FAILS** |
| Y3 | Public `.olean` equal (0.9) | Equal | As predicted |

Reading (unproven): the difference is not Mac mini randomness or `lean`'s thread count. What remains is something on the side of Mathlib's CI: the platform (Linux x86_64), the load, the order in which Lake launches the modules, or something else. **I did not test it.** The next step would be to elaborate those modules on Linux x86_64 (for example with OrbStack, which already runs on the Mac mini, though it would be arm64 unless emulated, or on war with WSL).

## Measurement: what it cost

| | Value |
|---|---|
| B's build (`lake build --no-cache Statements`) | **3,523.6 s (58.7 min)**, 8,691 modules. The sum of the per-module times that Lake prints is 34,251 s (≈9.7 modules at once on average). The slowest: `Mathlib.Algebra.Homology.LocalCohomology`, 101 s |
| Full TC022a run | 4,146 s (69 min); A (`cache get` and `build`) 1.6 min, control 2.6 min, comparison, axioms and fingerprints about 4.5 min |
| Memory and load during B | Minimum free memory 46 %, swap unchanged (84.69 MB the whole time), up to 10 `lean` processes and 11.3 GB of summed RSS, maximum load 31.1 |
| B's disk (`du`) | Build artifacts: **12.5 GB** (mathlib 12.1 GB, of which 1.9 GB are `.setup.json`; dependencies 0.35 GB) |
| A's disk (`du`) | Artifacts: 7.1 GB (mathlib 6.8 GB). Compressed cache downloaded to `xdg-A`: 0.45 GB |
| Disk brake (10 GB) | It did not trip. The `df` minimum was 16.5 GB (see the declaration about `df`) |

**The pre-registration's estimate against what was observed:** the pilot estimated 2 to 4 h (cap of 5 h) and B took 59 min: the modules in the second half were not slower than those of the pilot. B's estimated disk was 9 to 11 GB and it was 12.5 GB.

## What was left on the Mac mini

- `~/Projects/tc022a-lean/B`: Mathlib `0df444a` compiled from source (**13 GB**). It is useful to repeat TC022a-x and TC022a-y and as a cache-free base for TC022b. It is deleted with `rm -rf ~/Projects/tc022a-lean` if it will not be used.
- `~/Projects/tc022a-lean/huella_{A,B}.sorted` (62 MB each) and `huella_diff.tsv`: the full fingerprints.
- `~/Projects/riemann-qa-evidence-tc022a` (192 MB): the repo clone with the `tc022a` branch and its evidence.
- `~/Projects/tc022a*-lanzar.{sh,log}`: the launchers (copied here).
- Deleted: A (7.8 GB), the downloaded cache (`xdg-A`), the control clone K, the pilot and the bundles. `~/.cache/mathlib` and the TC018 copy were not touched. Free disk at the end was 40.2 GB (33.9 GB at the start; see the declaration about `df`).

## Videos

Made on the MacBook. None shows the real time; the real duration is in each `.video.json`.

- `evidence/TC022a/video/TC022a.mp4`: the registered run (4,146 real seconds, 49.4 s of video). Made with `agg` and `ffmpeg` by hand: pauses trimmed to 0.005 s and 10 frames per second, so that the build hour fits in about 40 s. **No GIF**: it weighed 28 MB with these options, and 320 MB (GIF) plus 63 MB (MP4) with `tools/video_cast.py`'s (0.02 s pause), which I deleted. The exact command is in `TC022a.video.json`.
- `evidence/TC022a-x/video/TC022a-x.{gif,mp4}`, `evidence/TC022a-x-b/video/TC022a-x-b.{gif,mp4}` and `evidence/TC022a-y/video/TC022a-y.{gif,mp4}`: with `tools/video_cast.py` (1×, pauses at 1.5 s).

## What this shows and what it does NOT show

- **Shows:** for Mathlib `0df444a` with Lean v4.33.1, everything a module exports (`.olean` and `.olean.server`) and the compiled code (`.c`, `.ir`) of the official cache are identical byte for byte to what the Mac mini compiles, and `#print axioms` of Alpöge's statements and of 8 Mathlib theorems gives the same. What differs is in the `.olean.private` of 10 modules and in 11 `.ilean` files: the proofs of 4 declarations use other private auxiliary lemmas, and on the Mac mini that result is reproducible.
- **Does NOT show:**
  - That the cache's proofs are correct. The kernel was not run here on the cache (`leanchecker`), nor on B. That there are differences does not mean that one of the two is wrong: the types are the same and they are different proofs of the same statement. Nor does it mean that they are right.
  - Why they differ. `lean`'s threads and Mac mini randomness were ruled out; the platform and the CI were not tested.
  - That Mathlib declares something false with `platformIndependent := true`: that option says the artifacts can be used on another platform, not that they come out the same when compiled there.
  - Anything about Alpöge's proof or about RH. It does not cover TC022b (an `.olean` planted in the local cache).
  - The `.olean` files of `Init`, `Std` and `Lean` come with the toolchain and were not compared.
  - H5 uses a non-cryptographic structural hash.
  - An AI ran it: it is not an independent reproduction.
