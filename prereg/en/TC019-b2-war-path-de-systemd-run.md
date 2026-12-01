Translation of [prereg/TC019-b2-war-path-de-systemd-run.md](../TC019-b2-war-path-de-systemd-run.md), registered on 2026-11-30. Translated with AI assistance after registration; the Spanish original is the registered document and prevails.

# TC019-b2 · Comparator against `Main` on war, again: the `systemd-run` PATH

Registered on 2026-11-30, **after** TC019-b (which never got to run Comparator) and before launching TC019-b2. It complements [TC019-alpoge-comparator.md](TC019-alpoge-comparator.md) (with its Nov 30 addendum), which is not edited any further.

AI use: written and run by an AI assistant (Claude Code, Opus 5.5, on Cristian's MacBook, with ssh to war) at the request of Cristian Guerra. **It is not an independent reproduction.**

## What happened in TC019-b

`TC019-b` (task `AlpogeTC019b`, `lanzar_war_b.sh`, commit `4a3d294`) ran on 2026-11-30 from 16:43:38 to 16:46:34 UTC, with `read_ahead_kb` at 128. `entorno`, `generar`, `al_dia_con_QA` and `limpiar` exited with 0, but **the 8 Comparator runs exited with 2 in 0.00 s**: `bash: -c: line 1: syntax error near unexpected token '('`.

The cause is an error of mine in `correr_b.sh`. The `systemd-run` prefix has `-E PATH=$PATH` unquoted inside a `bash -c "…"`, and the WSL PATH includes the Windows directories (`/mnt/c/Program Files (x86)/NVIDIA Corporation/PhysX/Common`, among others). The parenthesis breaks the syntax of the `bash -c`. On the Mac mini (TC019-a) it was not seen because there is no `systemd-run` there and the prefix is empty. **Comparator did not run even once**: there is no verdict at all, and `resumen.py` marked the 8 as INFRA «sin clasificar» ("unclassified"). The B1 tree stayed as it was: `limpiar` deleted `src/Supplements/QA` and its artifacts, and `lake build --no-build Main` exited with 0. FINDINGS F25.

## What changes

- `experiments/TC019/correr_b2.sh`: a copy of `correr_b.sh` with **a single change**: `export PATH="$HOME/.elan/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin"` (Linux directories only) instead of `"$HOME/.elan/bin:$PATH"`. No other step changes.
- `experiments/TC019/lanzar_war_b2.sh`: a copy of `lanzar_war_b.sh` with `correr_b2.sh`, this pre-registration and id `TC019-b2`. Scheduled task `AlpogeTC019b2`.

## Seen before this pre-registration

- Everything from TC019-b (above): no Comparator run, no export.
- **Test of the fixed prefix** (war, 2026-11-30, without a receipt): with the PATH above, `systemd-run --user --wait --collect --pipe --property=RestrictAddressFamilies=~AF_UNIX -E PATH=… -E COMPARATOR_LANDRUN=… --working-directory=<árbol de B1> -- lake env sh -c '…'` exits with 0. Inside, Lake builds its PATH and `LEAN_PATH` (11 entries), `lean` is the v4.33.1 one, opening an AF_UNIX socket gives `[Errno 97] Address family not supported by protocol`, and `systemd-run` prints `Memory peak` at the end. I did not run Comparator.

## Predictions

Those of [TC019-alpoge-comparator.md](TC019-alpoge-comparator.md) for TC019-b, **unchanged**: B0 ACCEPTED (0.7), M1 to M5 KILLED at the statement (0.95; M5 0.9), C1 and C2 ACCEPTED (0.85 and 0.75) and R (0.5). What the addendum said still holds: the RSS in `<paso>.time` does not measure Comparator (it runs under `systemd-run`); the memory is `Memory peak` and the watcher.

## Rules

Those of TC019. If TC019-b2 crashes, it is repeated with another id (`TC019-b3`) and another pre-registration. Noted in `experiments/G2/corridas-repetidas.tsv`.
