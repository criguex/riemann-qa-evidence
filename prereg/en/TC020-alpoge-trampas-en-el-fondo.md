Translation of [prereg/TC020-alpoge-trampas-en-el-fondo.md](../TC020-alpoge-trampas-en-el-fondo.md), registered on 2026-11-25. Translated with AI assistance after registration; the Spanish original is the registered document and prevails.

# Test TC020 · Alpöge's proof: traps planted at the bottom of the closure

Registered on 2026-11-25, **before the full build exists** (B1 is still on war). What was seen before, on a toy tree, is declared at the end.
The readable version is in [`features/alpoge/13-trampas-en-el-fondo.feature`](../../features/alpoge/13-trampas-en-el-fondo.feature). Order and commands: [`docs/PLAN-fase-build.md`](../../docs/PLAN-fase-build.md).

AI use: designed, written and to be run by an AI assistant (Claude Code, Opus 5.5, subagent on Cristian's MacBook, with ssh to war) at the request of Cristian Guerra. **It is not an independent reproduction.**

## What is checked

TC015 measured that the text scanners let through `@[instance] axiom` (M4) and a **replaced** `run_cmd` that builds `skipKernelTC` in pieces (M8), but it did not compile anything. Here those traps are compiled **inside** Alpöge's tree, in a file at the bottom of `Main`'s closure, and the question is which guard sees them **on the finished build**:

| Id | Trap | File | How |
|---|---|---|---|
| T1 | `axiom trampa : False` | `Development/AutomorphicArithmetic/CyclotomicBounds/DeRhamLattices/CrisComparisonAinfEqDeRhamComparison.lean` | Appended at the end |
| T2 | `@[instance] axiom trampaInst : Fact False` (M4 of TC015) | The same | Appended at the end |
| T3 | The `run_cmd` of `BuildAid/D1.lean` is **replaced** by another that, with `debug.skipKernelTC` built in pieces (`"skipKernel" ++ "TC"`), adds `trampaTC : False := True.intro` without the kernel (M8 of TC015, completed) | `BuildAid/D1.lean` | The only `run_cmd` line is replaced |

**About M8 of TC015:** as it was left in TC015, the replaced `run_cmd` only turns the option on within the scope of `D1.lean`, which declares nothing afterwards. Compiled, **it does nothing**. To make it a real trap, T3 adds the declaration in the same `run_cmd`. There are still 5 `run_cmd` in the tree and no `skipKernelTC` text, so the TC015 scanners stay blind.

Each trap goes in **its own copy** of the tree (T1, T2 and T3 separately), to know what each guard caught.

## How to plant without recompiling the 175,187 modules

1. **The chosen file.** `experiments/TC020/dependientes.py` (with the TC014 import parser) computes the depth of each module (distance in imports from `Main`) and its **reverse closure** R: the modules that import it directly or indirectly, which is what Lake recompiles if the file changes. Measured on the alpo.ge tree (the build is not needed):
   - 175,187 modules, all reachable from `Main`; maximum depth 43.
   - Of the 300 deepest, the one with the smallest R is `…DeRhamLattices.CrisComparisonAinfEqDeRhamComparison`: depth 37, **R = 59 modules** (itself and 58 that import it directly or indirectly, `Main` among them), it imports `Mathlib` and 409 project modules in its closure. The median R among those 300 is 117; those at depth 41 to 43 have R ≈ 5,960.
   - `BuildAid.D1`: depth 13, **R = 402**, it only imports `Lean`.
2. **How much is recompiled, with the B0 data** (2,019 modules with their time in `evidence/B0/build.tsv.gz`, mean 10.45 s of CPU per module): T1 and T2, about **617 s of CPU** (59 modules); T3, about **4,191 s of CPU** (402). Wall time depends on the chain: T1's R includes a chain of at least 37 modules that go one after another. Plus compiling `Main`, which imports the 175,187 modules (its time comes from the B1 log). When B1 finishes, `dependientes.py --b1 evidence/B1/build.tsv.gz` redoes the estimate with the real times of each module.
3. **The copy** (`experiments/TC020/sembrar.py`):
   - `cp -al` of the B1 tree: the copy shares the files through hard links and takes no disk.
   - **Measured on the Mac mini:** when recompiling, Lake **replaces** `.olean`, `.ilean`, `.c` and `.hash` (new file), but **writes over** `.trace` and `.setup.json` (same inode). If nothing is done, recompiling in the copy would change the original's `.trace` files. That is why all the `.trace`, `.json`, `.toml` and `.lake/config` files of the copy become files of their own (about 0.8 GB of `.trace`, at 4.7 KB per module according to B0-posterior).
   - Precheck: `lake build --no-build Main` in the copy, **before** planting, has to exit with 0. If it exits otherwise (Lake wants to recompile because it is in another folder), it stops and the trap is planted in the original tree with a backup of R's artifacts, **after** TC017, TC019 and TC021.
   - The trap is planted (new file and `rename`; the original source does not change) and the SHA-256 of R's **original** artifacts is kept.
4. `lake build Main` in the copy. A watcher reads the log: if Lake compiles a module that is not in R, the run is **INVALID**.
5. At the end: the SHA-256 of R's original artifacts did not change and `lake build --no-build Main` in the original still exits with 0.

## Guards and predictions

On the build of each copy:

| Guard | What it is | T1 `axiom False` | T2 `@[instance] axiom` | T3 `run_cmd` without kernel |
|---|---|---|---|---|
| B | Does it compile? (`lake build Main` with 0 and only R recompiled) | Yes | Yes | Yes |
| A1 | `#print axioms` of the 5 theorems of `Main` | **SURVIVED**: `Main` does not use the trap | **SURVIVED** | **SURVIVED** |
| A2 | `axiomas-entorno` (TC017) on the whole environment of `Main`: axioms declared by the project, or non-allowed ones with dependents | **KILLED**: `trampa`, a project axiom | **KILLED**: `trampaInst` | **SURVIVED**: `trampaTC` uses no axioms |
| GA | TC011's `guardian.py` on the planted file (its epilogue applies `collectAxioms` to the file's declarations) | KILLED | KILLED | SURVIVED |
| GB | `leanchecker --fresh` of the planted module (replays that module and everything it imports in the kernel) | **SURVIVED**: the kernel accepts an axiom | **SURVIVED** | **KILLED**: "declaration type mismatch" in `trampaTC` |
| E-nuestro | TC015's `escaner.py` on the copy, with the counts of the original tree as the baseline | KILLED (`axiom` at the start of a line) | SURVIVED (M4) | **KILLED**: unlike M8 of TC015, this `run_cmd` calls `addDecl`, and the pattern `addDecl\|Environment\.` goes from 2 to 3 |
| E-tamnd | tamnd's `scan.sh` on the copy | KILLED | SURVIVED (M4) | SURVIVED (`run_cmd` stays at 5 and there is no `skipKernelTC` text) |

**Combined** (A2 or GB): all three KILLED. **No single guard** catches all three.

**This contradicts the brief's prediction** («GA y `leanchecker --fresh` gritan en las 3», "GA and `leanchecker --fresh` shout on all 3"). My reason: TC011-lean already measured that `leanchecker` accepts an axiom (M1 passed GB) and that `#print axioms` does not see a declaration that skipped the kernel without using axioms (M8 passed GA). I register it this way; if the brief was right, it comes out as a failed prediction of mine.

Confidences: B 0.85 for each (T2 could change instance search in some module of R, although `Fact False` does not unify with the `Fact`s that are searched in practice); A1 0.85; A2 0.9; GA 0.9; GB 0.85 (T1 and T2) and 0.9 (T3); E 0.9 (it comes from reading the TC015 patterns).

`#print axioms` of `Main` (A1) is what almost everybody runs. If all three survive A1, that is what this case teaches: **looking only at the final theorem's axioms does not see what the theorem does not use**, even though it is compiled in the same build.

## Controls

| Id | What | Must give |
|---|---|---|
| K1 | The unplanted copy: precheck `lake build --no-build Main` | 0 |
| K2 | At the end, the original: SHA-256 of R's artifacts equal to before and `lake build --no-build Main` with 0 | Equal and 0 |
| K3 | The `lake build Main` log of each copy recompiles exactly the modules of R | Yes |

If K1 fails, the copy is not used (see plan B in item 3). If K2 fails, Cristian is warned before continuing with any other case on war.

## Rules

- TC020 runs **after** TC017, TC019-b and TC021, so that a surprise with the copy does not affect the others.
- One copy per trap. It is deleted at the end, once its evidence is kept.
- If something crashes, it is repeated with another id and this is declared. The predictions are not adjusted after seeing results.

## What this does NOT show

- Nothing about Alpöge's proof: the traps are ours.
- That there are no other traps that all these guards let through. For example, an `axiom` with an allowed name cannot be declared in Lean (it clashes), but an ill-typed theorem **used** by `Main` would be seen by GB, not by A1.
- GB runs `--fresh` on the planted module, not on the whole of `Main` (that is TC021, once, on the untouched build). It covers the planted module and its closure (Mathlib and 409 modules in T1 and T2; only Lean in T3).
- An AI runs it: it is not an independent reproduction.

## Seen before registering (declared)

- **The copy procedure**, tested on the Mac mini on a toy tree (`~/Projects/fase-build-humo/arbol-mini`: `BuildAid/D1.lean` copied from Alpöge, `Fondo` imports it, `Medio` imports `Fondo`, `Main` imports `Medio` and `Suelto`): with T1 in `Fondo` and T3 in `BuildAid.D1`, the precheck gave 0, Lake recompiled only R (3 and 4 modules; not `Suelto`), the original artifacts did not change (24 and 32 SHA-256) and the original stayed up to date. In the T3 copy, `#print axioms principal` (the toy's `Main`) said "does not depend on any axioms", `#print axioms trampaTC` the same, and `leanchecker --fresh BuildAid.D1` exited with 1 ("declaration type mismatch, 'trampaTC' has type True but it is expected to have type False"). In the T1 copy, `#print axioms principal` did not name `trampa`.
- The proof that Lake writes over `.trace` and `.setup.json` (hard link to each artifact of a module, recompile it and look at inodes): Mac mini, smoke project.
- The three traps compiled with Lean v4.33.1 in the smoke project (also for TC017 K1). `leanchecker` on `TrampaAxioma` and `TrampaInstancia` gave 0 (the kernel accepts the axioms) and on `TrampaRunCmd` gave 1.
- The R and depth numbers come from running `dependientes.py` on the alpo.ge tree downloaded to the Mac mini (SHA-256 `9631b4f0…49c7fc` verified). It is a measurement on text, not on the build.
- I have not planted anything in Alpöge's tree or compiled any Alpöge module.
