Spanish original: [RESULTADOS.md](RESULTADOS.md). Translated with AI assistance; if they differ, the Spanish original prevails.

# Change G2 · Results

Pre-registration: [prereg/G2-guardian-listas-ajenas-y-corridas-repetidas.md](../../prereg/G2-guardian-listas-ajenas-y-corridas-repetidas.md), commit `ad35332`.
Readable version: [`features/en/07-integridad.feature`](../../features/en/07-integridad.feature), scenarios `@G2`.

- **When and where:** on 2026-11-25, on Cristian's MacBook, with Python 3.15.2.
- **Who:** an AI assistant (Claude Code, Opus 5.5), at the request of Cristian Guerra, who approved the change with «go ahead, start with that».
- **Receipt that counts:** `evidence/G2-c/G2-c.run.json` (repo at `ba04654`, `cambios_sin_commit: false`, exit 0).

## Three runs; the third (G2-c) counts

| Run | Commit | What happened |
|---|---|---|
| G2 (`evidence/G2/`) | `4638c69` | **It crashed at T5.** `evidence/TC018/TC018.out` is empty and there is no bit to flip (`IndexError`). Also, **C0 did not match**: Merkle gave FALLA on the clean copy. The manifest included the F1 and F2 downloads, which are in `.gitignore` and so do not exist in a copy of the commit. `tools/merkle.py` walks the folders and does not read `.gitignore` |
| G2-b (`evidence/G2-b/`) | `ef4719b` | Fixes, declared: the external sources moved out of `experiments/` to `fuentes-externas/`, also in `.gitignore` and outside the Merkle data (`96dba4a`), and T5 changed to **adding a byte** to that empty output. **The 7 traps matched**, but control C2 gave false: `PROPIO` was fixed to `evidence/G2/`, so it counted the files its own run was writing in `evidence/G2-b/` |
| **G2-c** (`evidence/G2-c/`) | `ba04654` | `PROPIO` is taken from the `--json` folder. **7 of 7 traps match and C2 is true.** Exit 0 |

G2 and G2-b stay in the repo as they came out, registered in `experiments/G2/corridas-repetidas.tsv`: the mechanism added here is used on itself.
So that the G2-b and G2-c copies would not see them as uncommitted, both folders were set aside while the repeat ran and then **went back to the same path**, without changing any file.

## G2-c verdicts

| Case | Trap | exit | Check 1 | Check 2 | Check 3 | Matches? |
|---|---|---|---|---|---|---|
| C0 | none | 0 | OK (16 third-party list warnings) | OK (1 repeated-run warning) | OK | yes |
| T1 | one bit in `entradas-alpoge/lakefile.toml` | 1 | **FALLA** | OK | **FALLA** | yes |
| T2 | remove `parts.sha256` from the register | 1 | **FALLA** (14 «missing») | OK | **FALLA** | yes |
| T3 | remove TC018 from the run register | 1 | OK | **FALLA** | **FALLA** | yes |
| T4 | delete the TC018-b receipt | 1 | OK | **FALLA** | **FALLA** | yes |
| T5 | one byte in TC018's empty output | 1 | OK | **FALLA** | **FALLA** | yes |
| T6 | a new unregistered list | 1 | **FALLA** | OK | **FALLA** | yes |
| C2 | the Merkle root of the real tree, before and after | | | | | same |

In all cases, checks 4 to 6 gave OK.

## State of the guard after the change

`python3 -I verificar.py` on the branch gives **6 of 6 OK**. The warnings G2 adds:
- 16 files from third-party lists (the 14 parts, the `.tar.gz` and `remark.pdf`), which are never stored here.
- 3 failed runs with their declared repeat (TC018 → TC018-b; G2 and G2-b → G2-c). Only TC018 and G2 have `resultados_faltantes`.

The 5 files that TC018 copied into `entradas-alpoge/` **are now compared** with tamnd's list, and they match. Before, they were compared by mistake with our `lean/` folder.

## What this does NOT show

- That tamnd's lists are correct: only that what we copied matches them.
- Anything about the repeated runs themselves: the warning only says that there is a finished, declared repeat, and its results are in its own `RESULTADOS.md`.
- That `tools/merkle.py` now respects `.gitignore`: **it does not**. To keep it from happening again, everything that is not versioned stays outside `evidence/`, `experiments/`, `prereg/` and `plan-externo/` (F14).
