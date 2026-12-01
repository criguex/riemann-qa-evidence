Translation of [prereg/G1-guardian-recibos.md](../G1-guardian-recibos.md), registered on 2026-11-25. Translated with AI assistance after registration; the Spanish original is the registered document and prevails.

# Change G1 · Receipt guard (check 2 of `verificar.py`): what is not versioned by design, and scripts whose version is in git

Registered on 2026-11-25, before running the traps below.

AI use: this pre-registration, the guard change and the trap script are written by an AI assistant (Claude, cloud session) at the request of Cristian Guerra. The predictions come from the assistant's reasoning and from reading the receipts; that is why they are put to the test.

## Why a guard is changed after seeing it fail

Since commit `22b7758`, check 2 of `verificar.py` gives FALLA (FAIL) locally and in CI. At `06c347c` there were 46 problems:

- **42** are files that are not in git by design: the Rust binaries under `target/`, Odlyzko's `zeros6.gz` table (14 MB), and the large caches and outputs of FLINT and of our own engine. The receipt keeps their SHA-256, but on another machine they do not exist.
- **4** are the receipts `TC009-a` to `TC009-d`: their script, `experiments/TC009/tc009.py`, changed after running (finding F2 in [FINDINGS.md](../../FINDINGS.md)).

The orchestrator did not change the guard on its own: it proposed options on Nov 25 (07:24 and 07:31 UTC), and Cristian answered «A en las dos, dale» ("A on both, go ahead"). That fixes:

1. **CI:** only the Python 3.9 job runs on `ubuntu-24.04`. It is not part of this pre-registration; it goes in `.github/workflows/verificar.yml`.
2. **Guard, option A:** what is not versioned by design gives a warning, and every versioned file still gives FALLA, with traps that prove it. For TC009, also option A: look in git for the exact version that ran; if it is not found, it is still FALLA.

Changing a guard after seeing it fail is exactly what the method asks not to do in secret. That is why there is this pre-registration, traps that must fail, and an entry in FINDINGS.md.

## The new rule

For each file that a receipt cites (outputs, inputs and results) and that is missing or does not match its SHA-256:

1. **Outside the data** (does not start with `evidence/`, `experiments/`, `prereg/` or `plan-externo/`): warning. This rule already existed and does not change.
2. **Left out of git by a `.gitignore` that is inside the data:** warning, with the rule (file:line) and the receipt's SHA-256. Those `.gitignore` files are in the Merkle manifest, so changing them shows up in check 3. The rule reader accepts only the subset the repo uses (name or wildcard, trailing slash, leading slash). A rule it does not understand, such as a `!` negation, `**` or a slash in the middle, gives FALLA.
3. **An input that exists but changed, outside `evidence/`** (scripts in `experiments/`, `prereg/` or `plan-externo/`): the file is looked up with `git cat-file` in the commit the receipt stores (`repo.commit`). If it has the same SHA-256, it gives a warning: «la versión que corrió está en git» ("the version that ran is in git"). If there is no git, the history is missing or it does not match, it gives FALLA.
4. **Everything else gives FALLA**, as before. In particular: a versioned file that is missing (even if git has it), any change in `evidence/`, and any different output or result.

The fingerprint formula does not change: it still uses OK or FALLA and the same «valor» ("value") of check 2. Warnings do not enter the fingerprint.

## Declarations

- **The guard code was written before this pre-registration**, and it was run once as a smoke test on the real repo (`06c347c` plus the uncommitted changes), with Python 3.13.18 and 3.9.25:
  - Check 2 gave OK, with 67 warnings: 42 not versioned by design, 4 versions found in git (TC009-a to TC009-d), 2 of «código fuera de los datos» ("code outside the data") (the receipts of TC011-datos and TC012 cite `verificar.py`, which just changed), 11 receipts with uncommitted changes and 8 files outside the repo.
  - Before adding `experiments/G1/`, the fingerprint was `06F0-23CF-368B`. With the new script and no new manifest, it was `03E2-5754-D37C` on both Python versions.
  - So baseline C0 **is not a blind prediction: it is a control**. Traps C1 and M1 to M7 were not run before this pre-registration.
- To fix the predictions, the receipts were read (which files each one cites) and git was checked (whether the version of each input is in the commit of its receipt):
  - `TC010-b` and `TC010-c` cite `experiments/TC010/tc010.py`, and git has it unchanged in `971d684` and `6b6b580`.
  - `evidence/TC009/primos_1024.txt` is unchanged in `c6bd29c`, the TC009-c commit.
  - `evidence/TC006/tc006.json` is cited by TC006, TC008 and TC008-M1.
  - `experiments/TC003D/datos/zeros6.gz` is cited by TC003D-M6, TC003D-M7 and TC003D-real.
  - None of the trap files is in a `SHA256SUMS` or `.sha256` list.
- No existing receipt, result or evidence file is changed. The Merkle manifest is regenerated in the same commit as this pre-registration, to include it together with the script.

## Copies

The traps are applied to copies of the run's commit, never to the repo:

- **With git:** `git worktree add --detach`, which sees the history. This is what CI sees with `fetch-depth: 0`.
- **Without git:** `git archive` of the same commit, without `.git`, like a ZIP downloaded from GitHub.

Neither copy has the ignored files, the same as in CI.

## Cases

| Case | Copy | Trap | Check 2 | Full `verificar.py` |
|---|---|---|---|---|
| C0 | with git | none (control) | OK, 0 problems. Warnings: 42 not versioned, 4 in git, 2 code outside the data, 11 uncommitted, 8 outside the repo | exit 0; all 6 checks OK |
| C1 | without git | none | FALLA, 4 problems: receipts TC009-a to d with `experiments/TC009/tc009.py`, «no se pudo buscar en git» ("could not search in git"). Warnings as in C0, with 0 in git | exit 1; only check 2 fails |
| M1 | with git | 1 bit flipped in `evidence/TC006/tc006.json` | FALLA, 3 problems that name it (TC006 as result; TC008 and TC008-M1 as input) | exit 1; checks 2 and 3 (Merkle) fail |
| M2 | with git | 1 bit flipped in `evidence/TC009/primos_1024.txt`. Git has the version TC009-c read, but it is evidence | FALLA, 2 problems (TC009-a as result, TC009-c as input): the git lookup does not apply to `evidence/` | exit 1; checks 2 and 3 fail |
| M3 | without git | 1 bit flipped in `experiments/TC010/tc010.py` | FALLA, 6 problems: the 4 from C1 plus TC010-b and TC010-c, all with «no se pudo buscar en git» | exit 1; checks 2 and 3 fail |
| M4 | with git | the same bit flipped | OK, 0 problems, 6 in git (4 from TC009 and 2 from TC010). **Survives by design** (option A): the version that ran is in git with the same SHA-256 | exit 1: check 3 (Merkle) catches it. Overall, KILLED |
| M5 | with git | the `datos/` rule is deleted from `experiments/TC003D/.gitignore` | FALLA, 3 problems «falta experiments/TC003D/datos/zeros6.gz» ("missing ...") (TC003D-M6, M7 and real); 39 not versioned | exit 1; checks 2 and 3 fail |
| M6 | with git | `!zeros6.gz` is added to `evidence/TC003/.gitignore` | FALLA by error: «no sabe leer esta regla de .gitignore» ("cannot read this .gitignore rule") | exit 1; checks 2 and 3 fail |
| M7 | with git | `experiments/TC010/tc010.py` is deleted | FALLA, 2 problems «falta experiments/TC010/tc010.py» (TC010-b and c), even though git has it: a versioned file that is missing is not looked up in git | exit 1; checks 2 and 3 fail |

In all cases, checks 1, 4, 5 and 6 give OK.

## Controls (if they do not respond, G1 is INVALID and is published as such)

| | Control | Must respond |
|---|---|---|
| C0 | Baseline with git (table above) | All 6 checks OK |
| C2 | Real tree untouched | The Merkle root of the real tree (without `evidence/G1/`) is the same before and after the traps |
| C3 | The `.gitignore` reader against git | For every data path a receipt cites, plus 8 test paths, `no_versionado()` says the same as `git check-ignore -q --no-index`: 0 differences |

## Verdict rule

- Each trap is **KILLED** if the predicted check gives FALLA and its problems name what was predicted. Otherwise it is **SURVIVED**. M4 is predicted SURVIVED in check 2 and KILLED overall.
- Each case is compared field by field with the table: exit code, status of the 6 checks, number of problems, lines that name each file, and warnings by type. A difference is published as a failed prediction. The code is not changed to make it match.
- If G1 fails at anything, the new guard is not adopted silently: it is published and the decision goes back to Cristian.

## What this does NOT show

- It does not prove that the guard catches any change: it tests the 7 in the table.
- What gives a warning because it is not versioned cannot be checked on another machine: the receipt keeps its SHA-256 and nothing else.
- Without git, for example in a ZIP downloaded from GitHub, the 4 TC009 receipts give FALLA. That is what option A chose.

## Evidence kept

`evidence/G1/`: the receipt from `tools/evidencia.py` (`G1.run.json`, `.out`, `.err`) and `G1.json`, with each case, what was predicted, what was observed and the differences, and controls C2 and C3.
