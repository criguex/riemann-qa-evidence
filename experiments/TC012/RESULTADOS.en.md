Spanish original: [RESULTADOS.md](RESULTADOS.md). Translated with AI assistance; if they differ, the Spanish original prevails.

# Test TC012 · Results

Pre-registration: [prereg/TC012-reproducibilidad.md](../../prereg/TC012-reproducibilidad.md), commit `ba7cc8d`, made before writing `verificar.py` and the script.
Run on 2026-11-25 in a Linux x86_64 container (`Linux-6.18.44-fc-v880-x86_64-with-glibc2.39`). An AI assistant (Claude) ran it at Cristian Guerra's request. Receipt: `evidence/TC012/TC012.run.json` (repo commit `e83723a`, `cambios_sin_commit: false`, 28.26 s). Outputs: `TC012.out`, `.err`, `.json`.

Plan correction being implemented: DEF-13 of [REVISION.md](../../plan-externo/v1.0/REVISION.md). No binary is compared: what is compared is the fingerprint that `verificar.py` computes from the data.

**Exported commit:** `e83723a8095f7dea4c81d99efc984d445d581d47`. **Data version:** `d78c9d0d26e7`. **Fingerprint:** `F6D7-A505-EE09`.

## Declarations

- **Smoke run before the registered run:** the script was run once on a copy, before the published Merkle manifest existed. It gave exit 1 in all runs (expected Merkle failure) and the same fingerprint `D60E-EE15-B6CD` in all nine, and showed the same pattern of mutants. It is not part of the results.
- **Python 3.9 was obtained for free after all:** `uv python install 3.9` downloaded CPython 3.9.25 to its own folder (not to `venv-rh`). Interpreters used: 3.13.18 (`venv-rh`), 3.12.3 (`/usr/bin/python3.12`) and 3.9.25 (uv). Each with a different `sys.version` string (control C4).
- **Hash seed:** except on the «seed» axis, all runs use `PYTHONHASHSEED=0` (fixed). The «seed» axis uses `1`, `random` and `random`.
- **Not checked here:** GitHub Actions (H3). There is no `git push` in this session.

## Hypotheses

| | Registered prediction | Observed | Verdict |
|---|---|---|---|
| H1 · across versions | Same fingerprint with Python 3.13, 3.12 and 3.9; checks OK | `F6D7-A505-EE09` in all three and in the repeat; 6 of 6 checks OK in each; exit 0 | **REPRODUCIBLE** |
| H2 · across environments | Same fingerprint with another time zone and locale, with different hash seeds and with a path containing spaces and «ñ» | `F6D7-A505-EE09` in the 9 runs (3 interpreters, repeat, `TZ=Asia/Tokyo LC_ALL=C`, seeds 1, random, random, path with spaces and «ñ») | **REPRODUCIBLE** |
| H3 · GitHub Actions | On `ubuntu-latest`, with Python 3.9, 3.12 and 3.13, same fingerprint as the local one for the same commit | not checkable here | **PENDING**: the orchestrator checks it after a push |

## Controls

| | What | Observed | Result |
|---|---|---|---|
| C1 | One bit flipped in `evidence/C/M3.json` of the copy | fingerprint `A496-C22A-7E4E` (changes), receipts FALLA, exit 1 | responds |
| C2 | Only the modification date of all files changes | same fingerprint `F6D7-A505-EE09` | responds |
| C3 | Comparator: equal and different | REPRODUCIBLE and DIVERGE | responds |
| C4 | Truly different interpreters | three different `sys.version` strings | responds |

All four responded: the test is **valid**.

## Mutants of the verifier

| Mutant | What was done | Prediction | Observed | Verdict |
|---|---|---|---|---|
| M1 | the fingerprint includes `platform.python_version()` | KILLED by the interpreter axis | KILLED; only the interpreter axis diverges (3 fingerprints) | matches |
| M2 | the fingerprint includes `time.time_ns()` | KILLED by the repeat | KILLED; the 9 runs give 9 different fingerprints | matches |
| M3 | the fingerprint is built by iterating an unsorted `set` | KILLED **only** if `PYTHONHASHSEED` varies; with a fixed seed it would survive | KILLED; the seed **and interpreter** axes diverge | the verdict matches; the «with a fixed seed it would survive» part **failed**: with fixed seed 0, Python 3.9 gave a different fingerprint from 3.12 and 3.13 |
| M4 | the fingerprint includes the absolute path | KILLED by the path axis | KILLED; only the path axis diverges | matches |
| M5 | the fingerprint includes `platform.system()` | SURVIVED (everything is Linux) | SURVIVED; a single fingerprint in the 9 runs | matches; **declared blind spot** |

**WAR score:** 4 of 5 mutants killed; the survivor (M5) is the one that was predicted.

## Unpredicted observations (recorded without interpretation)

- **M3:** with the hash seed fixed (`PYTHONHASHSEED=0`), the iteration order of the `set` matched between 3.12 and 3.13 and was different in 3.9. The cause **was not investigated** (**unconfirmed**; one hypothesis is that the string hash function changed between versions). What can be seen: a guard that only varied the seed, without varying the interpreter, would have let through a different error from the one intended.
- **M2:** the time does not diverge only with the repeat, but on every axis; with such a strong mutant, any comparison between two runs kills it.
- **M5, the survivor:** a fingerprint that depends on the operating system is not seen with all-Linux runs. CI with only `ubuntu-latest` would not see it either. Closing this blind spot needs the author's macOS and Windows machines; the sibling repo `scientific-qa-evidence` runs them in CI, here it is not done because of cost (macOS costs 10 times the Linux minutes in private repos; source: Cristian's indication in this session; exact price **unconfirmed**).

## What this shows and what it does NOT show

- **Shows:** `verificar.py` gives the same fingerprint `F6D7-A505-EE09` with Python 3.13.18, 3.12.3 and 3.9.25, with another time zone and locale, with four hash seeds and from a path with spaces and «ñ»; and that comparison does detect a fingerprint that depends on the interpreter, the time, the path or the order of a `set`.
- **Does NOT show:**
  - Anything about the Riemann hypothesis.
  - That two binaries are identical (DEF-13): nothing was compiled.
  - Anything about ARM64, macOS or Windows: only Linux x86_64 was run. M5 shows that this would be invisible here.
  - Anything about GitHub Actions until the orchestrator sees the CI (H3). Risks I see: version of `actions/*` (`checkout@v4`, `setup-python@v5`, `upload-artifact@v4`, `download-artifact@v4` were used; it could not be checked that they are still current), availability of Python 3.9 on the runner, a receipt that cites an unversioned file.
  - The fingerprint changes every time the data change (for example when `evidence/TC012/` or other agents' results are added): this fingerprint is the one for commit `e83723a`, not for the latest.

## Orchestrator update (Nov 25, 2026): H3 on GitHub Actions

Added by the orchestrator (an AI assistant) after reading the CI logs; the agent could not see them. What is above was not changed.

| Commit | Python on GitHub (Ubuntu 26.04) | Fingerprint | Local fingerprint at the same commit |
|---|---|---|---|
| `22b7758` (run 45567936811) | 3.12.16 and 3.13.18 | `7D27-9C54-858D` in both | `7D27-9C54-858D` (Python 3.13.18) |
| `a0a3c33` (run 45568677581) | 3.12.16 | `F99C-596A-A54D` | `F99C-596A-A54D` |
| `a4613b1` (run 45569665502) | 3.12.16 | `6A8C-618B-287F` | `6A8C-618B-287F` |

- **Python 3.9 did not run, because of infrastructure:** `actions/setup-python@v5` does not have 3.9 for Ubuntu 26.04, which is `ubuntu-latest` since November 2026. It is an INFRA_ERROR, not a verdict. The `misma-huella` job was skipped because it depends on all three.
- **The 3.12 and 3.13 jobs end with code 1:** `verificar.py` marks FALLA in its check 2 (see FINDINGS.md). The fingerprint is printed anyway, and it is the one compared here.
- **H3 verdict: partial.** In the commits reviewed, the versions that ran gave the same fingerprint on GitHub as in this container. Python 3.9 on GitHub is missing. That CI fix is pending a decision.

## Orchestrator update 2 (Nov 25, 2026): H3 with all three versions

Added after Cristian chose option A in the two pending decisions. What is above was not changed.

| Commit | Python on GitHub | Fingerprint | Local fingerprint at the same commit |
|---|---|---|---|
| `e6a5acd` (runs 45620634639 and 45620643854) | 3.9.25 on `ubuntu-24.04`; 3.12.16 and 3.13.18 on `ubuntu-latest` (Ubuntu 26.04) | `E746-4B52-7128` in all three, in both runs | `E746-4B52-7128` (Python 3.13.18) |

- **Deviation from the pre-registration, declared:** H3 said «on `ubuntu-latest`». Python 3.9 runs on `ubuntu-24.04` because `ubuntu-latest` no longer ships it (Cristian's decision). The other two versions stay on `ubuntu-latest`.
- **All three jobs end with code 0:** check 2 stopped failing with the [G1](../G1/RESULTADOS.en.md) change. The `misma-huella` job ran and passed: a single fingerprint across the three versions.
- **H3 verdict: REPRODUCIBLE**, with the deviation above. M5's blind spot remains: everything is Linux.
