Translation of [prereg/TC011-datos-integridad.md](../TC011-datos-integridad.md), registered on 2026-11-25. Translated with AI assistance after registration; the Spanish original is the registered document and prevails.

# Test TC011-datos · Integrity of the evidence: SHA-256 manifest and Merkle root

Registered on 2026-11-25, before writing `tools/merkle.py`, `verificar.py` and the mutant script, and before running any of them.

AI use: this pre-registration, the predictions and the code are written by an AI assistant (Claude, cloud session) at the request of Cristian Guerra. The predictions come from the assistant's reasoning, not from a run; that is why they are put to the test.

## What is checked

The "data" part of case TC-011 of the external plan, with the DEF-15 correction from [REVISION.md](../../plan-externo/v1.0/REVISION.md): the plan asks to change 1 byte of an `.olean` and for nanoda to fail, but the byte change is caught by the **SHA-256 manifest**, not by the Lean checker. Here only that guard is tested, on the repo's data. The Lean part (false axiom, `#print axioms`) is done by another agent in `TC011-lean`.

Guards under test:

| Guard | What it looks at |
|---|---|
| G-merkle | `tools/merkle.py verificar`: each file in `evidence/`, `experiments/`, `prereg/` and `plan-externo/` against the manifest, and the recomputed Merkle root against the published one |
| G-sumas | `SHA256SUMS*.txt` and `*.sha256` that already exist in the repo (the plan's, the Lean installation's, those of test A) |
| G-recibos | each `*.run.json` in `evidence/`: hashes of its outputs, inputs and results, and that its pre-registration exists |

All three run inside `verificar.py`; the mutant script calls them separately to know which one caught what.

## Fixed inputs

- The repo's real tree at the run's commit (it is copied to a temporary directory; **the mutants never touch the real files**). The receipt keeps the commit and the hashes.
- `plan-externo/v1.0/riemann_hypothesis_test_suite.md`, SHA-256 `77622e2c1ce9badedcc7b67b183ab86e01942443eff4e68e8efef61e822c395c`.
- `tools/evidencia.py`, SHA-256 `426e038efe0638830be3f9e7a4c40442049f467f267c150175e3da8c4c913766` (not touched).
- Python 3.13.18 (`/home/user/venv-rh/bin/python -I`), Linux x86_64, standard library only.

## Design (fixed before writing it)

- Manifest: one line `sha256␠␠ruta` per file (ruta = path), POSIX paths, sorted by the UTF-8 bytes of the path, without caches (`__pycache__`, `target`, `.lake`, `.git`, `*.pyc`, `.DS_Store`).
- Merkle root in the style of RFC 6962: leaf = SHA-256(0x00 ‖ path ‖ 0x00 ‖ 32-byte digest), node = SHA-256(0x01 ‖ left ‖ right), split at the largest power of 2 less than n (the last node is not duplicated), empty tree = SHA-256 of the empty string. The path goes into the leaf: that way a rename changes the root.
- `crear` writes `trazabilidad/MANIFIESTO.sha256` and `trazabilidad/merkle.json` (root, number of files, directories, exclusions). `verificar` exits with 0 if everything matches and with 1 if not, and lists **what** changed: `modificado` (modified), `falta` (missing), `agregado` (added), `renombrado` (renamed: same hash, another path) and, if the difference disappears when converting CRLF to LF, it says so.
- Byte-by-byte comparison: line endings and dates are not normalized.

## Hypotheses

| | Registered prediction | Verdict rule |
|---|---|---|
| **H1** · baseline | On a copy of the real tree with its freshly created manifest, G-merkle exits 0 with no differences and the full `verificar.py` gives OK on all checks | PASS only if exit 0 and 0 differences. If the baseline fails (e.g. an old receipt that no longer matches), the mutant test is **INVALID**, the failure is published and it is repeated with a new pre-registration |
| **H2** · every content change is detected | M1, M1b, M2, M2b, M3, M4 and M5 survive 0 times: each gives exit ≠ 0 and **names the file** | KILLED if exit ≠ 0 and the affected file appears in the message |
| **H3** · no false alarm | M6 (only the modification date changes) gives exit 0, 0 differences | PASS if exit 0; any alarm is a false positive and is published |

## Controls (must respond; if not, that part is INVALID)

| | Control | Must respond |
|---|---|---|
| C1 | Root of the empty tree | = SHA-256 of the empty string (`e3b0c442…b855`) |
| C2 | Independent reference (RFC 6962 recursion written separately in the test script) against `merkle.py`, with 0 to 33 fixed leaves | Equal roots in all 34 |
| C3 | Domain separation | leaf(x‖y) ≠ node(x, y); root[a,b,c] ≠ root[a,b,c,c]; root[a,b] ≠ root[b,a] |
| C4 | Determinism | Two `crear` in a row give byte-for-byte identical manifest and root |

## Mutants (on copies in a temporary directory)

| Mutant | What is done | Prediction | Guard that catches it |
|---|---|---|---|
| M1 | One bit flipped in `evidence/C/M3.json` (a file cited by a receipt) | **KILLED**, names `evidence/C/M3.json` | G-merkle and G-recibos |
| M1b | One bit flipped in `evidence/A/C1.json` (no receipt or sum cites it) | **KILLED** only by G-merkle; G-recibos and G-sumas do **not** see it | G-merkle |
| M2 | One hexadecimal digit changed in a line of `MANIFIESTO.sha256` | **KILLED**: the root recomputed from the manifest ≠ the published one, and in addition the file on that line shows as modified | G-merkle (two checks) |
| M2b | One digit changed in the root in `merkle.json` | **KILLED**: published root ≠ computed root | G-merkle |
| M3 | `prereg/B-error-de-la-tabla.md` renamed to `prereg/B-error-de-la-tabla.copia.md` | **KILLED**: G-merkle reports `renombrado` with the old and the new path; G-recibos also fails (the pre-registration of receipt B no longer exists) | G-merkle and G-recibos |
| M4 | New file `evidence/R0/intruso.txt` | **KILLED**: `agregado`; G-recibos and G-sumas do not see it | G-merkle |
| M5 | CRLF line endings in all of `plan-externo/v1.0/riemann_hypothesis_test_suite.md` (what git does with `autocrlf=true` on Windows) | **KILLED**: it is not a false alarm, the bytes did change. G-merkle says the difference is only in line endings; G-sumas (the plan's SHA256SUMS) and G-recibos (input of receipt R0) also fail | all three |
| M5b | CRLF in `experiments/A/RESULTADOS.md` | **KILLED** only by G-merkle, with the line-ending indication | G-merkle |
| M6 | Only the modification date (`os.utime`) of every file in the tree changes | **PASS**: exit 0, no alarm | none (must be silent) |
| M7 | `merkle.py` code without domain separation (leaf and node with the same prefix) | **KILLED** by C3 | control C3 |
| M8 | `merkle.py` code that duplicates the last node when the level is odd | **KILLED** by C2 and C3 | controls C2, C3 |

M7 and M8 mutate the code of `merkle.py` (an in-memory copy), not the data; they check that controls C2 and C3 can see a design error in the tree.

## What is done with the result

- PASS / KILLED / SURVIVED per mutant is published, with the guards that saw it. A survivor is published as is and classified: real bug or blind spot.
- The predictions, the covered directories and the rules are not changed after seeing data.
- If M1b, M4 or M5b survive, the manifest is useless and `merkle.py` is fixed with a new pre-registration.

## Evidence kept

`evidence/TC011-datos/`: receipt from `tools/evidencia.py` (`TC011-datos.run.json`, `.out`, `.err`) and `TC011-datos.json` with, per mutant, exit, guards that failed and the first lines of the message.

## What this does NOT show (declared limits)

- It says nothing about the Riemann hypothesis.
- A manifest detects that something changed **since it was created**. Whoever can rewrite the repo can regenerate the manifest and the root together; the root only protects if it is also published somewhere else (README, tag, commit message). That is not tested here.
- It does not cover the `.olean` files or nanoda (another agent, `TC011-lean`). It does not cover `lean/`, `bridges/` or `docs/`.
- It detects the change, not who made it or why.

## Seen before registering (declared)

- The repo layout, the formats of `SHA256SUMS.txt` and of the existing `*.sha256` files, and that 11 of the old receipts (`B`, `B2`, `C`, `R0`) have `cambios_sin_commit: true` (run with a dirty tree). That is not a broken hash; `verificar.py` will report it as a warning, not as a failure.
- That `plan-externo/v1.0/*` and `experiments/R0/RESULTADOS.md` have no CR (`grep -c`), which is why M5 makes sense.
- No manifest or root has been computed yet.
