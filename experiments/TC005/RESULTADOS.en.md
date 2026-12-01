Spanish original: [RESULTADOS.md](RESULTADOS.md). Translated with AI assistance; if they differ, the Spanish original prevails.

# TC005 · Results: zero certificates and the fake zero

Pre-registration: [prereg/TC005-certificados-y-cero-falso.md](../../prereg/TC005-certificados-y-cero-falso.md), commit `48fec23`, made before writing the scripts. Scripts ([generar.py](generar.py), [validar.py](validar.py), [mutar.py](mutar.py), [correr_mutante.py](correr_mutante.py)): commit `a4019b9`, made before running.
Run on 2026-11-25 in a Linux x86_64 cloud container, Python 3.13.18, python-flint 0.9.0 (FLINT 3.6.0); generator at 128 bits, validator at 192. An AI assistant (Claude) ran it at Cristian Guerra's request, with `tools/evidencia.py`; receipts in `evidence/TC005/` (12 receipts, all with `cambios_sin_commit: false`).

## Inputs and product

- Certificate: [evidence/TC005/certificado.json](../../evidence/TC005/certificado.json), K = 1000, T = 1419.919504, 88,763 bytes, file SHA-256 `97a7151f07f913ec0e2657eef502615b6f6be08a991bc5a4c277407683ea7b39`; SHA-256 of the canonical content (field `sha256`) `92de3f2e558a5980e8a6bfd3b34c0932dc87a43c3d6f92c1a89ec5624805c972`.
- Each interval has width 10⁻¹² (the FLINT ball fits in a 12-decimal cell; the width is set by outward rounding).

## Declarations

- **Smoke test** with K = 600 (a value that is not the registered one), in the session's temporary directory: generation, validation and the 10 mutants, all with the predicted result. The mutants that touch entries 500 and 501 were tried there on another certificate.
- **M1:** the pre-registration says t_inf = t_sup = "14.134725"; the mutator writes "14.134725000000" (the same number, padded to 12 decimals) so that V2 (format) does not reject it first and the rest gets measured.
- Two extra mutants not asked for in the task but in the pre-registration: M1b (σ only), M3b (deletes the last one), M7 (change without recomputing the hash).
- FLINT generates and validates: there is no independent engine (DEF-08). The validator does not import code from the generator; they share the format.

## Hypotheses

| | Registered prediction | Observed | Verdict |
|---|---|---|---|
| H1 · baseline | the certificate passes V1…V6; intervals of width ≤ 3·10⁻¹² | PASS on V1…V6 (`TC005-ninguno`); width 10⁻¹² in all 1000 | ✓ holds |
| H2 · determinism | two generations identical byte for byte | same file SHA-256 (`97a7151f…`) in `certificado.json` and `certificado2.json` | ✓ holds |
| H3 · the fake zero | M1 is rejected | KILLED (V3, V4, V5) | ✓ holds |

## Controls

| | Prediction | Observed | Verdict |
|---|---|---|---|
| C1 | baseline: code 0; KILLED mutants: code other than 0 | baseline 0; the 9 mutants return validator code 1 (field `codigo_validador` of each report) | ✓ |
| C2 | V4 fails with the interval shifted by 10⁻⁶ (M2) | V4 fails | ✓ |

## Mutants (WAR)

| Mutant | What was broken | Checks that should fail | Observed | Verdict |
|---|---|---|---|---|
| M1 | the fake zero: σ = 0.500001, t = 14.134725 | V3, V4, V5 | V3, V4, V5 | KILLED, as predicted |
| M1b | only σ = 0.500001 | V3 | V3 | KILLED |
| M2 | entry 500 shifted +10⁻⁶ | V4 | V4 | KILLED |
| M3 | entry 500 deleted and renumbered | V6 | V6 | KILLED |
| M3b | entry 1000 deleted | V6 | V6 | KILLED |
| M4 | entry 500 duplicated | V5, V6 | V5, V6 | KILLED |
| M5 | entries 500 and 501 swapped | V5 | V5 | KILLED |
| M6 | t_sup₅₀₀ := t_inf₅₀₁ (touching intervals) | only V5 | V5 (V4 passes, as reasoned) | KILLED |
| M7 | one digit changed without recomputing the hash | V1 | V1 | KILLED |

Baseline: PASS. 9 of 9 mutants KILLED; 9 of 9 with the set of failing checks **exactly** as predicted (`coincide_con_prediccion: true`). No survivors.

## Which check catches each error

| Error | Caught by |
|---|---|
| σ ≠ 1/2 | V3 (only V3, if the interval is true: M1b); V4 and V5 only if the t is also false |
| interval that does not enclose the zero | V4 |
| zero deleted or added | V6 (count against exact N(T) and against K from the command line) |
| duplicate, disorder or overlap | V5 |
| file altered without redoing the hash | V1 |

## Unpredicted observations (without interpretation)

- That 9 of 9 mutants match the exact predicted set is a clean result, but it only shows that the checks do not overlap unexpectedly in these cases; mutants combining two errors were not tested.
- A truncated certificate with header and hash recomputed for K = 999 would pass V1…V6 against a K = 999 on the command line: completeness depends on K being set by whoever validates, not by the file. That is why `--K` is a required argument. It was not run as a mutant.

## What this shows and what it does NOT show

- **Shows:** the certificate of the first 1000 zeros is validated with code separate from the generator; the chain (opposite signs + disjoint intervals + exact N(T) = 1000) implies that each interval contains exactly one zero and that none is missing up to T = 1419.919504; the plan's fake zero (σ = 0.500001, t = 14.134725) is rejected by three checks, and each of the other 8 planted errors by its expected check.
- **Does NOT show:** anything about the truth of the Riemann hypothesis: that these 1000 zeros are on the line was already known. FLINT generates and validates, so an error shared by FLINT would not be seen. It is not an independent reproduction: its author ran it with AI assistance.
