# TC021-c2 · Results: con-leche accepts the 5 theorems of `Main`; the comparison with the statement (CMP) was braked at 72% for disk

Pre-registration: [prereg/TC021-c2-con-leche-un-proceso.md](../../prereg/TC021-c2-con-leche-un-proceso.md) (commit `26336e0`, and its amendment 1 in `4723a90`, before running). [Leer en español](RESULTADOS-c2.md).

AI use: designed, written and run by an AI assistant (Claude Code, Opus 5.5, on Cristian's MacBook, over ssh to war) at Cristian Guerra's request. **This is not an independent reproduction.**

**Status: finished.** Receipt `evidence/TC021-c2/TC021-c2.run.json` (exit 0, 4,216 s, no missing results) and `TC021-c2.json` (`corrida_valida`: true; 6 of 8 match; CMP and CM1 braked). See [`evidence/TC021-c2/LEEME.md`](../../evidence/TC021-c2/LEEME.md).

## Where and with what

war (WSL2, 12 threads, `memory=40GB`, `swap=64GB` on C:), 2026-12-03 from 02:31:36 to 03:41:54 UTC, scheduled task `AlpogeTC021c2` → `experiments/TC021-c/lanzar_war_b.sh` → `correr_b.sh`, commit `4723a90`. `read_ahead_kb` of `/dev/sdd` at 128; ADN disabled. con-leche `f619b39` (Lean v4.36.0) on the B1-b build (Lean v4.33.1).

## Results against the registration

| Id | Prediction | Observed | Match? |
|---|---|---|---|
| C0 | 0 (0.75) | 0 | Yes |
| K0 | base 0, mutant 1 (0.8) | 0 and 1 | Yes |
| K1 | good 0, kernel-skipping trap 1 (0.85) | 0 and 1 | Yes |
| **X2** | **0 (0.65)** | **0: "accepted 1468414 declarations (--verified)"**, 35 min 46 s, 23.7 GiB peak (`/usr/bin/time`: 24,835,608 KB) | **Yes** |
| R-X2 | Not stopped by swap (0.6) | Not stopped: swap used up to 11.3 GB; C: went from 33 to 18 GB free (the disk brake was at 8) | Yes |
| CMP | 0 (0.55) | **Braked (75, INFRA)** at 1,647 s, at declaration 1,933,071 (72%): the disk brake saw 7.97 GB free on C:. It had read the 10,499 modules of the challenge and `Main` (772,136 constants on the challenge side) | — (not a refusal) |
| CM1 | 1 (0.85) | **Braked (75)** after 5 s: C: was still under 8 GB | — |
| R | CMP may run out of memory (0.5) | Not out of memory: swap up to 13.2 GB and 25.7 GB for the largest process; what ran out was the disk | — |

- The 5 theorems (`riemannHypothesis`, `riemannZeta_eq_zero_re`, `LFunction_ne_zero_of_half_lt_re`, `LFunction_eq_zero_re`, `LFunction_eq_zero_re_of_isPrimitive`) each appear once as "theorem …" in the check log (`x2_cinco.tsv`), and there are no warning or decline lines.
- Phases: reading the `.olean` files 224 s, checking 2,043 s with 12 threads (98.9% busy). Slowest check: 77.9 s (`PI.PC.loop_run._proof_1_1`).
- Before running, as a rehearsal of the `--constant` option, I ran con-leche on `Statements` with `--constant=RiemannHypothesis --constant=RiemannZetaZerosOnLine`: exit 0, 51,216 declarations, 30 s. It is a syntax rehearsal, not part of the run.

## What it says and what it does not

- **It says:** a checker different from Lean's kernel, written separately and with its own `.olean` reader, checked the 5 theorems of `Main` and everything they use (1,468,414 declarations) and **accepted them**. It answers the question "does another kernel accept it?", which TC019-b2 and TC021 could not answer on war.
- **It does not say:** that Alpöge's mathematics is right; that con-leche has no bugs (its consistency proof is relative to ZFC with inaccessibles); nor that `Main` proves exactly the statements of `Statements.lean` (that is CMP, which was braked). It was run by an AI, on the repository author's machine: it is not an independent reproduction.

## Why CMP was braked and what comes next

- WSL's swap is a virtual disk on C: that grows and does not shrink while WSL stays on. With X2 it grew to about 11 GB and with CMP past 13 GB; C: went from 33 to 8 GB free and the brake acted, as registered in amendment 1 (the point was for this to happen before WSL panicked, as in TC021-c). When the run ended, C: was back to 28 GB free.
- The cleanup exited with 0: the `Supplements/QA/` files were deleted and `lake build --no-build Main` exits with 0.
- With Cristian's agreement (Dec 2), the partial TC021 export (`main5.ndjson`, 23 GB, inside WSL) and the dumps of the TC021-c crash (2.6 GB, on Windows) were deleted, and Ubuntu's virtual disk was compacted: C: went from 30.7 to 52.2 GB free. CMP and CM1 will be repeated under another id and pre-registration, with more room on C:.
