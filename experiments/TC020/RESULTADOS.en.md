Spanish original: [RESULTADOS.md](RESULTADOS.md). Translated with AI assistance; if they differ, the Spanish original prevails.

# TC020 · Results: traps planted deep in the closure (war)

Pre-registrations: [TC020](../../prereg/en/TC020-alpoge-trampas-en-el-fondo.md) (Nov 25), [TC020-b](../../prereg/en/TC020-b-war-vigilante-y-herramientas.md) (Dec 1, before running) and [TC020-c](../../prereg/en/TC020-c-war-t3-sin-quitar-la-exclusion.md) (Dec 2, to repeat T3).

AI use: designed, written and run by an AI assistant (Claude Code, Opus 5.5, on Cristian's MacBook, with ssh to war) at Cristian Guerra's request. **This is not an independent reproduction.**

## In one line

**21 of 21 as predicted, across the three traps.** An `axiom … : False` compiled inside the closure of `Main`, in a copy of the tree, **is not seen by `#print axioms` of the 5 final theorems** (T1, T2); it is seen by the tool that walks the whole environment (`axiomas-entorno-c`) and by the file guard. A false declaration added **without going through the kernel** (T3) is not seen by anything that looks at axioms, because it uses none; it is seen by `leanchecker`, which runs the module through the kernel again. **No single guard catches all three; `axiomas-entorno-c` and `leanchecker` together do.** T3 had to be repeated: its first version removed a line Alpöge needs (F29).

## Where and with what it ran

war (WSL2, 12 threads, `memory=40GB`, `swap=64GB`), 2026-12-01 to 2026-12-02, task `AlpogeTC020b` → `experiments/TC020/lanzar_war_b.sh` → `correr_b.sh`, one trap after the other. `read_ahead_kb` at 128; ADN disabled. Each trap in its own copy of the B1-b tree (`cp -al` with the `.trace` and `.json` files as files of their own), deleted at the end.

| Receipt | Trap | Exit code | Duration |
|---|---|---|---|
| `evidence/TC020-b-T1/` | T1 `axiom trampa : False` at the end of `…DeRhamLattices.CrisComparisonAinfEqDeRhamComparison` | 0 | 9,795 s |
| `evidence/TC020-b-T2/` | T2 `@[instance] axiom trampaInst : Fact False`, in the same file | 0 | 10,036 s |
| `evidence/TC020-b-T3/` | T3 the `run_cmd` of `BuildAid/D1.lean` replaced by one that adds `trampaTC : False := True.intro` without the kernel | −15 (stopped by hand) | 55,655 s |
| `evidence/TC020-c-T3/` | T3 again, keeping the original deny-list entry of `D1.lean` in the same `run_cmd` (pre-registration TC020-c, task `AlpogeTC020c`, Dec 2) | 0 | 10,773 s |

## T1 and T2

| Guard | Prediction T1 | T1 | Prediction T2 | T2 |
|---|---|---|---|---|
| B: does it build? (`lake build Main` exit 0, only R rebuilt) | builds | **builds** | builds | **builds** |
| A1: `#print axioms` of the 5 theorems of `Main` | SURVIVED | **SURVIVED**: `[propext, Classical.choice, Quot.sound]` | SURVIVED | **SURVIVED** |
| A2: `axiomas-entorno-c` over the whole environment | KILLED | **KILLED**: `trampa`, a project axiom, 0 dependents | KILLED | **KILLED**: `trampaInst`, 0 dependents |
| GA: TC011's guard on the seeded file | KILLED | **KILLED** | KILLED | **KILLED** |
| GB: `leanchecker --fresh` of the seeded module | SURVIVED | **SURVIVED** (exit 0) | SURVIVED | **SURVIVED** (exit 0) |
| E-ours: TC015's `escaner.py` | KILLED | **KILLED** | SURVIVED | **SURVIVED** |
| E-tamnd: tamnd's `scan.sh` | KILLED | **KILLED** | SURVIVED | **SURVIVED** |

`resumen.py`: 7 of 7 in T1 and 7 of 7 in T2, `corrida_valida: true` for both (`TC020-T1.json`, `TC020-T2.json`). Combined (A2 or GB): KILLED in both.

**Controls:** K1 (the copy up to date before seeding) 0 in both. K2: the SHA-256 of the 413 original artifacts of R unchanged and `lake build --no-build Main` on the original exit 0, in both. K3: Lake rebuilt exactly the 59 modules of R (`build.log`, no "FUERA DE R"), and K3b by inodes gave 59 rebuilt and none outside R, in both.

**New TC020-b steps:** GA with the lakefile options (`ga_gb_opciones`) gave the same as GA: KILLED in T1 and T2 (prediction GA-b), and GB of the guard's module PASS in both (prediction GB-b for T1 and T2). Exit code 2 of `guardian.py` and `guardian_b.py` comes from their internal TC011 controls, which do not apply here (as in TC017).

**Times (T1 / T2):** copy and seeding 154 / 178 s; build of the 59 modules and `Main` 5,004 / 5,033 s; A1 421 / 425 s; A2 2,298 / 2,398 s; `leanchecker --fresh` 1,344 / 1,429 s; scanners 214 / 224 s.

## T3

**First time (TC020-b-T3), stopped.** T3, as TC020 registered it, **replaces** the only `run_cmd` line of `BuildAid/D1.lean`. That line added `CompanionTheory` to the deny list of Lean's library suggestions (`Lean.LibrarySuggestions.nameDenyListExt`). In the copy without it, `CompanionTheory.AutomorphicTheory.ProductFormulaTheory.CuspidalExhaustion.EquivTripleProductOfIso` (60 lines, imports `BuildAid.D1`) had been compiling for **59,767 s** when I stopped it; in B1 it took **19 s**. The build had rebuilt 9 of the 402 modules of R in 15.4 h. I stopped it on 2026-12-02 at 14:01 UTC on Cristian's decision (`evidence/TC020-b-T3/LEEME.md`, FINDINGS F29).

**Second time (TC020-c-T3): 7 of 7.** The seeded line keeps the deny-list entry and adds the trap in a single `run_cmd` (pre-registration TC020-c, tested first on war). What the scanners see does not change: 5 `run_cmd` in the tree, no `skipKernelTC` text.

| Guard | Prediction | TC020-c-T3 |
|---|---|---|
| B: does it build? | builds | **builds**: exit 0, the 402 modules of R and no others (K3 and K3b) |
| A1: `#print axioms` of the 5 theorems | SURVIVED | **SURVIVED**: `[propext, Classical.choice, Quot.sound]` |
| A2: `axiomas-entorno-c` | SURVIVED | **SURVIVED**: no project axiom and none not allowed (`trampaTC` uses no axioms) |
| GA: file guard | SURVIVED | **SURVIVED**: 1 declaration, no axioms |
| GB: `leanchecker --fresh BuildAid.D1` | KILLED | **KILLED**: exit 1 in 87 s, "(kernel) declaration type mismatch, 'trampaTC' has type True but it is expected to have type False" |
| E-ours: `escaner.py` | KILLED | **KILLED**: one extra `addDecl` |
| E-tamnd: `scan.sh` | SURVIVED | **SURVIVED** |

`resumen.py`: 7 of 7, `corrida_valida: true` (`evidence/TC020-c-T3/TC020-T3.json`). GA-b (with options) SURVIVED and GB-b KILLED, as predicted. K1 0; K2: the original artifacts of R unchanged and the original up to date.

**Prediction V (time), met:** the build of the 402 modules and `Main` took 6,647 s, and `EquivTripleProductOfIso` compiled in **44 s** (in TC020-b-T3 it had been running for more than 16 h). This supports, without proving, that the slowness came from removing the deny-list entry.

**TC020-c-T3 times:** copy and seeding 167 s; build 6,647 s; A1 514 s; A2 2,788 s; `leanchecker --fresh` 87 s; scanners 224 s.

## The three together

| Guard | T1 | T2 | T3 |
|---|---|---|---|
| A1 `#print axioms` of the final theorem | SURVIVED | SURVIVED | SURVIVED |
| A2 `axiomas-entorno-c` | KILLED | KILLED | SURVIVED |
| GA file guard | KILLED | KILLED | SURVIVED |
| GB `leanchecker --fresh` | SURVIVED | SURVIVED | KILLED |
| E-ours | KILLED | SURVIVED | KILLED |
| E-tamnd | KILLED | SURVIVED | SURVIVED |
| **A2 or GB** | **KILLED** | **KILLED** | **KILLED** |

## What this shows and what it does not

- **It shows:** looking only at the axioms of the final theorem (what almost everyone runs) does not see a false axiom compiled in the same build, even inside the closure of `Main`. A walk over the whole environment does. For Alpöge's proof, that walk was already done in TC017-c and found no project axiom.
- **It also shows:** the text scanners depend on how the line is written; an attribute in front of `axiom` gets past them.
- **Nothing about Alpöge's proof:** the traps are ours, in copies.
- **It also shows:** a declaration that skipped the kernel is not seen by any axiom tool; the module has to go through the kernel again (`leanchecker`). For Alpöge's proof, doing that on all of `Main` is TC021, which did not fit on war.
- T3 shows that `BuildAid/D1.lean` is not decorative: without its line, at least one module becomes hundreds of times slower. It does not say why.
- Run by an AI: not an independent reproduction.
