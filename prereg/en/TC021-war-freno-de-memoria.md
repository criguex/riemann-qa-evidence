Translation of [prereg/TC021-war-freno-de-memoria.md](../TC021-war-freno-de-memoria.md), registered on 2026-12-01. Translated with AI assistance after registration; the Spanish original is the registered document and prevails.

# TC021 on war · With a memory brake and a summary that does not confuse a crash with a rejection

Registered on 2026-12-01 (UTC), **before running TC021** (nothing from Alpöge's tree has been exported or checked with these tools) and after TC019-b2. It complements [TC021-alpoge-kernel-independiente.md](TC021-alpoge-kernel-independiente.md), which is not edited.

AI use: written and run by an AI assistant (Claude Code, Opus 5.5, on Cristian's MacBook, with ssh to war) at the request of Cristian Guerra. **It is not an independent reproduction.**

## What changed since the pre-registration, because of TC019-b2

- **The export of the closure of the 5 theorems of `Main` exceeds 23 GB.** In TC019-b2, the same `lean4export Main -- <los 5 teoremas>` (the 5 theorems; inside Comparator) wrote 23.04 GB in about 2 h and had not finished when I stopped it. The pre-registration estimated 10 to 14 GB. lean4export was then using ~32 GB of its own (20.3 in RAM and 11.7 in swap) plus ~11 GB of mapped `.olean` files.
- **Without memory, a process does not crash: it stops making progress.** Comparator filled WSL's 64 GB of swap and stayed at 0 bytes per minute. With the registered `timeout`s (12 h for N, L1 and X; 24 h for L4L and L0), each checker in that state would keep war busy until its limit. The checkers load the export into memory (in the smoke test, 2 to 5.5 times the file size), so with more than 23 GB they probably do not fit.
- **`resumen.py` counts any code other than 0 as RECHAZA (REJECTS).** A checker killed by memory on the K1 **mutant** would be read as "the kernel rejected the trap" and the control would seem to respond.

Cristian's decision (2026-11-30): run TC021 **with a brake**.

## What changes

- **`experiments/TC021/freno.py`** (new): runs a command as a direct child and looks at `/proc/meminfo` every 60 s. If WSL's free swap stays **below 2 GB for 30 minutes in a row**, it prints `FRENO: …`, sends SIGTERM to the child and to each descendant (exact PIDs, with `pgrep -P`), after 60 s SIGKILL to whatever remains, and exits with **75**. Otherwise, it exits with the command's code. It looks at nothing else: a slow step with free swap is not braked.
- **`experiments/TC021/correr_b.sh`**: a copy of `correr.sh` with `freno.py` around the steps `n_*`, `l4l_*`, `l1_*`, `x_export` and `l0_leanchecker`. The `timeout`s, the order (K0, X, K1, H1 to H4) and the other steps do not change; `entorno` also stores `read_ahead_kb` and the SHA-256 of `freno.py`, and the `resumen` step uses `resumen_b.py`.
- **`experiments/TC021/resumen_b.py`**: a copy of `resumen.py` with one change in `acepta()`. Code 75 with `FRENO:` in the log gives **FRENADO** (BRAKED). Codes 134, 137, 139 and 143 (death by signal, e.g. the OOM killer) or a log with "out of memory" or "bad_alloc" give **INFRA**. Any other nonzero exit is still **RECHAZA**, as in `resumen.py`. FRENADO and INFRA do not count as a control response.
- **`experiments/TC021/lanzar_war.sh`**: launcher (model: `experiments/TC019/lanzar_war_b2.sh`), id `TC021`, scheduled task `AlpogeTC021`, memory watcher outside the receipt.

## Predictions

Those of [TC021-alpoge-kernel-independiente.md](TC021-alpoge-kernel-independiente.md), **unchanged** (K0 0.95; X 0.8; K1 0.9; H1 0.75; H2 0.65; H3 0.8; H4 0.75; R 0.6). They are judged by `resumen_b.py`; a FRENADO or INFRA is neither ACEPTA (ACCEPTS) nor RECHAZA, and the prediction for that step counts as **not met** (not as refuted). In addition, with what was seen in TC019-b2:

| Id | What | Prediction | Confidence |
|---|---|---|---|
| X-tam | Size of the export of the closure of the 5 theorems | More than 23 GB | 0.95 |
| F | Brake | It fires in at least one checker step (N, L4L or L1) on the real export (`k1_mut` or `base`) | 0.75 |
| F-X | Brake on `x_export` | It does not fire: without Comparator, lean4export has 40 GB of RAM and 64 of swap | 0.75 |

## Before launching

`read_ahead_kb` of WSL's `/` disk at 128, set as root right before; ADN disabled since 2026-11-30 (Cristian's decision), without Forge, ComfyUI or the supervisor; no other heavy process in WSL (`ps`); the watcher warns about Windows committed memory and about other heavy processes (F26).

## Seen before this pre-registration

- Everything from TC019-b2 (above and in `experiments/TC019/RESULTADOS.md`).
- `freno.py`, tested on the MacBook with a fake `/proc/meminfo`: with "swap full" it brakes and exits with 75 in ~4 s (`--minutos 0.05 --cada 1`); with free swap it returns the command's code (4); with a process that ignores SIGTERM, it finishes it off with SIGKILL after 60 s. On war, with `timeout 300 sleep 301` (which puts itself in its own group), it brakes with 75 and neither `timeout` nor `sleep` remains.
- `resumen_b.py`, tested with a fake folder: 75 with `FRENO:` → FRENADO; 137 → INFRA; "INTERNAL PANIC: out of memory" → INFRA; "declaration type mismatch" with 1 → RECHAZA; acceptances as before.
- I did not export or check anything from Alpöge's tree with these tools.

## Rules

Those of TC021. To stop a process by hand, its exact PID. If TC021 crashes, it is repeated with another id and another pre-registration. The predictions are not adjusted after seeing results.
