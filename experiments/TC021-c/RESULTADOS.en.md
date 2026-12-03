# TC021-c · Results: con-leche reads Alpöge's build and catches the kernel-skipping trap; X did not finish (WSL panicked with C: full)

Pre-registration: [prereg/TC021-c-con-leche.md](../../prereg/TC021-c-con-leche.md) (commit `95e679a`, before running). Repeat: [prereg/TC021-c2-con-leche-un-proceso.md](../../prereg/TC021-c2-con-leche-un-proceso.md). [Leer en español](RESULTADOS.md).

AI use: designed, written and run by an AI assistant (Claude Code, Opus 5.5, on Cristian's MacBook, over ssh to war) at Cristian Guerra's request. **This is not an independent reproduction.**

## In one line

**con-leche reads the Lean v4.33.1 `.olean` files of Alpöge's build (it accepts `Statements`, 750,226 declarations) and rejects the declaration that skipped the kernel; X (the whole closure of `Main`, module by module) was going to take 8 days, and the run died after 31 min, when war's C: filled up and the WSL kernel panicked.** There is no verdict on `Main` nor on the comparison with the statement (CMP and CM1 did not run).

## Where and with what

war (WSL2, 12 threads, `memory=40GB`, `swap=64GB` on C:), 2026-12-03 from 01:42:38 to 02:13:45 UTC, scheduled task `AlpogeTC021c` → `experiments/TC021-c/lanzar_war.sh` → `correr.sh`. `read_ahead_kb` of `/dev/sdd` at 128; ADN disabled from 02:11 UTC (stopped before that). con-leche `f619b39` (Lean v4.36.0). There is no `.run.json` receipt: `tools/evidencia.py` died with WSL. See [`evidence/TC021-c/LEEME.md`](../../evidence/TC021-c/LEEME.md).

## Results against the registration

| Id | Prediction | Observed | Match? |
|---|---|---|---|
| C0 | Reads v4.33.1 `.olean`: `Statements`, exit 0 (0.75) | **Exit 0:** "accepted 750226 declarations (--verified)", 147.7 s, 3.0 GiB peak | Yes |
| K0 | Accepts the JSON export base (0) and rejects the mutant (1) (0.8) | Base: "accepted 9 declarations", 0. Mutant: "invalid: type mismatch in theorem target", 1 | Yes |
| K1 | Accepts the good module (0) and **rejects** the kernel-skipping trap (1) (0.85) | Good: "accepted 63937 declarations", 0, 5.6 s. Trap: "invalid: type mismatch in theorem trampaTC", 1, 8.5 s | Yes |
| X | `--schedule` on `Main`, exit 0 (0.65) | **Did not finish.** At 1,562 s: 405 modules (0.2%), 9 workers, 16 GB RSS, "8d11h eta". Died with WSL after 31 min | No (INFRA) |
| CMP, CM1 | 0 and 1 | Did not run | — |
| R | X stays under `--schedule-memory` (0.8) | While it ran, yes: 28.3 GB reserved of 27.0 GB allowed, with 16 GB real RSS | Yes, as far as it went |

## What killed the run

- At 02:13:04 UTC, Windows on war logged that **C: had no space** (Volsnap event 24: not enough disk space on C: to grow shadow copy storage).
- At 02:13:45 UTC, the WSL kernel failed to **read from swap** (`Read-error on swap-device`, `I/O error, dev sdc`), WSL's `init` died with SIGBUS (`exitcode=0x00000087`) and the kernel panicked ("Attempted to kill init!"). Saved as `evidence/TC021-c/infra-kernel-panic.txt`.
- WSL's swap is a virtual disk on C: (`C:\Users\criguex\wsl-swap.vhdx`) that grows with use. With C: full, that disk could not answer.
- **What filled C: is not known.** The watchdog did not look at Windows' disk (nor at committed memory, which F26 had promised). In its samples, used swap never went over 3 GB. After the panic, Windows deleted the shadow copies of C: (up to 18.6 GB) and WSL recreated swap at 37 MB: today's 32.9 GB free does not show the disk at that time.
- **ADN:** I turned it off two minutes earlier (Cristian's request). I found no link: no ADN processes were alive and its supervisor does not call `wsl`. Noted because of the timing.

## What changes in TC021-c2

- X is replaced by X2: a single process with `--constant` for the 5 theorems (registered before the cause of the crash was known).
- A disk brake (`freno_c.py`): it stops the step if `/mnt/c` has less than 8 GB free (checked every 5 s). The watchdog also logs C:'s free GB every minute.
- See F31.
