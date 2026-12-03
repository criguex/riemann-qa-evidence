Translation of [prereg/TC020-b-war-vigilante-y-herramientas.md](../TC020-b-war-vigilante-y-herramientas.md), registered on 2026-11-30. Translated with AI assistance after registration; the Spanish original is the registered document and prevails.

# TC020-b · Traps at the bottom, on war, with the TC017-c tools and a watcher that cuts only Lake

Registered on 2026-11-30, **before running TC020 on war** (nothing has been planted or compiled in Alpöge's tree) and with TC019-b2 running. It complements [TC020-alpoge-trampas-en-el-fondo.md](TC020-alpoge-trampas-en-el-fondo.md), which is not edited.

AI use: written and to be run by an AI assistant (Claude Code, Opus 5.5, on Cristian's MacBook, with ssh to war) at the request of Cristian Guerra. **It is not an independent reproduction.**

## Why a copy of the script

Rereading `experiments/TC020/correr.sh` with what was learned in TC017 (war), three steps do not work as they are with `Main` (175,187 modules, 2.7 million constants):

1. **A2** calls the original `axiomas-entorno`, the one with the two bottlenecks that only showed up with `Main` (FINDINGS F22 and F23; with it, TC017's A2 was stopped at 9 h without finishing). The copy uses `axiomas-entorno-c`, which in TC017-c walked `Main` in 1 h 28 min and gave the same JSON as the original on five environments.
2. **The K3 watcher**, when cutting, used `pkill -INT -f 'lake build Main'`. That command line is also carried by the step's `bash -c`, `/usr/bin/time`, `sellar.py` and the watcher itself, so the cut would have reached all of them (error F24 of TC017-b) and the step would have been left without its final lines. Its regular expression is fine (it goes through two layers of bash quoting and Python receives `Built (\S+)`). The copy uses `experiments/TC020/build_vigilado.py`: Lake is its direct child, the criterion is the same ("Built" of a module outside R) and the SIGINT goes only to Lake's PID.
3. **GA** re-elaborates the planted file with `lake env lean`, without the `leanOptions` and `moreLeanArgs` of Alpöge's lakefile. In TC017 that gave an error and false `sorryAx` in `CutMainCpt.lean`. The registered step (`ga_gb`) is kept and `ga_gb_opciones` is added, with `experiments/TC017/guardian_b.py` and the same six options as TC017-c.

In addition, a new step, **`k3_inodos`** (`experiments/TC020/k3_inodos.py`), measures K3 without depending on Lake's log. The copy is built with `cp -al` and Lake replaces the `.olean` of each module it recompiles (measured on the Mac mini, TC020 pre-registration), so the recompiled ones are those that have a different inode from the original. It compares that set with R.

## What changes

- `experiments/TC020/correr_b.sh`: a copy of `correr.sh`, with the registered steps the same and in the same order, except `build` (now with `build_vigilado.py`) and `a2_entorno` (now with `axiomas-entorno-c` and the same arguments). New steps: `k3_inodos` after `build` and `ga_gb_opciones` after `ga_gb`. `entorno` also stores `read_ahead_kb` and the SHA-256 of the new files and of `axiomas-entorno-c`, and it waits for RAM ≥ 3 GB before the steps that import `Main`.
- `experiments/TC020/build_vigilado.py` and `experiments/TC020/k3_inodos.py`, new.
- `experiments/TC020/lanzar_war_b.sh`: runs T1, T2 and T3 **one after another** (only one heavy thing at a time), each with its own receipt (`evidence/TC020-b-T<n>/`), and deletes the copy `$W/T<n>` when each one finishes, as in the plan.
- `sembrar.py`, `dependientes.py` and `resumen.py` **do not change**. `resumen.py` judges GA with `guardian.json` (the registered step) and K3 with «FUERA DE R» ("OUTSIDE R") in the log, as registered; GA with options and K3 by inodes are reported separately.

## Predictions

Those of TC020, **unchanged**, for B, A1, A2, GA, GB, E-nuestro and E-tamnd on T1, T2 and T3, and K1 to K3. For the new steps:

| Id | What | Prediction | Confidence |
|---|---|---|---|
| K3b | `k3_inodos` on each trap | The recompiled modules are all in R (code 0), and they are all of R | 0.85 |
| GA-b | `ga_gb_opciones`, GA | T1 KILLED, T2 KILLED, T3 SURVIVED (the same as the registered GA) | 0.85 |
| GB-b | `ga_gb_opciones`, GB of the guard's module | T1 and T2 PASS; T3 KILLED | 0.8 |

A risk, declared before running: if GA without options cannot elaborate the planted file, `resumen.py` counts it as KILLED (its rule is «código ≠ 0 o axiomas no permitidos», "code ≠ 0 or non-allowed axioms"), and on T3 that would be a false KILLED. If it happens, it is reported as what it is, with GA-b next to it, and the rule is not changed.

`gb_fresh` has `timeout 12h`. If it is cut by time (code 124), `resumen.py` would count it as KILLED: it is reported as **INFRA**, not as KILLED.

## Order

TC020-b runs **after TC021**, as the TC020 pre-registration says («después de TC017, TC019-b y TC021», "after TC017, TC019-b and TC021"). Cristian decided this on 2026-11-30, when asked (his initial request was TC020 before TC021).

## Before launching (as in TC019-b2)

`read_ahead_kb` of WSL's `/` disk at 128, set as root right before launching; Windows memory (Forge and ComfyUI remain closed since TC019-b, by Cristian's decision); and nothing heavier running on war.

## Seen before this pre-registration

- Nothing about Alpöge's tree: no module has been planted or compiled.
- `build_vigilado.py` and `k3_inodos.py`, tested on the MacBook on a toy tree with a fake `lake` (a script that prints lines "✔ [n/m] Built X (Ns)"): with a "Built" outside R, it cuts and exits with 9; with everything in R, it exits with the command's code (0 and 1); `k3_inodos` gives 0 when the replaced `.olean` files are in R and 1 when one is not.
- The format of Lake's lines, from the B1-b log: `✔`, `⚠` or `ℹ`, `[n/m] Built <Módulo> (Ns)` (14,357 "Built" lines).
- I checked that the regex in `correr.sh` matches after the two layers of quoting (bash -c inside bash -c).

## Rules

Those of TC020. To stop a process by hand, its exact PID. If a trap crashes, it is repeated with another id and noted in `experiments/G2/corridas-repetidas.tsv`. The predictions are not adjusted after seeing results.
