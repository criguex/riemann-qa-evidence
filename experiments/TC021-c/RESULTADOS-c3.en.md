# TC021-c3 (TC019-c) · Results (in progress): con-leche confirms that `Main` proves exactly the 5 statements of the challenge

Pre-registration: [prereg/TC021-c3-con-leche-comparar.md](../../prereg/TC021-c3-con-leche-comparar.md) (commit `4a33557`, before running). [Leer en español](RESULTADOS-c3.md).

AI use: designed, written and run by an AI assistant (Claude Code, Opus 5.5, on Cristian's MacBook, over ssh to war) at Cristian Guerra's request. **This is not an independent reproduction.**

**Status: in progress.** Data read over ssh on war while CM1 is still running; the receipt and files come into the repository when it ends.

## Where and with what

war (WSL2, 12 threads, `memory=40GB`, `swap=64GB` on C:, 52 GB free at the start), from 2026-12-03 at 04:10:43 UTC, scheduled task `AlpogeTC021c3` → `experiments/TC021-c/lanzar_war_c.sh` → `correr_c.sh`, commit `4a33557`. `read_ahead_kb` of `/dev/sdd` at 128; ADN disabled. con-leche `f619b39` (Lean v4.36.0) on the B1-b build (Lean v4.33.1).

## Results so far

| Id | Prediction | Observed | Match? |
|---|---|---|---|
| K1 | 0 and 1 (0.85) | 0 and 1 | Yes |
| **CMP** | **0 (0.55)** | **0:** "accepted 750231 declarations, 5 axioms justified by the solution Main (2660201 declarations accepted) (--verified)", and a line "theorem … justified by the solution" for each of the 5 theorems. 54 min 40 s, 27.7 GiB peak (`/usr/bin/time`: 29,040,836 KB) | **Yes** |
| R | Not stopped by the brake (0.6) | Not stopped: C: went from 52 to about 30 GB free; swap up to 14.7 GB | Yes |
| CM1 | 1 (0.85) | In progress | — |

- How to read it: with `--compare`, con-leche checks the challenge (`Supplements.QA.Desafio`, which has the 5 statements copied from `Statements.lean` with `sorry`) and the solution (`Main`) separately, treats the 5 challenge theorems as what must be justified, and checks that the solution has theorems with the same name and **the same type**, checked end to end. 750,231 declarations on the challenge side and 2,660,201 on the solution side.
- The log has no warning or decline lines (those containing "warn" or "unsupported" are Lean names, such as `Lean.Macro.throwUnsupported`).

## What it says and what it does not

- **It says:** a checker different from Lean's kernel confirms that `Main` proves **exactly** the 5 statements of `Statements.lean` (the Riemann hypothesis and its four companions), without changing any type. It is the question Comparator could not answer on war (TC019-b2).
- **It does not say:** that Alpöge's mathematics is right, that con-leche has no bugs, or that the statement in `Statements.lean` is the Riemann hypothesis (TC018 and TC023 checked that). CM1, the control with a changed statement, has not finished: until it refuses, this run has not shown that `--compare` notices a change. An AI ran it on the repository author's machine.
