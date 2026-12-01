Translation of [prereg/TC022a-L-linux.md](../TC022a-L-linux.md), registered on 2026-11-27. Translated with AI assistance after registration; the Spanish original is the registered document and prevails.

# Test TC022a-L · Do the 11 TC022a modules, elaborated on Linux x86_64, come out equal to the cache or to the Mac mini?

Registered on 2026-11-27, before running. After TC022a, TC022a-x, TC022a-x-b and TC022a-y (Mac mini) and after the trials declared below.

AI use: designed and run by an AI assistant (Claude Code, Opus 5.5, as a subagent on Cristian's MacBook) at the request of Cristian Guerra. **It is not an independent reproduction.**

Translator's note on names: the Spanish original calls the Windows machine «guerra» in this document; it is the same machine called "war" in the other pre-registrations. This translation writes "war" in the prose and keeps `guerra` unchanged inside paths, file names and commands.

## The question

TC022a found that the official Mathlib cache for `0df444a` and our own build on the Mac mini (macOS arm64) differ in 10 `.olean.private` and 11 `.ilean` files: private auxiliary lemmas with different numbering. On the Mac mini the result is deterministic (11 elaborations per module, with 1 to 64 threads, all equal to the Mac mini build and none to the cache). The reading, not tested, was that the difference comes from Mathlib's CI side. Mathlib's CI compiles on Linux x86_64. **If I elaborate those 11 modules on Linux x86_64, do they come out equal to the cache or equal to the Mac mini?**

## What I already saw (declared)

- Everything from TC022a and its exploratory tests ([RESULTADOS](../../experiments/TC022a/RESULTADOS.md)). The SHA-256 of the cache (A) and of the Mac mini (B), per module and extension, are in `evidence/TC022a-x-b/distintos.json` and `controles.json`; they are the ones the comparison uses.
- **Trials on war (Nov 27, before this pre-registration, deleted afterwards):**
  - I installed elan 4.4.0 and Lean v4.33.1 in war's `~/.elan` (3.0 GB; `~/tc022al/instalar-elan.log`). `lean --version`: `4.33.1, x86_64-unknown-linux-gnu, commit 819816b2e0a3…`, the same githash as the header of the TC022a `.olean` files.
  - `preparar.py` (depth-1 clones of the 9 packages): all 9 end up at their commit and clean; mathlib takes 152 MB.
  - `lake exe cache get Mathlib.Logic.Basic`: compiles the `cache` executable (26 jobs) and downloads 70 files in 18 s.
  - I deleted the artifacts of `Mathlib/Logic/Basic` and ran `lake build -v Mathlib.Logic.Basic` without `--no-cache`: Lake compiled **only** that module ("Built", 1 s) and replayed the 69 in its closure ("Replayed"), without downloading anything. The 6 extensions came out **equal to the cache**, twice, and so did the trace's `depHash`. `Logic/Basic` was identical in TC022a between the cache and the Mac mini, so this says nothing about the 11; it does say that the method works.
  - The `lean` command Lake runs (from the trace with `-v`): `LEAN_PATH=… lean <mathlib>/Mathlib/Logic/Basic.lean -o …/Basic.olean -i …/Basic.ilean -c …/Basic.c --setup …/Basic.setup.json --json`, the same one TC022a-x used on the Mac mini.
  - The whole `correr.sh`, with `Logic/Basic` and `Logic/Relation` instead of the 12 modules and another folder, inside `script -T`: all 9 steps ran; `comparar` gave 1 because those two modules are not in the Mac mini data (as it should). Afterwards I changed the `disco` step (`du` per folder, because `du -sk` of nested folders does not print them).
  - The import closure inside Mathlib (`cierre.py`, on the source): from 330 to 1,719 modules per module, 2,119 across the 12. Inside those closures there are 4 of the differing modules: `ContDiff/FaaDiBruno` imports `Alternating/Basic`; `IteratedDeriv/FaaDiBruno` imports the previous two; `WSeq/Relation` imports `WSeq/Basic`; `MonomialOrder` imports `MvPolynomial/Rename`. **None with `import all`.** Mathlib `0df444a` uses the module system (`module`, `public import`).
- The disk: C: had 15.26 GB free when the task was received; 14.78 GB before installing; 13.20 GB after the trials. The WSL disk does not shrink: what grows is not given back.

## What is done

On war (Windows with WSL Ubuntu 24.04, i7-12650H, 16 threads, WSL with 7.6 GB of RAM; user `cris`), launched as a Windows scheduled task (`conhost.exe --headless wsl.exe -u cris -e bash -l ~/tc022al/lanzar_guerra.sh TC022a-L tc022a-linux`, `ExecutionTimeLimit` 0, interactive session of `criguex`) on a clone of the branch's `git bundle`. `experiments/TC022a-L/lanzar_guerra.sh` runs `correr.sh` inside `tools/evidencia.py`, with the terminal recorded with `script -T` (there is no asciinema on war; as in B0). Each step is sealed with `experiments/B0/sellar.py`.

1. **`preparar`:** new project in `~/tc022al/w/proy` with the `lakefile.toml`, the `lake-manifest.json` and the `lean-toolchain` of `lean-tc022a/` (those of TC022a: Lean v4.33.1, Mathlib `0df444a360ea…`), and depth-1 clones of the 9 packages at their commit (`preparar.py`). If the folder already exists, it fails.
2. **`cache_get`:** `lake exe cache get` with the 12 modules (the 11 and the control). It downloads from the official cache only those modules and their import closure, not the whole cache: disk on war is scarce. It is the same cache, per module (C0 checks it).
3. **`cierre`:** import closure of each module and which of the 10 differing ones are in it (`cierre.py`).
4. **`reelaborar`** (`reelaborar_l.py`), module by module, in this order: the 11 from TC022a (`Algebra/Homology/BifunctorHomotopy`, `Algebra/MvPolynomial/Rename`, `Analysis/Calculus/ContDiff/FaaDiBruno`, `Analysis/Calculus/IteratedDeriv/FaaDiBruno`, `Analysis/Normed/Module/Alternating/Basic`, `CategoryTheory/GuitartExact/VerticalComposition`, `Computability/PartrecCode`, `Data/WSeq/Basic`, `Data/WSeq/Relation`, `RingTheory/MvPolynomial/MonomialOrder`, `Tactic/NormNum/Ineq`) and the control `Algebra/Homology/Bifunctor` (identical in TC022a and in the 6 repetitions of TC022a-x/x-b). For each one:
   - it hashes and copies all the cache's `lib/lean/M.*` and `ir/M.*` files, and reads the `depHash` from its `.trace`;
   - **2 repetitions:** it deletes all those files and runs, from the project,
     `env -i HOME PATH LANG=C.UTF-8 USER XDG_CACHE_HOME=~/tc022al/w/xdg LEAN_NUM_THREADS=2 LAKE_ARTIFACT_CACHE=false lake build -v Mathlib.X.Y`
     (without `--no-cache`: the dependencies stay those of the cache and Lake only compiles M). It keeps the whole log (`builds/*.log.gz`), hashes the outputs and copies them;
   - a repetition is **valid** if `lake` exits with 0, compiles exactly M (a single "Built" line, M's), there are no download lines and all outputs are later than the deletion;
   - at the end it puts the cache files back and checks their hashes, so that the following modules read the cache.
5. **`comparar`** (`comparar_l.py`): the 6 extensions of TC022a-x (`.olean`, `.olean.server`, `.olean.private`, `.ilean`, `.c`, `.ir`) of each repetition against the cache downloaded on Linux, against the cache the Mac mini downloaded (A) and against the Mac mini build (B).
6. **`hashes`** of all copies and **`disco`**.

Watcher every 15 s: free disk on C: (at `/mnt/c`), WSL disk used, available memory, load and `lean` processes (`recursos.csv`). **Brake:** if C: drops below 4 GB free, it writes `freno.txt`, interrupts `lake`, `lean` and `cache`, and runs no further step.

## Predictions

| Id | What | Prediction | Confidence |
|---|---|---|---|
| C0 · control | The cache downloaded on Linux is the same one the Mac mini downloaded: the 6 extensions of the 12 modules | Equal | 0.95 |
| V · control | The 24 repetitions are valid (code 0, only M is compiled, nothing downloaded, new outputs) and the cache ends up restored | PASS | 0.9 |
| K · control | `Algebra/Homology/Bifunctor`: the 6 extensions, in the 2 repetitions, equal to the cache and to the Mac mini | Equal | 0.9 |
| P | In the 11 modules, the extensions that were equal in TC022a (`.olean`, `.olean.server`, `.c`, `.ir`, and the `.olean.private` of `NormNum/Ineq`) come out equal to both in each repetition | Equal | 0.9 |
| D | On Linux it is deterministic: the 2 repetitions of each module give the same in the 6 extensions | Equal | 0.85 |
| T | The `depHash` of Lake's trace in each repetition is the cache's (Lake sees the same inputs as in the CI) | Equal in all 12 | 0.85 |
| **L1** | In the 21 extensions that differed in TC022a (10 `.olean.private` and 11 `.ilean`), the repetitions on Linux come out… | **equal to the cache**, in the 11 modules | **0.55** |
| | | equal to the Mac mini, in the 11 | 0.25 |
| | | something else (a mix across modules, or different from both) | 0.20 |
| M · measurement | Disk: free C: does not drop below 8 GB (the brake does not fire) | Yes | 0.8 |
| M · measurement | Time of the whole run | Less than 60 min | 0.85 |

Why I think L1 comes out "equal to the cache": with the module system, and with no `import all` in any of the differing modules, what each module reads from its imports are the public `.olean` files, which are byte-for-byte identical in the cache and on the Mac mini. Lean is the same version. What remains different between the CI and the Mac mini is the platform (`lean` binary, the toolchain's `.olean` files for `Init`/`Std`/`Lean`, `libc`, the memory allocator, 16 KB pages on macOS arm64 versus 4 KB on Linux x86_64) and how the CI builds. The confidence is low because I do not know which mechanism numbers the `_simp_1_N` differently, and because the CI may compile with options or an order that I do not reproduce here.

## Rule: what each result means

Per module, on its extensions that differed in TC022a: "= cache" if the 2 repetitions give the cache's in all of them; "= Mac mini" if they give B's in all of them; "neither" if they give neither one nor the other in any; "mixed" otherwise. Overall (L1):

- **All 11 "= cache":** the difference is **from the platform**: Linux x86_64 reproduces the cache and macOS arm64 does not, with the same Lean, the same sources and the same public inputs. It does not say which part of the platform.
- **All 11 "= Mac mini":** **it is not the platform**. It is something else on the CI side: versions, options, how it builds (order, load, incremental compilation) or something else. T helps to read it: if the `depHash` is the cache's, the options and inputs Lake sees are the same.
- **All 11 "neither":** Linux gives a third result; neither the platform alone nor the Mac mini explains the cache.
- **Mixed:** reported per module. The 4 modules whose closure includes another of the differing ones (above) are read more carefully: on the Mac mini they were elaborated on B's dependencies and here on the cache's. Without `import all` it should not matter, but I did not check it.
- **If D fails** for a module (the 2 repetitions differ), that module is "not deterministic on Linux" and does not count for "= cache" or for "= Mac mini".

**The run is valid** if C0, V and K pass. If C0 fails (the downloaded cache depends on the platform), L1 is compared against the cache downloaded on Linux and this is declared. If a run goes wrong because of a process error, it is repeated with another id (`TC022a-L-b`), with its own pre-registration, and noted in `experiments/G2/corridas-repetidas.tsv`. Files of a receipt are never moved.

## Budget

Disk: the cache of the closure (2,119 Mathlib modules, ≈ 24 % of the 8,691), estimated at 2 to 3 GB, plus ≈ 0.2 GB of sources and compressed cache; the toolchain (3.0 GB) is already there. RAM: one `lean` at a time with 2 threads (WSL has 7.6 GB). Time: 20 to 40 minutes.

## When finished

The project on war (`~/tc022al/w`: sources, cache, copies) and the repo clone are deleted, after bringing the evidence to the MacBook. Only what serves to repeat without Mathlib stays in `~/tc022al`: the scripts, `hashes_copias.sha256`, `reelaborar.json` and `veredictos.json`. The scheduled task is deleted. The toolchain is uninstalled (`elan toolchain uninstall`), so the space is freed inside WSL.

## What this does NOT show

- If it comes out "= cache", it says that **one** Linux x86_64 machine reproduces the cache; not that Mathlib's CI used this configuration, nor which part of the platform decides (the binary, the toolchain's `.olean` files, the `libc`, the page size or something else).
- WSL is not a native Linux: the kernel is Microsoft's (6.18, WSL2). For Lean it is Linux x86_64, but I did not check it against a native machine.
- Elaborating a single module, on top of the cache, does not reproduce a full CI build (order, load, parallel processes).
- That one of the two versions of the auxiliary lemmas is right or wrong: the kernel is not run. The public types were already equal (TC022a).
- Nothing about Alpöge's proof or about RH.
