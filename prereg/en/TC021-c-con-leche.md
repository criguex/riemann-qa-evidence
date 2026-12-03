Translation of [prereg/TC021-c-con-leche.md](../TC021-c-con-leche.md), registered on 2026-12-03. Translated with AI assistance at registration time; the Spanish original is the registered document and prevails.

# TC021-c and TC019-c · con-leche against Alpöge's proof: another kernel and the comparison with the statement

Registered on 2026-12-03 (UTC), **before running con-leche on anything from Alpöge's tree**. It complements [TC021](TC021-alpoge-kernel-independiente.md) ("Left pending (TC021-c)") and [TC019](TC019-alpoge-comparator.md), which are not edited. Approved by Cristian on 2026-12-02 ("Yes, go ahead"): install con-leche on war and run it on Thursday and Friday, leaving war free over the weekend.

AI use: designed, written and run by an AI assistant (Claude Code, Opus 5.5, on Cristian's MacBook, with ssh to war). **This is not an independent reproduction.**

## Why

TC019-b2 and TC021 gave no verdict: Comparator keeps the export of `Main` as text in memory, and lean4export stalls at 23 GB when its expression table has to double (findings 12 and 13). Both questions remain open: **does another kernel accept `Main`?** and **does `Main` prove exactly the statements of `Statements.lean`?**

[con-leche](https://github.com/leanprover/con-leche) (Lean FRO) is an external checker with a proof, in Lean, that it does not accept a proof of `False` (relative to ZFC with inaccessibles). It reads `.olean` files with its own byte-level reader, without lean4export; with `--schedule` it checks each module in its own process under a memory limit; and with `--compare` it does what Comparator does (the challenge's statement against the solution), also on `.olean` files.

## Tool

- con-leche `f619b39396be03e2a51ee96aa9ff20f9df6f3b78` (2026-12-02), built on war with its `lean-toolchain`, `leanprover/lean4:v4.36.0`; only the `con-leche` executable (`lake build con-leche`). The package has no dependencies. Its SHA-256 goes into the receipt.
- It ships `Nat`-operation "pins" for several Lean versions, among them v4.33.0 (`pins/leanprover-lean4-v4.33.0.json`); the `.olean` format it reads is version 2 (`ConLeche/Frontend/Olean/Region.lean`). **I do not know** whether it accepts B1-b's v4.33.1 `.olean` files: that is the first question (C0).
- Exit codes (from `con-leche --help`): 0 accepted; 1 rejected (a declaration is invalid); 2 declined (an unsupported feature); 3 error (usage, malformed input or an internal failure).

## Steps and predictions

All on war, on the B1-b tree (`/home/nse/alpoge_build/lean`, Lean v4.33.1), with `read_ahead_kb` at 128, ADN disabled and nothing else heavy running. `--search-path` is the tree's `$(lake env printenv LEAN_PATH)`.

| Id | What | Prediction | Confidence |
|---|---|---|---|
| C0 | Does con-leche read v4.33.1 `.olean` files? `con-leche --olean --search-path=… -- Statements` (only Mathlib and the 4 definitions) | Exit 0 | 0.75 |
| K0 | Controls with TC021's JSON export (lean4export, format 3.1.0): `fixture.base.ndjson` and `fixture.mut.ndjson` | Accepts the base (0) and rejects the mutant (1) | 0.8 |
| K1 | Control on `.olean`: a small project built with v4.33.1, with a good module (`target : 0 = 0 := rfl`) and another one that adds `trampaTC : False := True.intro` skipping the kernel (the T3 line of TC020-c) | Accepts the good one (0) and **rejects** the trap (1) | 0.85 |
| X | **TC021-c:** `con-leche --olean --schedule --schedule-memory=30G --schedule-log=… --search-path=… -- Main` (the whole closure of `Main`, module by module) | Exit 0 | 0.65 |
| CMP | **TC019-c:** TC019's challenge `Supplements.QA.Desafio` (generated again with `experiments/TC019/generar.py`) against `Main`: `con-leche --olean --compare --trusted-search-path=… --search-path=… -- Supplements.QA.Desafio Main` | Exit 0 | 0.55 (memory: `--compare` in `--olean` mode gathers everything in one process) |
| CM1 | TC019's mutant M1 (`1 / 2` → `1 / 3` in `RiemannZetaZerosOnLine`) against `Main`, like CMP | Exit 1 (rejected) | 0.85 |
| R | Memory | X stays within `--schedule-memory`; CMP and CM1 may run out of memory | X 0.8; CMP 0.5 |

**Reading:** exit 1 in X or CMP would be the most important possible result and would be published before anything else, with the message, after checking that it is not a limit of the tool. Exit 2 (declined) or 3 is not a rejection: it is reported as what it is. If K0 or K1 do not respond, that mode of con-leche does not count in this run. CM1 only counts as a control if CMP reaches an answer.

## Brake and time

- Steps C0, X, CMP and CM1 run inside a brake that stops them if free swap stays below 2 GB for 30 min (`experiments/TC021/freno.py`) **or** if their log does not grow for 60 min (the lesson of F27: a process can stall with swap free): `experiments/TC021-c/freno_b.py`, a copy of `freno.py` with that second condition, tested on the MacBook with a stalled process (exit 75 in 4 s) and with one whose log grows (not stopped). A braked step is INFRA.
- Total limit: the run must end before Friday 2026-12-04 at 23:00 Colombia time (04:00 UTC Saturday). Whatever has not finished is stopped by exact PID and reported as INFRA. Over the weekend war is for something else (Cristian's decision).

## Scripts

`experiments/TC021-c/`: `correr.sh` (the steps, sealed with `experiments/B0/sellar.py`), `freno_b.py`, `resumen.py` (verdicts against the predictions; `corrida_valida` requires K1 to respond and the cleanup to exit 0), `k1/K1Bueno.lean`, `k1/K1Trampa.lean` and `lanzar_war.sh` (scheduled task, inside `tools/evidencia.py`).

## Cleanup

The `src/Supplements/QA/` files that `generar.py` writes (and their `.olean` files) are deleted at the end, and `lake build --no-build Main` is checked to exit 0, as in TC019.

## What this does NOT show

- That con-leche is correct: its consistency proof is relative to ZFC with inaccessibles and to its transcription of Lean's type theory; it is a tool, not an authority.
- That Alpöge's mathematics is right: an "accept" says that the proof written in Lean passes another checker and proves exactly those statements.
- Run by an AI: not an independent reproduction.

## Seen before registering

- con-leche's README, `--help` (`ConLeche/Driver/Cli.lean`), `pins/README.md`, `lakefile.lean` and the header of its `.olean` reader, through the GitHub API.
- A DEV Community article (Nov 21) says con-leche accepted Alpöge's five theorems in 3 min 15 s on 64 threads. I do not know with which options, or on which build.
- The installation on war (clone and `lake build con-leche`) started on 2026-12-03 at 01:34 UTC, before this registration; it is the tool, not a measurement. I have not run con-leche on anything.
