Translation of [prereg/G2-guardian-listas-ajenas-y-corridas-repetidas.md](../G2-guardian-listas-ajenas-y-corridas-repetidas.md), registered on 2026-11-25. Translated with AI assistance after registration; the Spanish original is the registered document and prevails.

# Change G2 · Guard: hash lists from other repos (check 1) and failed runs with a declared repeat (check 2)

Registered on 2026-11-25, before changing `verificar.py` and before running the traps.
Readable version: [`features/07-integridad.feature`](../../features/07-integridad.feature), `@G2` scenarios.

AI use: this pre-registration, the guard change and the traps are written by an AI assistant (Claude Code on Cristian's Mac, Opus 5.5) at the request of Cristian Guerra.
Cristian approved the proposal on Nov 25 with «adelante inicia con eso» ("go ahead, start with that").

## Why a guard is changed after seeing it fail

At `0641e27`, three checks of `verificar.py` fail, and **none of the failures comes from an altered result**:

1. **Check 1, 21 problems.** There are hash lists **from another repo** that were copied as evidence:
   - `experiments/TC013/tamnd/parts.sha256` and `release.sha256`, from `tamnd/riemann-lean`. They name the 14 parts, the `.tar.gz` and `remark.pdf`, which are never kept here: they weigh 239 MB and belong to Alpöge.
   - `experiments/TC018/entradas-alpoge/tamnd-54f24d40-files.sha256` names `lean/lakefile.toml` and others. The guard also looks for them at the root, so it compares them with **our** `lean/` folder (a name clash) instead of with the copies in `entradas-alpoge/`.
2. **Check 2, 1 problem.** `evidence/TC018/TC018.run.json` has `resultados_faltantes`: the run crashed because of an error in the summary script (FINDINGS F10) and was repeated as `TC018-b`, which passed.
3. **Check 3.** The Merkle root has not been regenerated since TC013.

Changing a guard after seeing it fail is exactly what the method asks not to do in secret. That is why there is this pre-registration, traps that must keep failing, and an entry in FINDINGS.md, as in G1.

## The new rule

### Check 1: lists from other repos
- A **register** in `experiments/G2/listas-ajenas.tsv` declares each list that comes from another repo, with three columns: the path of the list, its origin (repo and commit) and the prefixes to strip from the paths.
- For a registered list, each file is looked for **only next to the list**: first with its path as is, and then stripping each declared prefix, in order. Never at the repo root.
  - If it is there and matches: OK.
  - If it is there and **does not match: FALLA**, as before.
  - If it is not there: **warning** («archivo del otro repo, no se guarda aquí», "file from the other repo, not kept here").
- A list that is not in the register is checked as before: a file that is missing or does not match gives FALLA.
- The register is inside the data (`experiments/`), so it is in the Merkle manifest: if someone changes it, check 3 flags it.

### Check 2: failed runs with a declared repeat
- A **register** in `experiments/G2/corridas-repetidas.tsv` declares, with its reason, each failed receipt that has a repeat.
- A receipt with `resultados_faltantes` or `codigo_salida` ≠ 0 that is in the register gives a **warning**, but only if two conditions hold:
  1. its repeat exists, ended with `codigo_salida` 0 and has no `resultados_faltantes`;
  2. its own files (outputs, inputs and results) still match. **Any other difference still gives FALLA.**
- A failed receipt that is not in the register still gives FALLA, as before.
- `codigo_salida` ≠ 0 was not checked before, and this change does not add it: it is only noted in the register. The only failure that is lowered to a warning today is `resultados_faltantes`.

The fingerprint formula does not change. Warnings do not enter it.

## Contents of the registers

| `listas-ajenas.tsv` | origin | prefixes |
|---|---|---|
| `experiments/TC013/tamnd/parts.sha256` | `tamnd/riemann-lean@54f24d40` | — |
| `experiments/TC013/tamnd/release.sha256` | `tamnd/riemann-lean@54f24d40` | — |
| `experiments/TC018/entradas-alpoge/tamnd-54f24d40-files.sha256` | `tamnd/riemann-lean@54f24d40` | `lean/src/`, `lean/` |

| `corridas-repetidas.tsv` | repeat | reason |
|---|---|---|
| `evidence/TC018/TC018.run.json` | `evidence/TC018-b/TC018-b.run.json` | FINDINGS F10: `resumen.py` crashed and the Lean and FLINT steps gave the same result |

## Cases (on copies of the commit with git, never on the repo)

| Case | Trap | Check 1 | Check 2 | Check 3 | exit |
|---|---|---|---|---|---|
| C0 | none (control) | OK, with 16 warnings for lists from other repos (14 parts, the `.tar.gz` and `remark.pdf`). The 5 TC018 files match | OK, with 1 repeated-run warning | OK | 0 |
| T1 | a bit is flipped in `experiments/TC018/entradas-alpoge/lakefile.toml` | **FALLA**: 1 different | OK | **FALLA** | 1 |
| T2 | the `parts.sha256` line is removed from the register | **FALLA**: 14 «falta» ("missing") | OK | **FALLA** | 1 |
| T3 | the TC018 line is removed from the register | OK | **FALLA**: `resultados_faltantes` | **FALLA** | 1 |
| T4 | `evidence/TC018-b/TC018-b.run.json` is deleted | OK | **FALLA**: the repeat does not exist | **FALLA** | 1 |
| T5 | a bit is flipped in `evidence/TC018/TC018.out` (output of the failed run) | OK | **FALLA**: different output, even though it is registered | **FALLA** | 1 |
| T6 | `experiments/G2/trampa.sha256` is added, unregistered, with a file that does not exist | **FALLA**: 1 «falta» | OK | **FALLA** | 1 |

Traps T1 to T6 are the point of the case: the change must not make the guard blind.

## Declarations

- To fix these predictions, the receipts of TC018, TC018-b and TC023 and the current output of check 1 were read.
  - The TC018 receipts do **not** cite the files in `entradas-alpoge/`: they cite `lean-alpoge/…`, which is outside the data.
  - The 5 files in `entradas-alpoge/` match tamnd's list, according to the TC018 report. That has not been checked with the new guard.
- The Merkle root is regenerated in the same commit as the guard change, as in G1. It is regenerated again when the branches in progress are merged (the translation of the note, the traceability and TC022-a), and this is declared in their commit.
- No existing receipt, result or evidence file is changed.
