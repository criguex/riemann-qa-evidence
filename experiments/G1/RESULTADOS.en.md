Spanish original: [RESULTADOS.md](RESULTADOS.md). Translated with AI assistance; if they differ, the Spanish original prevails.

# G1 · Receipt guard: what is not versioned by design and scripts with their version in git · Results

Pre-registration: [prereg/G1-guardian-recibos.md](../../prereg/G1-guardian-recibos.md), commit `e30d5ac`, pushed to GitHub before running. The change to `verificar.py` and the trap script go in the same commit.

The run is from 2026-11-25, done by an AI assistant (Claude) at Cristian Guerra's request:
- Tool: `tools/evidencia.py`. Receipt: `evidence/G1/G1.run.json`, with `cambios_sin_commit: false`, exit code 0 and 18.44 s.
- Environment: Python 3.13.18, git 2.43.0, Linux x86_64.

## Why it exists

Check 2 of `verificar.py` had been giving FALLA since `22b7758`: 46 problems at `06c347c`. Of those:
- 42 were files that by design do not go in git.
- 4 were the TC009 receipts whose script changed after running (F2).

Cristian chose option A in the two pending decisions («A in both, go ahead», Nov 25). The pre-registration explains the new rule and why a guard is changed after seeing it fail.

## Declarations

- **Smoke test before the pre-registration**, already declared there: on the real repo, check 2 gave OK with 42 + 4 new warnings, the same with Python 3.13.18 and 3.9.25. That is why C0 is a control, not a blind prediction.
- Before the registered run, `verificar.py` was run once more on the real repo, after regenerating the manifest, to check that the commit was consistent: 6 of 6 OK, fingerprint `5424-4949-1CE5`.
- No existing receipt, result or evidence file was changed.

## Cases

Each case was compared field by field with the pre-registration: exit code, status of the 6 checks, number of problems, lines naming each file, and warnings by type.

| Case | Copy | Trap | What was observed | Verdict |
|---|---|---|---|---|
| C0 | with git | none | Exit 0; 6 of 6 OK. Check 2: 0 problems; warnings: 42 not versioned, 4 in git, 2 code outside the data, 11 uncommitted, 8 outside the repo | Responds, as predicted |
| C1 | without git | none | Exit 1; only check 2 fails. 4 problems: TC009-a to d, «could not look up in git the version that ran» | Matches |
| M1 | with git | 1 bit in `evidence/TC006/tc006.json` | Exit 1; checks 2 and 3 fail. 3 problems: TC006, TC008 and TC008-M1 | **KILLED**, as predicted |
| M2 | with git | 1 bit in `evidence/TC009/primos_1024.txt` | Exit 1; checks 2 and 3 fail. 2 problems: TC009-a and TC009-c. Git had the version that TC009-c read, but `evidence/` is not looked up | **KILLED**, as predicted |
| M3 | without git | 1 bit in `experiments/TC010/tc010.py` | Exit 1; checks 2 and 3 fail. 6 problems: the 4 from C1 plus TC010-b and TC010-c | **KILLED**, as predicted |
| M4 | with git | the same bit | Exit 1; only check 3 fails. Check 2 OK, with 6 versions found in git | **SURVIVED in check 2**, by design, as predicted; **KILLED overall** by the Merkle manifest |
| M5 | with git | the `datos/` rule is deleted from `experiments/TC003D/.gitignore` | Exit 1; checks 2 and 3 fail. 3 problems «missing experiments/TC003D/datos/zeros6.gz»; 39 not versioned | **KILLED**, as predicted |
| M6 | with git | `!zeros6.gz` is added to `evidence/TC003/.gitignore` | Exit 1; checks 2 and 3 fail. Error: `evidence/TC003/.gitignore:3: verificar.py no sabe leer esta regla de .gitignore: '!zeros6.gz'` | **KILLED**, as predicted |
| M7 | with git | `experiments/TC010/tc010.py` is deleted | Exit 1; checks 2 and 3 fail. 2 problems «missing experiments/TC010/tc010.py», even though git has it | **KILLED**, as predicted |

**9 of 9 cases match what was registered.** Checks 1, 4, 5 and 6 gave OK in all of them.

## Controls

| | Control | Result | |
|---|---|---|---|
| C0 | Baseline with git | 6 of 6 OK | Responds |
| C2 | Real tree untouched | Merkle root `70c11d61…aa9c89`, the same before and after | Responds |
| C3 | The `.gitignore` reader against `git check-ignore -q --no-index` | 324 paths (17 ignored according to git), 0 differences | Responds |

## Fingerprints

- C0: `5424-4949-1CE5`, the same that `verificar.py` gave on the real repo at `e30d5ac`.
- Those of the other cases are in `evidence/G1/G1.json`; each one is different because the data or the result of some check changes.

## What this shows and what it does NOT show

- **Shows:** with the new rule, check 2 gives OK on the repo with history. What is not versioned by design stays as a warning with its SHA-256, and the 4 versions of TC009 were found in git. Check 2 still gives FALLA in these cases:
  - a change in `evidence/` (M1, M2);
  - a versioned file that is missing (M7);
  - a `.gitignore` rule that was removed (M5) or that it cannot read (M6);
  - a script whose version cannot be checked because there is no git (C1, M3).
- **The cost of option A, in plain sight (M4):** if a script changes and git has the version that ran, check 2 leaves it as a warning. Even so, the full `verificar.py` gives FALLA, because the Merkle manifest sees the change.
- **Does NOT show:**
  - That the guard catches any change: it tests these 7.
  - That what is not versioned can be checked on another machine: the receipt keeps its SHA-256 and nothing more.
  - That it works without git. In a ZIP downloaded from GitHub, the 4 TC009 receipts give FALLA (C1).
