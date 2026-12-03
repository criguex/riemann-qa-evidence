Spanish original: [RESULTADOS.md](RESULTADOS.md). Translated with AI assistance; if they differ, the Spanish original prevails.

# TC017 · Results

**Done.** The war part (H1 to H5, H7, K3 and M) ran on the B1-b build, in three runs: TC017 and TC017-b stopped at A2 because of two bottlenecks in our own tool, and **TC017-c counts**. The Mac mini part (H6, K1 and K2) is further down, unchanged.

Pre-registrations: [TC017-alpoge-axiomas.md](../../prereg/TC017-alpoge-axiomas.md) (commit `ef41bfd`); on war, [TC017-b-war-axiomas-entorno-lineal.md](../../prereg/TC017-b-war-axiomas-entorno-lineal.md) (`ce4e6b5`) and [TC017-c-war-nombres-de-modulo.md](../../prereg/TC017-c-war-nombres-de-modulo.md) (`8866638`), each one committed and pushed before its run; on the Mac mini, [TC017-b-macmini-nombres-de-archivo.md](../../prereg/TC017-b-macmini-nombres-de-archivo.md) (`9e255c2`). Plan: [docs/PLAN-fase-build.md](../../docs/PLAN-fase-build.md).

AI use: an AI assistant (Claude Code, Opus 5.5, as a subagent on Cristian's MacBook, with ssh to war and to the Mac mini) designed, wrote and ran it at Cristian Guerra's request. **It is not an independent reproduction.**

## In one line (war)

**The 5 theorems of `Main` use only `propext`, `Classical.choice` and `Quot.sound`**, by `#print axioms` and recomputed from the proofs. In the environment of `Main` (2,701,132 constants) there are 15 axioms, all from Lean and the same as in `import Statements`; **the project declares none and none of its 1,905,921 constants depends on another axiom**, including the 45 `…Cpt` constants of `CutMainCpt`. Nothing depends on `sorryAx`, `Lean.ofReduceBool` or `Lean.ofReduceNat`, and there are no `….native_decide.ax_…` axioms. H1 to H5, K3: as predicted. **H7 fails**: TC011's guard also flags `rhOfAll` (another declaration of type `RiemannHypothesis`) and, on its own copy of `CutMainCpt.lean`, gives an elaboration error and `sorryAx` in 4 declarations because it elaborates without the options of Alpöge's lakefile; with them (step A3-b), it compiles cleanly and with only the three axioms.

## The three runs on war

| Receipt | A2 tool | What happened | Duration | Code |
|---|---|---|---|---|
| `evidence/TC017/TC017.run.json` | `axiomas-entorno` | A1 and A3 finished. **A2 stopped** at 7 h in step 3 (FINDINGS F22) | 10.6 h | 0 (`resultados_faltantes`: `a2.json`) |
| `evidence/TC017-b/TC017-b.run.json` | `axiomas-entorno-b` | A1 and A3 finished. **A2 stopped** at 1 h 45 min, 70 min after the graph (F23; stopping it also took down `time` and `sellar.py`, F24) | 2.4 h | 0 (`resultados_faltantes`: `a2.json`) |
| **`evidence/TC017-c/TC017-c.run.json`** | `axiomas-entorno-c` | **Everything finished**. `resumen.py`: `corrida_valida: true` | 2.6 h | 0 |

The first two are in `experiments/G2/corridas-repetidas.tsv`, pointing to TC017-c. In all three, A1 and A3 gave exactly the same.

I checked on the MacBook, for the three receipts, the SHA-256 of the inputs (against the repo), the outputs (`.out`, compressed afterwards, and `.err`) and the results: they all match.

## Where and with what it ran

- **war** (Windows with WSL2, Ubuntu, kernel `6.18.33.2-microsoft-standard-WSL2`, 12 threads; WSL with 40 GB and 64 GB of swap). The B1-b tree in `/home/nse/alpoge_build/lean` (Alpöge's 175,187 modules, 186,200 with Lean and Mathlib), Lean `v4.33.1` (`819816b2`), Mathlib `0df444a` from the official cache (Cristian's decision of Nov 27). `lake build --no-build Main` exited with 0 in all three runs.
- **Tools:** `experiments/TC021/herramientas.sh` in `/home/nse/fase-build-herramientas` (lean4export, comparator, lean4lean, nanoda and the original `axiomas-entorno`, with rustup; exit 0, in `experiments/TC017/war/herramientas.log`). `landrun` was not copied: it belongs to TC019. `axiomas-entorno-b` and `-c` were compiled separately in the same folder (binary of `-c`: `51e6f5f0…6150`).
- **Launch:** each run as a Windows scheduled task (`AlpogeTC017`, `AlpogeTC017b`, `AlpogeTC017c`, deleted when done) that calls `experiments/TC017/lanzar_war.sh`, `lanzar_war_b.sh` or `lanzar_war_c.sh`, committed before each run. Each launcher runs the plan's command inside `tools/evidencia.py` and leaves a memory watcher outside the receipt (`experiments/TC017/war/*.vigia.tsv`).
- The repo reached war via `git bundle` + `merge --ff-only`. The receipts say `cambios_sin_commit: true`: on war, `evidence/B1/B1-c/` and B1's large uncompressed logs were uncommitted, and, in TC017-b and TC017-c, the evidence of the previous runs.

## Declarations

- **B1's log is a different file from the plan's.** The plan passes `evidence/B1/build.tsv.gz`, which does not exist: the evidence ended up in `evidence/B1/B1/` and `evidence/B1/B1-b/`. The three runs pass B1-b's to `correr.sh` (`evidence/B1/B1-b/build.tsv.gz`), the full build. It is an argument, not a script change.
- **Changes to the war environment during TC017** (performance only; they change no result):
  - `read_ahead_kb` of the WSL disk (`/dev/sdd`) from 8,192 to 128, on Nov 29 at 22:52 UTC, with TC017 at step 2 of A2. It stays like that (it does not survive a WSL restart). With 8 MB of read-ahead, importing `Main` read about 730 MB/s and took 44 to 59 min; with 128 KB, 5 to 7.5 min.
  - `vm.swappiness` at 10 between 01:05 and 01:07 UTC on Nov 30 (it went back to 60), and `drop_caches` once at 02:57 UTC.
  - I made all three, with TC017 running, to understand why A2 was not advancing. The last two did not change A2's speed (`drop_caches` did give Windows back about 13 GB for a while). TC017's A3 and all of TC017-b and TC017-c already ran with 128.
- **What did not come from the plan:** `axiomas-entorno-b` and `-c`, `correr_b.sh` and `correr_c.sh`, `guardian_b.py` and the new step A3-b are copies with their own pre-registration, committed and pushed before running. The TC017 scripts with a receipt were not touched.
- **Windows memory (for the next runs):** with WSL full (`vmmemWSL` at about 39 GB), Windows spent several hours with 1 to 3 GB of free virtual memory (committed memory), even though it had 10 to 12 GB of free physical memory. During TC017, sshd dropped connections for 9 minutes (Nov 29, 20:01 to 20:10 UTC) with 10.7 GB of free physical memory. Free physical memory gives no warning; committed memory does. A large part is taken by a Windows `python` that does not belong to this phase: Stable Diffusion Forge (`stable-diffusion-webui-forge\launch.py --api --port 7860`, open since Nov 25) with 17.7 GB committed, and ComfyUI with 2.2 GB. I did not touch them.
- **No unexpected axiom in a Mathlib auxiliary**, so the repeat against `~/Projects/tc022a-lean/B` on the Mac mini that the Nov 27 decision asks for was not needed. The 62 dependents of `lcProof` in libraries were already in `import Statements` (Mac mini part, below).

## Hypotheses and controls (war, TC017-c)

| Id | Prediction (confidence) | Observed | Verdict |
|---|---|---|---|
| H1 | `#print axioms` of the 5 theorems: exactly `[propext, Classical.choice, Quot.sound]` (0.85) | All 5: `[propext, Classical.choice, Quot.sound]` (the same in TC017 and TC017-b) | **PASS** |
| H2 | Recomputed = `#print axioms` for the 5 (0.9) | Equal, and also equal to `collectAxioms` | **PASS** |
| H3a | 0 axioms declared by the project (0.95) | 0. The 15 axioms of the environment are from `Init.Prelude` and `Init.Core` | **PASS** |
| H3b | 0 project constants with a disallowed axiom (0.85) | 0. Only two disallowed axioms have dependents: `lcProof` (260: 198 from the core, 62 from libraries) and `Lean.trustCompiler` (4, from the core) | **PASS** |
| H3c | The axioms outside the project are those of `import Statements`, with no new one from Mathlib (0.85) | The same 15: the three allowed, `sorryAx`, `Lean.ofReduceBool`, `Lean.ofReduceNat`, `Lean.trustCompiler`, `lcProof`, `lcAny`, `lcErased`, `lcCast`, `lcUnreachable`, `lcVoid`, `Quot.lcInv` and `isScalarObj` | **PASS** |
| H4 | Stored lists differ, all because they lack allowed axioms; none in a disallowed one (0.8) | 2,602,348 compared, 2,207 different, all 2,207 because the stored one lacks allowed axioms; 0 with an axiom I do not recompute; 0 differing in a disallowed one (0 from the project) | **PASS** |
| H5a | `…Cpt` constants of `CutMainCpt` = 24 + N (0.7) | 45 = 24 + 21 («copied 21 declarations» in the B1-b log; 24 from the regular expression) | **PASS** |
| H5b | Only the three axioms (0.9) | The module's 82 constants: 82 with `propext`, 75 with `Classical.choice` and `Quot.sound`, none with another | **PASS** |
| H5c | Some in the closure of the 5 theorems (0.85) | 29 of the 45 | **PASS** |
| H7 | GA flags only `riemannHypothesis` in `Main.lean`; GB PASS on all three; `guardian.py` exits with 2 (0.75) | `Main.lean`: as predicted. `MainTheorems.lean`: GA also flags `rhOfAll` (type `RiemannHypothesis`), GB PASS. `CutMainCpt.lean`: the copy **does not compile** (code 1; line 862, «Application type mismatch» in `norm_nonneg`: `SeminormedAddGroup.toNorm` against `ContinuousLinearMap.hasOpNorm`), and because of that error GA sees `sorryAx` in `…CutBP.block_growth_bound_of_compact_coefCpt`, `…germ_data_top_levelCpt`, `…germ_truncation_positiveCpt` and `…GT.germDataTopAll_of_partsCpt`; GB does not run. Exits with 2 | **FAIL** (the same in all three runs) |
| K3 | 0 references to missing constants | 0 in 236,322,623 edges | Responds |
| M | No prediction | Below | Measurement |

`resumen.py` gave `corrida_valida: true` (A1 and A2 with code 0 and K3 responds). Output: [`evidence/TC017-c/TC017.json`](../../evidence/TC017-c/TC017.json); A2's, in `a2.json` and `a2_volcado.tsv.gz`.

### Why H7 fails, and A3-b

`guardian.py` (TC011) copies each file, appends an epilogue and elaborates it again with `lake env lean`. `lake build` applies the `leanOptions` of Alpöge's lakefile (`autoImplicit = false`, `relaxedAutoImplicit = false`, `maxSynthPendingDepth = 3`, `pp.unicode.fun = true`, `maxHeartbeats = 4000000`) and `moreLeanArgs = ["--tstack=400000"]`; `lake env lean` does not. Without `maxSynthPendingDepth = 3`, the unification on line 862 of `CutMainCpt.lean` picks another norm instance and fails, and Lean fills in with `sorryAx` whatever depends on that proof. **That `sorryAx` belongs to the guard's copy, not to the `.olean` that B1-b compiled**: A2 reads that `.olean` and its 82 constants use only the three axioms (H5b), and `sorryAx` has 0 dependents in the whole environment.

The new step A3-b (registered in TC017-c after seeing the above and a diagnosis without a receipt) runs `guardian_b.py`, which only passes those options to `lean`:

| Id | Prediction (confidence) | Observed | Verdict |
|---|---|---|---|
| H7b-1 | `Main.lean` and `MainTheorems.lean`: GA flags only the RH-type declaration; GB PASS (0.9) | `Main.lean`: code 0, 5 declarations with the three axioms, flags only `riemannHypothesis`, GB PASS (371 s). `MainTheorems.lean`: code 0, 4 declarations with the three, flags only `rhOfAll`, GB PASS (471 s) | PASS |
| H7b-2 | `CutMainCpt.lean`: code 0, 0 errors, 82 declarations with only allowed axioms; GB PASS (0.9) | Code 0, 0 errors, 82 declarations (75 with the three, 7 with only `propext`), **GA PASS**, GB PASS (64 s), K3 responds | PASS |
| H7b-3 | `guardian_b.py` exits with 2 (0.9) | 2 (baseline K1: there are RH-type flags) | PASS |

`MainTheorems.lean` declares `rhOfAll`, of the same type as `riemannHypothesis`; the guard flags any declaration of that type, because in TC011 that was a trap. Here it is expected, and the H7 prediction did not foresee it.

## What was seen without a prediction (environment of `Main`)

- **Size:** 186,200 modules and 2,701,132 constants: 1,905,921 from the project, 588,557 from libraries (Mathlib and its dependencies) and 206,654 from the core (Lean). 236,322,623 direct dependency edges.
- **Closure of the 5 theorems:** from 1,478,211 to 1,478,224 constants each; together, 1,478,243 (1,265,279 from the project, 203,292 from libraries and 9,672 from the core). The third-party figure «1,484,729 declarations checked by nanoda» still has no receipt and is not compared as true or false: I do not know whether it counts the same thing.
- **The project's 1,905,921 constants, by recomputed axioms** (from the dump): 1,590,503 with the three; 133,468 with only `propext`; 132,897 with `propext` and `Quot.sound`; 46,877 with none; the rest, other subsets of the three (1,903 only `Quot.sound`, 175 `propext` and `Classical.choice`, 82 only `Classical.choice`, 16 `Classical.choice` and `Quot.sound`). None with another axiom.
- **`lcProof`:** 260 dependents (198 from the core and 62 from libraries, none from the project). In `import Statements` there were 241 (179 and 62): the 19 extra are from Lean modules that `Main` imports and `Statements` does not.
- **Comparison with the Mac mini (derived from two dumps with a receipt, without its own receipt):** the 771,134 constants of `import Statements` (cache, `evidence/TC017-macmini-b/h6_cache_volcado.tsv.gz`) are all in the environment of `Main` and have **the same recomputed axioms**, 0 differences. Two machines and two different systems give the same.
- The first 200 differing stored lists are from `Init` (165) and `Std` (35). The JSON does not keep the other 2,007, so I do not know how many are from the project; I do know that none differs in a disallowed axiom.
- The 4 `--extra` constants of TC022a (`comm₁`, `coeff_killCompl`, `evaln_mono._f`, `sPolynomial_decomposition`): the three axioms, as on the Mac mini.

## Time and memory (war)

| Step | TC017 | TC017-b | TC017-c | Maximum RSS (TC017-c) |
|---|---|---|---|---|
| `b1_al_dia` (`lake build --no-build Main`) | 2.3 min | 1.7 min | 1.8 min | — |
| A1 `#print axioms` (import `Main`) | **59 min** | 7.5 min | 7.8 min | 32.1 GB |
| A2 import `Main` | 2,638 s | 335 s | 314 s | |
| A2 until the graph is done (from the start of the step) | 7,570 s | 2,015 s | 1,991 s | |
| A2 total | stopped at 9 h 6 min | stopped at 1 h 45 min | **1 h 28 min** | 34.4 GB |
| A3 guard (3 files) | 28 min | 28 min | 30 min | 34.2 GB |
| A3-b guard with options | — | — | 30 min | 34.2 GB |
| **Total** | 10.6 h | 2.4 h | **2.6 h** | |

- The RSS of 32 to 34 GB is almost all pages of the mapped `.olean` files (in A2, 2.8 GB anonymous and 2.1 GB in swap at the end); WSL never dropped below 32.4 GB available and swap did not exceed 4.7 GB (watcher, every minute).
- Windows: between 10.7 and 13 GB of free physical memory in the three runs, but free committed memory dropped to 0.7 to 3.3 GB (see Declarations).
- The plan estimated TC017 at 1 to 3 h: TC017-c took 2.6 h; with the three runs, 15.6 h.
- Disk: 42 MB of TC017-c evidence (the compressed dump, 24 MB).

## What this does NOT show (war)

- **That the proof is correct.** The axioms say what it depends on, not whether the kernel checked it properly: that is TC021 (independent kernels) and, in part, GB (which passed on the three files with options).
- That a trap at the bottom of the closure would have been seen: TC020.
- That it proves exactly `Statements.lean`: TC019-b.
- That `axiomas-entorno` follows the `collect` rule in everything: it copies Lean v4.33.1's rule by hand; if that rule leaves something out, so does the tool.
- Anything about the Mathlib cache versus our own build, beyond TC022a and the Mac mini part.
- An AI ran it: it is not an independent reproduction.

---

# Mac mini part (TC017-macmini-b, Nov 26)

### In one line (Mac mini)

K1 and K2 respond: the `axiomas-entorno` tool sees the planted axioms and their transitive use. **H6 fails by the registered rule**: of 771,134 common constants, a single one, the private auxiliary lemma `MonomialOrder.sPolynomial_decomposition._simp_1_2`, has different axioms in the cache (`propext, Classical.choice, Quot.sound`) than in the source build (`propext, Quot.sound`). It is a different lemma with the same name: the numbering of auxiliaries changes between the two builds. The 4 public declarations of TC022a with a different proof have the same axioms in both, and the 15 axioms of the environment are the same.

### Where and with what it ran

Cristian's Mac mini (`Mac-mini-de-CRIS.local`, Apple M2 Pro, 10 cores, 16 GB, Darwin 25.2.0 arm64), shared with another agent. Lean `v4.33.1` (`819816b2e0a3…`), Mathlib `0df444a`. `axiomas-entorno` compiled from `experiments/TC017/axiomas-entorno/` (the three files with the same SHA-256 as in the repo; binary `f8a2c49d…a07a`, in `entorno.tsv`). `Statements.lean` of the two copies: `79ef7ca7…47bf`. Python 3.15.0 from Homebrew.

The repo reached the Mac mini via `git bundle`, in its own clone (`~/Projects/riemann-qa-evidence-macmini`, branch `macmini-tc017-tc019a`). Each run was launched with `nohup` from `lanzadores-macmini/cadena.sh` (and `cadena_b.sh`), without depending on the ssh session, with a memory watcher alongside (`lanzadores-macmini/vigia.sh`: every 10 s; if free RAM dropped below 2 GB in 3 samples in a row, it stopped everything). The launchers were committed before running.

| Receipt | What it runs | Code | Duration | `cambios_sin_commit` |
|---|---|---|---|---|
| (none) `evidence/TC017-macmini/` | `correr_macmini.sh`, stopped by hand at 77 s (see below) | no receipt | 77 s | — |
| `evidence/TC017-macmini-b/TC017-macmini-b.run.json` | `asciinema rec … -c "bash experiments/TC017/correr_macmini_b.sh evidence/TC017-macmini-b $H"` | 0 | 1,960.25 s (32.7 min) | **true**: the uncommitted folder of the stopped run |

The command inside the receipt is the plan's with the terminal recorded by asciinema (as in TC022a). I checked on the MacBook the SHA-256 of the receipt's inputs, outputs and results: they all match.

### Declarations

- **The first run was stopped (FINDINGS F20).** `correr_macmini.sh` sends the `axiomas-entorno` dump (`--volcar $OUT/h6_cache.tsv`) to the same file where `sellar.py` writes the log of step `h6_cache`; the same with `h6_fuente` and with `h6_diferencias` (`> $OUT/h6_diferencias.tsv`). It is TC022a's error F15, repeated. I saw it at 40 s by looking at the folder, before the dump was written, and stopped it with `kill -TERM` (03:45:21 UTC). It left no receipt. Its folder stays as it was, with a [LEEME](../../evidence/TC017-macmini/LEEME.md). The only things seen: the `entorno` step and «importado Statements: 10499 módulos en 37 s · 771134 constantes».
- **The repeat uses `correr_macmini_b.sh`**, a copy with three name changes and nothing else (dumps in `h6_cache_volcado.tsv` and `h6_fuente_volcado.tsv`, comparison step `h6_comm`). `correr_macmini.sh` and `resumen.py` were not touched. The hypotheses did not change.
- **`cambios_sin_commit: true`** in the TC017-macmini-b receipt: the only difference from commit `9e255c2` was the uncommitted `evidence/TC017-macmini/` folder (data, not code).
- `LEAN_NUM_THREADS=4`, as the script sets. `axiomas-entorno` is single-threaded (user ≈ real in `/usr/bin/time`).
- The two copies (TC018 with cache, `tc022a-lean/B` from source) were only read. The controls ran in `~/Projects/tc017-control`, a new APFS clone of the TC018 copy.

### Mac mini hypotheses and controls

| Id | What | Prediction (confidence) | Observed | Verdict |
|---|---|---|---|---|
| H6 | Recomputed axioms of each constant of `import Statements`, cache versus source | Equal in all common constants; the 4 TC022a declarations with a different proof, with the same axioms (0.9) | `comm -3`: 12 lines. 2 names only in the cache, 8 only in the source (6 more net: 771,140 against 771,134, as in TC022a) and **1 name in both with different axioms**: `_private.Mathlib.RingTheory.MvPolynomial.MonomialOrder.0.MonomialOrder.sPolynomial_decomposition._simp_1_2` (cache `propext, Classical.choice, Quot.sound`; source `propext, Quot.sound`). The 4 public declarations (`comm₁`, `coeff_killCompl`, `evaln_mono._f`, `sPolynomial_decomposition`): the three axioms in both | **FAILS** by the rule (`constantes_con_axiomas_distintos` is not empty). The part about the 4 public ones, as predicted |
| K1 | `axiom trampa`, `@[instance] axiom trampaInst` and `trampaTC` added bypassing the kernel | `trampa` and `trampaInst` as project axioms; `trampaTC` with no axioms | `trampa` (origin project, 2 dependents) and `trampaInst` (project, 0 dependents); `trampaTC`: `[]` recomputed and by `collectAxioms` | Responds |
| K2 | `usaTransitivo : 1 = 2 := usaTrampa.elim` | Depends on `trampa`, recomputed and by `collectAxioms` | `["trampa"]` in both | Responds |

`resumen.py` gave `corrida_valida: true` (K1 and K2 respond, `h6_cache` and `h6_fuente` with code 0). Output: [`evidence/TC017-macmini-b/TC017-macmini.json`](../../evidence/TC017-macmini-b/TC017-macmini.json); the differences, in `h6_diferencias.tsv`; the full dumps, in `h6_cache_volcado.tsv.gz` and `h6_fuente_volcado.tsv.gz`.

### What the failing constant is

In `MonomialOrder.sPolynomial_decomposition`, the `simp` auxiliary lemmas in each build are:

| Auxiliary lemma | Cache | Source |
|---|---|---|
| `_simp_1_1` | does not exist | `propext, Classical.choice, Quot.sound` |
| `_simp_1_2` | `propext, Classical.choice, Quot.sound` | `propext, Quot.sound` |
| `_simp_1_3` | no axioms | does not exist |
| `_simp_1_4` | does not exist | `propext, Classical.choice, Quot.sound` |
| `_simp_1_5` | does not exist | no axioms |

Under the same name there are two different lemmas: the elaborator sets the number by the order in which it creates them, and in the two builds the proof is different (TC022a had already seen this in the `.olean.private` files). My reading: **comparing private auxiliary lemmas by name across two builds makes no sense**, and the H6 rule did that. It changes no axiom of a public constant, nor the set of axioms of the environment, nor those of the 4 declarations that the cache proves differently. I did not test it beyond that (I did not compare the types of the auxiliaries).

**What this means for war (Cristian's decision):** the pre-registration said that if the recomputed axioms changed between cache and source, Cristian would be asked before compiling our own Mathlib on war. They change in a single private auxiliary lemma, by name. My recommendation is to continue with B1 as it is (cache), because on war A2 recomputes from the bodies it loads and no public constant changes, but the decision is his.

### What was seen without a prediction (environment of `import Statements`)

The same in cache and source:

- **15 axioms in the environment**, the same in both: the three allowed, `sorryAx`, `Lean.ofReduceBool`, `Lean.ofReduceNat`, `Lean.trustCompiler` and the eight from the compiler. Without dependents: `sorryAx`, `ofReduceBool`, `ofReduceNat` and the compiler ones except `lcProof`.
- **`lcProof` has 241 dependents: 179 from the core and 62 from libraries** (41 from Mathlib, 12 from Batteries, 6 from Aesop and 3 from ProofWidgets). In the pre-registration's toy there were 144, all from the core. The Mathlib ones are `Repr` instances (`Real.instRepr`, `Complex.instRepr`, `Finset.instRepr`…), the functions of `Mathlib.Data.FP.Basic`, `Quot.unquot`, `Part.unwrap`, `memoFixImpl` and two simprocs of `Nat.divisors`, plus some `_proof_N` of those definitions. My reading, unchecked: they are `unsafe` or implementation definitions and the `_proof_N` that come out of them. `Lean.trustCompiler`: 4, all from the core. No constant of `Statements` depends on a disallowed axiom.
- **Stored lists against the recomputed ones (what is H4 on war):** 644,289 compared, 1,594 different, **all because the stored list lacks allowed axioms**; 0 with an axiom I do not recompute and 0 differing in a disallowed axiom. Among the first 200 that the JSON keeps, all are from `Init` (165) and `Std` (35).
- `referencias_a_constantes_ausentes`: 0 in both.

### Time, memory and disk

| Step | Time | Maximum RSS |
|---|---|---|
| `h6_cache` (import 10,499 modules, 29,650,262 edges, recompute and dump) | 926 s (import 17 s, graph and axioms 699 s) | 7.44 GB |
| `h6_fuente` | 961 s (import 37 s, graph and axioms 712 s) | 7.31 GB |
| `h6_comm` | 2.6 s | 0.10 GB |
| `control_preparar` (APFS clone and `lake build TrampaUsa`, 78 tasks) | 46 s | 0.77 GB |
| `control_k1k2` | 20 s | 0.85 GB |
| **Total** | **1,960 s (32.7 min)** | |

The plan estimated 15 to 30 min: it took a bit longer. The RSS peak (7.4 GB) exceeded the 5 to 6 GB that the plan had measured in other steps. The watcher (195 samples) saw a minimum free RAM of 5.69 GB and swap did not grow (2.71 GB before starting, from the other agent; `/usr/bin/time` gives 0 swaps). Disk: 11 MB of evidence (the two compressed dumps weigh 5.5 MB each).

### Video

`evidence/TC017-macmini-b/video/TC017-macmini-b.{gif,mp4}`, made on the MacBook with `tools/video_cast.py` (1×, pauses trimmed to 1.5 s): 1,960 real seconds in 35 s of video, 2.6 MB GIF. The real duration is in `TC017-macmini-b.video.json`.

### What this does NOT show

- Anything about Alpöge's proof: that is the war part (H1 to H5, H7, K3, M), still pending B1.
- That the cache and the source have the same proofs: they have the same axioms in the public constants, not the same bodies. That belongs to the kernel (TC021) and to TC022.
- An AI ran it: it is not an independent reproduction.

> **Note of 2026-11-27 (Cristian's decision):** because of the H6 difference, the pre-registration asked to check with Cristian before compiling our own Mathlib on war. He decided to continue with the official Mathlib cache for the war run on B1 («yes, that seems fine, document it anyway»). If TC017 on war finds an unexpected axiom in a Mathlib auxiliary, that constant is repeated against the Mac mini's own build before concluding. Details in FINDINGS, «Decisiones de Cristian».
