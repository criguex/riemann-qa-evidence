Translation of [prereg/TC017-b-war-axiomas-entorno-lineal.md](../TC017-b-war-axiomas-entorno-lineal.md), registered on 2026-11-30. Translated with AI assistance after registration; the Spanish original is the registered document and prevails.

# TC017-b · The war part again, with `axiomas-entorno` fixed (one line)

Registered on 2026-11-30 (UTC), **after** stopping step A2 of the `TC017` run on war and before running `TC017-b`. It complements [TC017-alpoge-axiomas.md](TC017-alpoge-axiomas.md), which is not edited. Not to be confused with [TC017-b-macmini-nombres-de-archivo.md](TC017-b-macmini-nombres-de-archivo.md) (the Mac mini repeat, with id `TC017-macmini-b`).

AI use: written and run by an AI assistant (Claude Code, Opus 5.5, subagent on Cristian's MacBook, with ssh to war and to the Mac mini) at the request of Cristian Guerra. **It is not an independent reproduction.**

## What happened in TC017 (war)

The `TC017` run (scheduled task `AlpogeTC017`, `experiments/TC017/lanzar_war.sh`, commit `9814b37`) started on 2026-11-29 at 19:50 UTC.

- **A1 finished** (code 0, 59 min, most of it importing `Main`).
- **A2 could not finish.** `axiomas-entorno` imported `Main` (186,200 modules in 2,638 s), counted 2,701,132 constants and built the graph (236,322,623 edges, 15 axioms in the environment, at 7,570 s). Then it spent **more than 7 h** in step 3 (the backward graph) without writing anything else, at 100 % of one core, with about 5,000 minor page faults per second: the cost of allocating a new array of 2.7 million slots (21.6 MB) per second.
- **The cause, confirmed on the Mac mini:** in step 3, `cnt := cnt.modify (i + 1) (· + cnt[i]!)`. The function passed to `modify` names `cnt`, so `cnt` is not unique and **each iteration copies the whole array**. The step takes time proportional to n². Measured with the original tool on the Mac mini: 14 s with 125,472 constants, 38 s with 208,503, 96 s with 289,661 and 699 s with 771,134 (TC017-macmini-b), an exponent of 2.0 to 2.2. With the 2,701,132 constants of `Main` and one copy per second, the step would take about 2.7 million seconds (a month). On the Mac mini and in the smoke test it was not noticed because the environments were small.
- I stopped `axiomas-entorno` with `kill -TERM` on 2026-11-30 at 05:57:56 UTC (the `a2_entorno` step ended with code 143). `correr.sh` continued on its own with A3, `copiadas` and `resumen`, as its rule says («ningún paso se salta», "no step is skipped"). Its receipt stays as is and the run is noted in `experiments/G2/corridas-repetidas.tsv`.

The error is mine: I wrote that `modify` and tested it only on small environments, where the quadratic behavior does not show.

## What changes

- **`experiments/TC017/axiomas-entorno-b/`**: a copy of `axiomas-entorno/` with **a single code change**, in step 3: `cnt[i]!` is read before modifying (`let previo := cnt[i]!; cnt := cnt.modify (i + 1) (· + previo)`), plus the comments that explain it. The dependency rule, the search, the stored lists, the JSON and the dump are the same.
- **`experiments/TC017/correr_b.sh`**: a copy of `correr.sh` with two changes: the `a2_entorno` step calls `$H/axiomas-entorno-b/…/axiomas-entorno`, and the `entorno` step also stores the SHA-256 of the source and of the binary of `axiomas-entorno-b`. The other steps (A1, A3 with `guardian.py` unchanged, `copiadas` and `resumen.py` unchanged) are the same, and are run again in full so the receipt has everything.
- **`experiments/TC017/lanzar_war_b.sh`**: a copy of `lanzar_war.sh` with this pre-registration, `correr_b.sh` and the source of `axiomas-entorno-b` as receipt inputs. Id `TC017-b`, output `evidence/TC017-b/`, scheduled task `AlpogeTC017b`.
- `axiomas-entorno-b` is compiled on war in `$H/axiomas-entorno-b` (`cp -R` of the repo folder and `lake build`, same toolchain), the way `herramientas.sh` compiled the original.
- The TC017 files (`correr.sh`, `axiomas-entorno/`, `lanzar_war.sh`) are not touched.

## Seen before this pre-registration

- **A1 of TC017:** the 5 theorems give `[propext, Classical.choice, Quot.sound]` (`evidence/TC017/a1_print_axioms.tsv`).
- **A2 of TC017, as far as it got:** 186,200 modules, 2,701,132 constants, 236,322,623 edges and **15 axioms in the environment** (the same number as in the environment of `import Statements` on the Mac mini). Their names were not seen, nor any recomputed axiom, nor the stored lists.
- **A3 of TC017, up to this pre-registration:** in `src/Main.lean`, GA flagged only `GUARDIAN_RHTIPO riemannHypothesis` (expected), K3 responded and GB gave PASS. The other two files were still running.
- **Equivalence of `axiomas-entorno-b` with the original, on the Mac mini** (same toolchain v4.33.1, binary `eb5a89bd…46fe`): with the same arguments, the JSON (without the `segundos` field) comes out **identical** on the K1 and K2 control (`TrampaUsa`, against `evidence/TC017-macmini-b/control.json`), on `import Statements` of the cache copy (771,134 constants, against `evidence/TC017-macmini-b/h6_cache.json`) and on `Mathlib.Logic.Basic`, `Mathlib.Topology.Basic` and `Mathlib.Analysis.Normed.Field.Basic`. The `Statements` dump has the same SHA-256 as that of TC017-macmini-b (`b64a60e5…432c`). Times for the graph and the axioms: 3, 7 and 15 s on the three from Mathlib (before 14, 38 and 96 s) and 250 s on `Statements` (before 699 s). These tests have no receipt: they are the prior check, and they are declared here.
- **Changes in war's environment during TC017** (performance only; they do not change any result): `read_ahead_kb` of the WSL disk (`/dev/sdd`) lowered from 8,192 to 128 on 2026-11-29 at 22:52 UTC (it stays that way for TC017-b); `vm.swappiness` at 10 between 01:05 and 01:07 UTC (it went back to 60); `drop_caches` once at 02:57 UTC. All three were done with TC017 running, to understand why A2 was not progressing.

## Predictions

Those of [TC017-alpoge-axiomas.md](TC017-alpoge-axiomas.md), **unchanged**: H1 (0.85), H2 (0.9), H3a (0.95), H3b (0.85), H3c (0.85), H4 (0.8), H5a (0.7), H5b (0.9), H5c (0.85), H7 (0.75), K3 and M. H6, K1 and K2 belong to the Mac mini and are already done (TC017-macmini-b).

In addition, without a numeric confidence: A1 of TC017-b gives the same as A1 of TC017.

## Rules

Those of TC017. Before launching, the free RAM of WSL and of Windows are checked (committed memory included: in TC017, with WSL full, Windows was left with about 3 GB of free virtual memory and sshd dropped connections for 9 min). If TC017-b crashes, it is repeated with another id (`TC017-c`) and another pre-registration. The predictions are not adjusted after seeing results. No file of a receipt is moved.

## What this does NOT show

The same as TC017. Also: that the original tool gave wrong results. It gave the same ones, only in a time that grows with n²; what is fixed is the time.
