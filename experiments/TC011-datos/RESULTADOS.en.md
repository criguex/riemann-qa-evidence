Spanish original: [RESULTADOS.md](RESULTADOS.md). Translated with AI assistance; if they differ, the Spanish original prevails.

# Test TC011-datos · Results

Pre-registration: [prereg/TC011-datos-integridad.md](../../prereg/TC011-datos-integridad.md), commit `1cd075b`, made before writing the code.
Run on 2026-11-25 in a Linux x86_64 container (`Linux-6.18.44-fc-v880-x86_64-with-glibc2.39`), Python 3.13.18, standard library only. An AI assistant (Claude) ran it at Cristian Guerra's request. Receipt: `evidence/TC011-datos/TC011-datos.run.json` (repo commit `1122a4c`, `cambios_sin_commit: false`, 6.55 s). Outputs: `TC011-datos.out`, `.err`, `.json`.

Plan correction being implemented: DEF-15 of [REVISION.md](../../plan-externo/v1.0/REVISION.md). The byte change is caught by the SHA-256 manifest; the false axiom and `#print axioms` belong to `TC011-lean` (another agent).

## Declarations

- **Smoke run before the registered run:** while writing `verificar.py` and `mutantes.py` both were run once on a temporary copy (outside the repo, no receipt) to see that they did not break. They gave the same as the registered run. It is not part of the results.
- **Incomplete prediction for M7, detected before running:** the pre-registration says M7 is seen by C3. While writing the code I saw that C2 also sees it (the independent reference uses the 0x01 prefix). The pre-registration was not edited; the difference is published below.
- **Design decision while writing the code, before running:** in `verificar.py`, a receipt whose cited file lies **outside** the data folders (for example `tools/…` or an absolute `/tmp` path) and is missing or changed gives a **warning**, not a failure. That way improving a tool does not break history. If the file is inside `evidence/`, `experiments/`, `prereg/` or `plan-externo/`, it gives a failure. Of the 13 old receipts, 11 have `cambios_sin_commit: true` and 8 cite `/tmp/claude-501/zeros1.txt` (not versioned) (`grep -l`): they come out as warnings.
- The copy of the tree does not include `evidence/TC011-datos/` (it is being written while it runs). Manifest of the copy: 106 files.

## Baseline and controls

| | What | Observed | Result |
|---|---|---|---|
| H1 | Copy of the real tree with its manifest: `merkle verificar` exit 0 and `verificar.py` exit 0, 6 of 6 checks OK | exit 0 and 0; no guard fails; fingerprint `F265-657A-A97E` | **PASS** |
| C1 | Root of the empty tree = SHA-256 of the empty string | equal | responds |
| C2 | Independent RFC 6962 reference against `merkle.py`, 0 to 33 leaves | 34 of 34 equal | responds |
| C3 | leaf(x‖y) ≠ node(x,y); [a,b,c] ≠ [a,b,c,c]; [a,b] ≠ [b,a] | all three different | responds |
| C4 | Two `crear` in a row give the same bytes | identical | responds |

All four controls responded: the test is **valid**. The real tree stayed intact (same Merkle root before and after; root of the 4 folders without this test, `5983692a200bbdcf…`).

## Hypotheses and data mutants (on copies)

| Mutant | What was done | Registered prediction | Observed | Verdict |
|---|---|---|---|---|
| M1 | one bit flipped in `evidence/C/M3.json` | KILLED by merkle and receipts | KILLED; merkle and receipts failed; the message names the file | matches |
| M1b | one bit flipped in `evidence/A/C1.json` | KILLED by merkle only | KILLED; merkle only (sums and receipts do not see it) | matches |
| M2 | one digit changed on line 10 of the manifest (`evidence/A/C3.time`) | KILLED: manifest root ≠ published, and file modified | KILLED; both things: «el manifiesto da e1912aac… y la raíz publicada es 14e6ad89…» and `modificado: evidence/A/C3.time` (the figures are from the temporary copy) | matches |
| M2b | one digit changed in the root in `merkle.json` | KILLED: published root ≠ computed | KILLED; the message names the check, not a file (the root does not belong to any file of the manifest) | matches |
| M3 | `prereg/B-error-de-la-tabla.md` renamed to `….copia.md` | KILLED: `renombrado` + receipts | KILLED; `renombrado: prereg/B-error-de-la-tabla.md -> prereg/B-error-de-la-tabla.copia.md`; receipts too | matches |
| M4 | new file `evidence/R0/intruso.txt` | KILLED: `agregado`, merkle only | KILLED; merkle only | matches |
| M5 | CRLF in `plan-externo/v1.0/riemann_hypothesis_test_suite.md` | KILLED by all three, with a line-ending warning | KILLED by merkle, receipts and sums; it says «solo cambian los finales de línea CRLF/LF» (only the CRLF/LF line endings change) | matches |
| M5b | CRLF in `experiments/A/RESULTADOS.md` | KILLED by merkle only, with a line-ending warning | KILLED; merkle only; it says «solo cambian los finales de línea» | matches |
| M6 | only the modification date of all files changes | PASS, no alarm | PASS: exit 0 in `merkle verificar` and in `verificar.py`, same fingerprint | matches |

## Mutants of the tree code (seen by the controls, not by the data)

| Mutant | What was done | Prediction | Observed | Verdict |
|---|---|---|---|---|
| M7 | node with the same prefix as the leaf (no domain separation) | KILLED by C3 | KILLED by **C2 and C3** | the verdict matches; the guard does **not**: the prediction was incomplete (see declarations) |
| M8 | duplicates the last node at odd levels | KILLED by C2 and C3 | KILLED by C2 and C3 | matches |

**WAR score:** 10 of 10 mutants with a real change killed (M1, M1b, M2, M2b, M3, M4, M5, M5b, M7, M8), 0 survivors; M6 (neutral change) PASS with no false alarm. 11 of 11 verdicts match what was registered; in 10 of 11 the guards match too.

## Unpredicted observations (recorded without interpretation)

- **Neither the sums nor the receipts are enough on their own:** M1b, M4 and M5b are invisible to them; only the manifest of the whole folder catches them. Conversely, M2b (change in the published root) is not seen by any other guard.
- **M5 is not a false alarm:** with CRLF the bytes really change and all three guards fail. The message says that the difference is only in line endings, which is what happened to the author on Windows in `scientific-qa-evidence`. The remedy is `git clone -c core.autocrlf=false` or a `.gitattributes` with `* -text` (not touched: it is outside what this task allows).
- **Warning without failure:** 8 old receipts cite an input that lived in `/tmp/claude-501/` and is not in the repo. `verificar.py` shows it as a warning; that input could not be checked.

## What this shows and what it does NOT show

- **Shows:** the SHA-256 manifest with a Merkle root detects, and names, a flipped bit, a rename, an added file, a change in the manifest itself and a line-ending change, and gives no false alarm if only the date changes. The controls detect two design errors planted in the tree.
- **Does NOT show:**
  - Anything about the Riemann hypothesis.
  - Whoever can rewrite the repo can regenerate manifest and root together: the root protects only if it is also published somewhere else (README, tag, commit message).
  - It does not cover `.olean` files or nanoda (`TC011-lean`), nor `lean/`, `bridges/` or `docs/`.
  - It does not measure how many real errors would get through: the mutants were chosen by the same assistant that wrote the verifier.
