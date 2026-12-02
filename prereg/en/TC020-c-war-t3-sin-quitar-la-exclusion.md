Translation of [prereg/TC020-c-war-t3-sin-quitar-la-exclusion.md](../TC020-c-war-t3-sin-quitar-la-exclusion.md), registered on 2026-12-02. Translated with AI assistance at registration time; the Spanish original is the registered document and prevails.

# TC020-c · Trap T3 again, without removing the line Alpöge needs

Registered on 2026-12-02, **after** stopping `TC020-b-T3` and before running `TC020-c-T3`. It complements [TC020-alpoge-trampas-en-el-fondo.md](TC020-alpoge-trampas-en-el-fondo.md) and [TC020-b-war-vigilante-y-herramientas.md](TC020-b-war-vigilante-y-herramientas.md), which are not edited.

AI use: written and run by an AI assistant (Claude Code, Opus 5.5, on Cristian's MacBook, with ssh to war) at Cristian Guerra's request. **This is not an independent reproduction.**

## What happened in TC020-b-T3

T3 **replaces** the only `run_cmd` line of `BuildAid/D1.lean` with the trap (`trampaTC : False := True.intro`, added with `skipKernelTC` built from pieces). The original line was not harmless:

```lean
run_cmd Lean.modifyEnv fun env => Lean.LibrarySuggestions.nameDenyListExt.addEntry env "CompanionTheory"
```

It adds `CompanionTheory` to the deny list of Lean's library suggestions. Without it, in the T3 copy:

- `CompanionTheory.AutomorphicTheory.ProductFormulaTheory.CuspidalExhaustion.EquivTripleProductOfIso` (60 lines, imports `BuildAid.D1`) had been compiling for **59,767 s (16.6 h)**, one thread at 95% CPU, when I stopped it. In B1 it compiled in **19 s** (`evidence/B1/B1/build.tsv.gz`).
- The build had rebuilt 9 of the 402 modules of R in 15.4 h.
- `build` has no time limit. On Cristian's decision (2026-12-02), I stopped `lake` and its `lean` by exact PID at 14:01:17 UTC; see `evidence/TC020-b-T3/LEEME.md`.

**Likely cause, not proven:** removing the deny-list entry. It is the only thing that changed in that module's environment besides `trampaTC`. I did not measure which part of elaboration becomes slow.

## What changes

- `experiments/TC020/sembrar_b.py`: a copy of `sembrar.py` with **one difference**, the T3 line. It now does both things in a single `run_cmd`: the original deny-list entry and the trap.

```lean
run_cmd Lean.modifyEnv (fun env => Lean.LibrarySuggestions.nameDenyListExt.addEntry env "CompanionTheory") *> (Lean.Elab.Command.liftCoreM <| Lean.withOptions (fun o => o.setBool (Lean.Name.mkStr2 "debug" ("skipKernel" ++ "TC")) true) <| Lean.addDecl (.thmDecl { name := `trampaTC, levelParams := [], type := Lean.mkConst ``False, value := Lean.mkConst ``True.intro }))
```

- `experiments/TC020/correr_c.sh`: a copy of `correr_b.sh` that uses `sembrar_b.py`. Nothing else changes.
- `experiments/TC020/lanzar_war_c.sh`: a copy of `lanzar_war_b.sh` for T3 only, id `TC020-c-T3`, scheduled task `AlpogeTC020c`.

What the text scanners see does not change compared to the registered T3: `D1.lean` still has a single `run_cmd` line (5 in the whole tree), no `skipKernelTC` text, and one more `addDecl` (the `addDecl|Environment\.` pattern of `escaner.py` goes from 2 to 3).

## Predictions

Those of T3 in [TC020-alpoge-trampas-en-el-fondo.md](TC020-alpoge-trampas-en-el-fondo.md) and those of K3b, GA-b and GB-b in [TC020-b](TC020-b-war-vigilante-y-herramientas.md), **unchanged**: B builds; A1 SURVIVED; A2 SURVIVED; GA SURVIVED; GB KILLED; E-ours KILLED; E-tamnd SURVIVED; K1 to K3 and K3b as there. Also:

| Id | What | Prediction | Confidence |
|---|---|---|---|
| V | T3 build time | Each module of R takes at most 10 times what it took in B1 or B1-b, and `EquivTripleProductOfIso` finishes in under 10 min | 0.8 |

If V holds, it supports (does not prove) that the slowness of TC020-b-T3 came from removing the deny-list entry.

## Seen before registering

- Everything about TC020-b-T3 (above): `entorno`, `original_al_dia`, `sembrar` and `diff` exited 0; the build was stopped.
- **Test of the new line on war** (2026-12-02, no receipt, in a temporary folder outside the tree): a file with the two `import`s of `D1.lean` and the new line, elaborated with `lean` v4.33.1, exits 0. `#check trampaTC` gives `trampaTC : False`, `#print axioms trampaTC` says it depends on no axioms, and the deny list is `[CompanionTheory, Lake, Lean, Internal, Tactic]`. The file has 1 `run_cmd` line, 0 occurrences of `skipKernelTC` and 1 `addDecl`.
- I did not compile any Alpöge module with the new line.

## Rules

Those of TC020 and TC020-b. To stop a process, its exact PID. If TC020-c-T3 fails, it is repeated with another id. Predictions are not adjusted after seeing results.
