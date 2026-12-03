Translation of [prereg/TC021-c2-con-leche-un-proceso.md](../TC021-c2-con-leche-un-proceso.md), registered on 2026-12-03. Translated with AI assistance at registration time; the Spanish original is the registered document and prevails.

# TC021-c2 · con-leche again: X in a single process, limited to the 5 theorems

Registered on 2026-12-03 (UTC), **after** TC021-c was cut short and **before** running TC021-c2. It complements [TC021-c](TC021-c-con-leche.md), which is not edited.

AI use: written and run by an AI assistant (Claude Code, Opus 5.5, on Cristian's MacBook, over ssh to war). **This is not an independent reproduction.**

## What happened in TC021-c

`TC021-c` (task `AlpogeTC021c`, commit `95e679a`) started on 2026-12-03 at 01:42 UTC.

- **As predicted:** C0 (con-leche reads the v4.33.1 `.olean` files: `Statements`, exit 0), K0 (JSON export: base 0, mutant 1) and K1 (`.olean`: the good module 0, the one with the kernel-skipping declaration 1).
- **X (`--schedule`, the whole closure of `Main`) could not finish in time:** at 1,562 s it had done 405 modules (0.2%), with 9 processes and 16 GB of total RSS, and con-leche itself estimated **8 days and 11 hours** (`x_main.tsv`). Each process loads all the imports of its module.
- **WSL restarted** on 2026-12-03 at 02:13:56 UTC (21:13:56 in Colombia; `uptime -s` and `journalctl --list-boots` on war), with X running. The watchdog's last sample is from 02:12:11 UTC (28 GB available, 1.7 GB of swap). About two minutes earlier I had stopped and disabled the Windows task `ADN-Generation-Server` (another project; Cristian asked to turn it off until Friday). **I do not know whether one thing caused the other:** ADN's code does not call `wsl`, and the Windows logs of those minutes only show the Hyper-V switch recreating the network of the new machine. All processes of the run died: `x_main.tsv` has no closing lines and there is no `evidencia.py` receipt. B1's tree was not touched (X only reads and `generar` had not run).

## What changes

- **X is replaced by X2:** `con-leche --olean --progress --constant=riemannHypothesis --constant=riemannZeta_eq_zero_re --constant=LFunction_ne_zero_of_half_lt_re --constant=LFunction_eq_zero_re --constant=LFunction_eq_zero_re_of_isPrimitive --search-path=… -- Main`: a single process that checks the 5 theorems and everything they mention, which is also what TC021 and Comparator checked. It runs with the same brake (`freno_b.py`: free swap under 2 GB for 30 min, or a log that does not grow for 60 min).
- `experiments/TC021-c/correr_b.sh`: a copy of `correr.sh` with that single change in the X step (renamed `x2_cinco`); the other steps are the same and in the same order (C0, K0, K1, X2, generar, CMP, CM1, limpiar, resumen). `resumen_b.py`: a copy of `resumen.py` that reads `x2_cinco` instead of `x_main`. `lanzar_war_b.sh`: id `TC021-c2`, task `AlpogeTC021c2`.
- Same deadline: everything ends before Friday 2026-12-04 at 23:00 Colombia time.

## Predictions

Those of TC021-c for C0, K0, K1, CMP, CM1 and R, **unchanged**. For X2:

| Id | What | Prediction | Confidence |
|---|---|---|---|
| X2 | con-leche on the 5 theorems of `Main` and everything they mention, in one process | Exit 0 | 0.65 |
| R-X2 | Memory of X2 | Not stopped by the swap brake | 0.6 |

## Already seen before registering

Everything from TC021-c (above). I have not run con-leche with `--constant` or in single-process mode on anything from Alpöge.

## Amendment 1 · 2026-12-03, before running

After registering the above I found the immediate cause of TC021-c's crash: **war's C: filled up** (Volsnap event 24 at 02:13:04 UTC), WSL's swap (a virtual disk on C:) returned read errors and the WSL kernel panicked at 02:13:45 UTC (`evidence/TC021-c/infra-kernel-panic.txt`; F31). I do not know what filled the disk. Changes, none to the predictions:

- The steps run with `experiments/TC021-c/freno_c.py` (a copy of `freno_b.py`) instead of `freno_b.py`. It adds a single condition: if `/mnt/c` has less than 8 GB free, it sends SIGTERM to the step's group, SIGKILL after 5 s if anything is left, and exits with 75 (INFRA). It checks every 5 s instead of every 60 (the other two conditions still measure in minutes). Tested on the MacBook: with an impossible threshold it brakes at once (75); with a low one it returns the command's exit code (3 and 0).
- The watchdog of `lanzar_war_b.sh` adds one column, `c_libre_gb` (free GB of `/mnt/c`).
- With about 33 GB free on C: and the brake at 8 GB, WSL's swap can grow by about 25 GB. If X2 needs more, the brake stops it and that is INFRA, not a refusal.
