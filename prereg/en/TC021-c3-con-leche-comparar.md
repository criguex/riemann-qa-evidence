Translation of [prereg/TC021-c3-con-leche-comparar.md](../TC021-c3-con-leche-comparar.md), registered on 2026-12-03. Translated with AI assistance at registration time; the Spanish original is the registered document and prevails.

# TC021-c3 (TC019-c) · con-leche compares the statement with `Main`, with more room on C:

Registered on 2026-12-03 (UTC), **after** TC021-c2 and **before** running TC021-c3. It complements [TC021-c](TC021-c-con-leche.md) and [TC021-c2](TC021-c2-con-leche-un-proceso.md), which are not edited.

AI use: written and run by an AI assistant (Claude Code, Opus 5.5, on Cristian's MacBook, over ssh to war). **This is not an independent reproduction.**

## What happened in TC021-c2

- X2 answered: con-leche accepted the 5 theorems of `Main` and everything they use (1,468,414 declarations, exit 0). The K0 and K1 controls answered as predicted.
- **CMP was braked at 72%** (declaration 1,933,071, at 1,647 s): the disk brake saw 7.97 GB free on C:. WSL's swap, which grows on C:, had gone past 13 GB. CM1 was braked after 5 s for the same reason. Neither is a refusal.
- Afterwards, with Cristian's agreement, the partial TC021 export (23 GB, inside WSL) and the dumps of the TC021-c crash (2.6 GB) were deleted, and Ubuntu's virtual disk was compacted: **C: went from 30.7 to 52.2 GB free**. WSL was left off, so its swap starts empty.

## What changes

- Only the missing steps run: `entorno`, `al_dia`, K1 (as a control that con-leche responds in this run), `generar`, **CMP**, **CM1**, `limpiar` and `resumen`. C0, K0 and X2 are not repeated.
- `experiments/TC021-c/correr_c.sh`: a copy of `correr_b.sh` without C0, K0 or X2; the other steps are the same and with the same brake (`freno_c.py`: disk under 8 GB free, free swap under 2 GB for 30 min, or a log that does not grow for 60 min). `resumen_c.py`: a copy of `resumen_b.py` that only looks at K1, CMP and CM1 and writes `TC021-c3.json`. `lanzar_war_c.sh`: id `TC021-c3`, task `AlpogeTC021c3`.
- With about 52 GB free on C: and the brake at 8 GB, WSL's swap can grow by about 44 GB (its maximum is 64). In TC021-c2, CMP reached 72% with 13 GB of swap.
- Same deadline: everything ends before Friday 2026-12-04 at 23:00 Colombia time.

## Predictions

Those of TC021-c, **unchanged**:

| Id | What | Prediction | Confidence |
|---|---|---|---|
| K1 | Good module and kernel-skipping trap | 0 and 1 | 0.85 |
| CMP | `con-leche --olean --compare … -- Supplements.QA.Desafio Main` | Exit 0 | 0.55 |
| CM1 | The M1 mutant (`1 / 2` → `1 / 3` in `RiemannZetaZerosOnLine`) against `Main` | Exit 1 (refused) | 0.85 |
| R | Memory and disk | No brake condition stops CMP | 0.6 |

**Reading:** as in TC021-c. An exit 1 in CMP would be the most important possible result: it is published before anything else, with the message, after checking that it is not a limit of the tool. CM1 only counts as a control if CMP reaches an answer. A 75 is INFRA, not a refusal.

## Already seen before registering

Everything from TC021-c and TC021-c2, including CMP up to 72% without any refusal (`evidence/TC021-c2/cmp_desafio.tsv.gz`): con-leche checks in dependency order and reports nothing before finishing or finding an error, so 72% without an error does not decide the result.
