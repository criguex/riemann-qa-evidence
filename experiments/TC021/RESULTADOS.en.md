Spanish original: [RESULTADOS.md](RESULTADOS.md). Translated with AI assistance; if they differ, the Spanish original prevails.

# TC021 · Results: K0 holds; the export of `Main` does not fit on war (no kernel verdict)

Pre-registration: [prereg/TC021-alpoge-kernel-independiente.md](../../prereg/TC021-alpoge-kernel-independiente.md) and, for war, [prereg/TC021-war-freno-de-memoria.md](../../prereg/TC021-war-freno-de-memoria.md) (commit `9b04f38`, before running).

AI use: an AI assistant (Claude Code, Opus 5.5, on Cristian's MacBook, with ssh to war) designed, wrote and ran it at Cristian Guerra's request. **It is not an independent reproduction.**

## In one line

**The three checkers respond on the small control (K0), but the export of the closure of the 5 theorems of `Main` does not fit on war:** `lean4export` gets stuck at 23 GB, when its expression table has to double with everything in swap. There is no verdict from any kernel on Alpöge's proof.

## Where and with what it ran

war (WSL2, 12 threads, `memory=40GB`, `swap=64GB`), 2026-12-01 from 13:41:52 to 16:59:35 UTC, scheduled task `AlpogeTC021` → `experiments/TC021/lanzar_war.sh` → `correr_b.sh`. `read_ahead_kb` of the `/` disk at 128; ADN disabled (no Forge or ComfyUI); no other heavy process (the watcher saw none). Tools: those from `herramientas.sh` (lean4export `15f6055`, lean4lean `f38a450`, nanoda `0da9f98`, Lean v4.33.1).

| Receipt | Code | Duration | `cambios_sin_commit` |
|---|---|---|---|
| `evidence/TC021/TC021.run.json` | −15 (stopped by hand, Cristian's decision) | 11,862 s | true (uncommitted evidence of earlier runs in the war clone) |

## Results against the pre-registration

| Id | Prediction | Observed | Matches? |
|---|---|---|---|
| K0 | N, L4L and L1 accept the fixture's base and reject the mutant (0.95) | **Yes, all three.** N: «Checked 18 declarations with no errors» / code 101, `panicked at src/tc.rs:988:71`. L4L: «checked 9 declarations» / 1, «declaration type mismatch». L1: `LEAN_KERNEL_ACCEPT` / 2, `LEAN_KERNEL_REJECT … declaration type mismatch` | Yes |
| X | `lean4export` ends with 0 (0.8) | **It did not finish**: 23,040,806,912 bytes and stuck; stopped at 3 h 16 min (code 143) | No (INFRA) |
| X-tam | More than 23 GB (0.95) | More than 23,040,806,912 bytes: it holds, but without the final size | Yes (bound) |
| F-X | The brake does not trigger in `x_export` (0.75) | It did not trigger (swap reached 29.5 of 64 GB) | Yes |
| K1, H1 to H4, F | — | **Did not run** (the run stopped at X) | — |
| R | No step dies from memory (0.6) | None died; X got stuck because of memory | No |

## What happened with the export

- `x_export` started at 13:43:49 UTC. It wrote **18.2 GB in 31 min**, then slowed down (21.4 GB at one hour, 23.0 GB at ~2 h) and from ~15:45 **wrote nothing more**.
- The last expression written has id 402,653,120. `lean4export` keeps each already exported expression in `visitedExprs : HashMap Expr Nat := HashMap.emptyWithCapacity 10000000` (`Export.lean`, line 38). The table doubles when it is 75 % full; with 2²⁹ slots that happens at **0.75 × 2²⁹ = 402,653,184** entries. At that point a table of 2³⁰ slots (8 GB of pointers) must be created and 400 million entries moved, which were largely in swap.
- Measured over 120 s at ~16:50 UTC: **0 bytes written, 26 s of CPU, 662,282 major page faults** (~5,500 per second). `lean4export`: 12.9 GB in RAM, 19.1 GB in swap and ~19.6 GB of mapped `.olean` files; maximum RSS of the step, 35.2 GB.
- **TC019-b2 got stuck at the same place**: there lean4export, inside Comparator, had written 23,040,405,754 bytes when I stopped it. The difference is 401,160 bytes. The stall was not (only) due to Comparator's memory: it is the same rehash of `lean4export`'s table.
- The brake (free swap < 2 GB for 30 min) did not trigger because swap did not fill: the rehash does not ask for more memory all at once, it only walks it from disk. **A step can stop advancing with free swap**, and the brake is useless for that (FINDINGS F27).

## What this shows and what it does not

- **Shows:** the three checkers, compiled on war, tell a well-typed theorem from a mutated one (K0). And the closure of the 5 theorems of `Main` has **more than 402 million expressions** and its export exceeds 23 GB: with 40 GB of RAM for WSL, `lean4export` does not finish it in a reasonable time.
- **It shows nothing about Alpöge's proof.** No kernel checked the export of `Main`. It is not a rejection.
- To continue, more memory is needed: raising WSL's (war has 64 GB physical) or a machine with more RAM, and for the checkers probably much more (in the smoke test they used 2 to 5.5 times the size of the export). Another route is a `lean4export` with the table created at its final size from the start, so that it does not double; that changes the tool and would need its own pre-registration.
- An AI ran it: it is not an independent reproduction.
