Translation of [prereg/TC005-certificados-y-cero-falso.md](../TC005-certificados-y-cero-falso.md), registered on 2026-11-25. Translated with AI assistance after registration; the Spanish original is the registered document and prevails.

# TC005 · Zero certificates, a separate validator and the false zero

Registered on 2026-11-25, before writing the generator, the validator and the mutants, and before computing any certificate.

AI use: the pre-registration, the predictions and the scripts are written by an AI assistant (Claude) at the request of Cristian Guerra. TC-005 of the external plan is marked "as is" in [REVISION.md](../../plan-externo/v1.0/REVISION.md): a certificate validator and a mutant with the false zero 0.500001 + 14.134725i. Here the format is made concrete and the one who generates is separated from the one who validates.

## What a certificate is and what it proves

For the first K = 1000 zeros of ζ (indices 1…1000) the certificate lists, for each zero, an interval [t_inf, t_sup] with 12 decimals, rounded **outward** from the FLINT ball, and σ = "1/2". Header: format, versions (python-flint, FLINT), K, T (decimal, the midpoint between γ₁₀₀₀ and γ₁₀₀₁ rounded to 6 decimals) and the SHA-256 of the canonical content (JSON with sorted keys and no spaces, without the `sha256` field).

The validator's chain of reasoning (all with FLINT balls):

1. Z(t_inf) and Z(t_sup) have opposite and determined signs ⇒ there is at least one zero of Z (a zero of ζ on the line Re s = ½) inside the interval.
2. The K intervals are disjoint ⇒ at least K distinct zeros with 0 < t ≤ T.
3. N(T) = K exactly (`arb.zeta_nzeros`) ⇒ exactly K zeros up to T: each interval has only one, all are on the line, and none is missing.

It is evidence, not a proof of RH: it only says that up to T the zeros number K and are on the line, which is already known. FLINT is both tool and guard (generator and validator use the same library): an error shared by FLINT would not be seen here.

## Fixed inputs

python-flint 0.9.0 (FLINT 3.6.0), Python 3.13.18, Linux x86_64. Generator: 128 bits (`acb.zeta_zeros(1, 1001)`). Validator: 192 bits. Decimals: 12. K = 1000, which the validator receives on the command line (`--K 1000`), not from the file.

## Files

- `generar.py` (generates the certificate), `validar.py` (validator; it imports nothing from `generar.py`; they share only the format written in this pre-registration), `mutar.py` and `correr_mutante.py` (applies a mutant, recomputes the SHA-256 except in M7 and calls the validator as a separate process).

## Validator checks

| | What it checks |
|---|---|
| V1 | the declared SHA-256 = that of the canonical content |
| V2 | format: fields, types, decimals with 12 digits, `n` = position + 1 |
| V3 | σ is exactly the string "1/2" in every entry |
| V4 | Z(t_inf) and Z(t_sup) with opposite and determined signs (a ball that contains 0 counts as FALLA (FAIL) and is reported) |
| V5 | t_inf < t_sup in each entry and t_sup(i) < t_inf(i+1) (increasing and disjoint, not touching) |
| V6 | completeness: no. of entries = K; N(t_sup of the last) = K; K in the header = K; T > t_sup of the last and N(T) = K |

## Hypotheses

- **H1 · baseline.** The generated certificate passes V1…V6. The 1000 intervals have width ≤ 3·10⁻¹² (the FLINT ball is much narrower; the width is dominated by the rounding to 12 decimals: ≤ 2·10⁻¹² plus the radius).
- **H2 · determinism.** Generating twice gives byte-for-byte identical files (same SHA-256).
- **H3 · the plan's false zero.** M1 (below) is rejected by the validator.

## Controls

- **C1.** The validator returns exit code 0 on the baseline; on any of the mutants predicted KILLED, it returns nonzero. If the baseline fails, TC005 stops and is fixed before mutating.
- **C2.** V4 is not asleep: with an interval whose ends are 10⁻⁶ from the zero (M2) it must fail.

## Mutants (one thing broken in each; the mutator recomputes the SHA-256 so that V1 does not mask the others, except in M7)

| Mutant | What is broken | Checks that must fail (exact prediction) |
|---|---|---|
| M1 | **The plan's false zero:** entry 1 with σ = "0.500001" and t_inf = t_sup = "14.134725" (header and the rest untouched) | V3, V4, V5 (V4 because t_inf = t_sup gives the same sign; V5 because t_inf is not less than t_sup). V1, V2, V6 pass |
| M1b | σ = "0.500001" in entry 1 with the true interval | Only V3 |
| M2 | Interval of entry 500 shifted +10⁻⁶ (both ends), no longer encloses the zero | Only V4 |
| M3 | Entry 500 is deleted and the following ones are renumbered | Only V6 (999 entries; N of the last = 1000 ≠ 999) |
| M3b | The last entry (1000) is deleted | V6 (no. of entries = 999 ≠ K; N(t_sup last) = 999 ≠ K) |
| M4 | Entry 500 is duplicated (it ends up at 500 and 501; renumbered) | V5 (not strictly increasing) and V6 (1001 entries) |
| M5 | Entries 500 and 501 are swapped (renumbered by position) | Only V5 |
| M6 | t_sup of entry 500 := t_inf of entry 501 (intervals that touch) | Only V5: V4 still passes because Z(t_inf₅₀₁) has the sign after zero 500 |
| M7 | One digit of t_sup of entry 500 changed by +10⁻¹² **without** recomputing the SHA-256 | Only V1 |

KILLED / SURVIVED is measured per mutant (baseline: PASS). If a mutant passes all six checks, SURVIVED, and it is published classified (real validator bug or blind spot). If the set of failing checks differs from the predicted one, the difference is published without changing the prediction.

## Seen before registering (declared)

- That python-flint 0.9.0 exposes `flint.__FLINT_VERSION__` = "3.6.0" and that `acb.zeta_zeros(1, K)` returns balls with real part exactly ½ (R0 H4, 1000 of 1000). No certificate and no Z(t_inf) has been computed.

## What is done with the result

- It is published as is. K, decimals, precisions and predictions are not changed after seeing data.
- What it says: a certificate with the structure above, validated by code separate from the code that generates it, detects (or not) each of the planted errors. It says nothing about the truth of RH and it is not an independent reproduction.

## Evidence kept

`evidence/TC005/`: generated certificate (≈ 130 KB), receipts from `tools/evidencia.py` for the generation (twice), the baseline and each mutant, with the validator's output per check. The mutated certificates stay out of the repo (`.gitignore`); their SHA-256 is in each report.
