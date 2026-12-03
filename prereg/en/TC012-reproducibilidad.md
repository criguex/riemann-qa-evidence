Translation of [prereg/TC012-reproducibilidad.md](../TC012-reproducibilidad.md), registered on 2026-11-25. Translated with AI assistance after registration; the Spanish original is the registered document and prevails.

# Test TC012 · Reproducibility: the same fingerprint on another interpreter and on GitHub Actions

Registered on 2026-11-25, before writing `verificar.py` and the test script, and before running either.

AI use: this pre-registration and the code are written by an AI assistant (Claude, cloud session) at the request of Cristian Guerra.

## What is checked

Case TC-012 of the external plan, with the DEF-13 correction from [REVISION.md](../../plan-externo/v1.0/REVISION.md): the plan asks for an "identical binary digest" on x86_64, ARM64 and macOS, with `-march=native`. Binaries for different architectures are never identical. What must be identical is a **fingerprint of the canonical outputs**: what `verificar.py` computes from the data. Lesson from the `scientific-qa-evidence` repo: the fingerprint was fragile because it depended on the README; here the data version comes only from the data folders.

## The fingerprint (design fixed before writing `verificar.py`)

- Data version = first 12 hex of the Merkle root **recomputed live** over `evidence/`, `experiments/`, `prereg/` and `plan-externo/` (not the published one). Editing README, PLAN, `docs/`, the CI or `TRAZABILIDAD.md` does not change it.
- Fingerprint = SHA-256 of `versión | id=OK|FALLA:valor | …` (one term per check, in fixed order), first 12 hex in uppercase as `XXXX-XXXX-XXXX`. `valor` is a canonical string of the result (e.g. `19344`), never times or paths.
- Not included: Python version, operating system, date, repo path.

## What is compared

Same code and same data: a fixed commit is exported (`git archive`) to a temporary directory and `python verificar.py` is run there with each interpreter and environment. That way the runs do not contaminate each other with the evidence files being added.

## Fixed inputs

- Exported commit: the one the script prints at the start (it stays in the receipt and in `TC012.json`).
- Interpreters: `/home/user/venv-rh/bin/python` (3.13.18); `/usr/bin/python3.12`; Python 3.9 downloaded with `uv` into its own folder if it can be obtained for free (if not, this is declared and the cross-version test stays with two).
- Environments: base; `TZ=Asia/Tokyo LC_ALL=C`; `PYTHONHASHSEED=0`, `1` and `random` (twice); path with spaces and an accent (`/tmp/…/carpeta con ñ/`).
- System: Linux x86_64 container, shared with other agents. macOS, Windows and ARM64 are **not** tested here (they are left for the author's machines).

## Hypotheses

| | Registered prediction | Verdict rule |
|---|---|---|
| **H1** · across versions | The fingerprints with Python 3.13, 3.12 and 3.9 (if obtained) are identical, and the checks give OK | REPRODUCIBLE if all fingerprints are equal and exit 0; if not, DIVERGE and which one differs and in which check is published |
| **H2** · across environments | The fingerprints under different time zone, locale, hash seed and path are identical to the base | Same as H1. Medium confidence for `LC_ALL=C` with an accented path |
| **H3** · GitHub Actions | On `ubuntu-latest`, with Python 3.9, 3.12 and 3.13, the fingerprint is the same as the local one for the same commit | **Cannot be checked here** (no `git push`). The orchestrator checks it later. Risks I see: version of `actions/*`, availability of Python 3.9 on the runner, line endings (on Linux there are none), a receipt that cites an unversioned file |

## Controls (must respond)

| | Control | Must respond |
|---|---|---|
| C1 | Sensitivity: in a copy, a bit flipped in `evidence/C/M3.json` | The fingerprint **changes** and the receipt check gives FALLA (FAIL) |
| C2 | Insensitivity: in a copy, only the modification date of all files changes | The fingerprint does **not** change |
| C3 | The comparator: two different fingerprints give DIVERGE, two equal ones give REPRODUCIBLE | responds to both |
| C4 | The interpreters are really different | different `sys.version` per interpreter, recorded |

## Mutants of the verifier (exported copy, one change each)

| Mutant | What is done to `verificar.py` | Prediction | What catches it |
|---|---|---|---|
| M1 | The fingerprint includes `platform.python_version()` | **KILLED** | comparison across interpreters (H1) |
| M2 | The fingerprint includes the time (`time.time_ns()`) | **KILLED** | two runs in a row with the same interpreter do not match |
| M3 | The fingerprint text is built by iterating a `set` of strings, unsorted | **KILLED only if `PYTHONHASHSEED` varies**; with a fixed seed it would survive | seeds 0, 1, random (H2) |
| M4 | The fingerprint includes the absolute repo path | **KILLED** | different path (H2) |
| M5 | The fingerprint includes `platform.system()` | **SURVIVED** here: all runs are Linux. It is a declared blind spot, not a bug; only macOS or Windows would see it (and neither would a CI with only ubuntu) | nobody in this environment |

## What is done with the result

- The fingerprint of each run, the exported commit and the verdict per hypothesis are published. The predictions are not changed.
- If H1 or H2 diverge, the divergence is published and a new test is registered that explains the cause; `verificar.py` is not fixed so that it "comes out the same" without understanding why.
- The workflow `.github/workflows/verificar.yml` only uses `ubuntu-latest`: the repo is private, macOS minutes cost 10 times more and Cristian asked not to spend money. It is kept as an input and the H3 prediction is left as is.

## Evidence kept

`evidence/TC012/`: receipt from `tools/evidencia.py`, and `TC012.json` with fingerprint, data version, interpreter and environment of each run.

## What this does NOT show

- Same fingerprint is not same binary (DEF-13): nothing compiled is compared.
- It says nothing about ARM64, macOS or Windows, or about the CI until it is seen.
- It says nothing about the Riemann hypothesis.

## Seen before registering (declared)

- That `/usr/bin/python3.12` and `uv` exist in the container (`which`). No verifier has been run yet.
- That the sibling repo `scientific-qa-evidence` uses `actions/checkout@v7` and a matrix with macOS and Windows; that is not copied here because of cost.
