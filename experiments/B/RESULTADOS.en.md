Spanish original: [RESULTADOS.md](RESULTADOS.md). Translated with AI assistance; if they differ, the Spanish original prevails.

# Test B · Results: INVALID

Pre-registration: [prereg/B-error-de-la-tabla.md](../../prereg/B-error-de-la-tabla.md), commit `342b44d`. Run on 2026-10-28 by an AI assistant (Claude) under the direction of Cristian Guerra, with `tools/evidencia.py` (evidence in `evidence/B/`).

## Verdict: the test is not valid

The pre-registration said: «With the perfect table, the fraction of |dₙ| > 5·10⁻¹⁰ + radius must be 0 … If not, the measurement is wrong and B is declared invalid».

| Control | Prediction | Observed |
|---|---|---|
| C1 · perfect table (FLINT rounded to 9 decimals) | 0 cases above 5·10⁻¹⁰ + radius | **156 of 100,000** (maximum 5.020·10⁻¹⁰) |

The control failed, so B is declared invalid and its hypotheses are not interpreted.

## Cause (found afterwards, recorded as such)

The measurement used 64-bit floating-point numbers. For values between 65,536 and 131,072 the spacing between two floats is 2⁻³⁶ ≈ 1.5·10⁻¹¹, so rounding to 9 decimals and subtracting in floating point can give up to about 10⁻¹¹ more than exact rounding. The threshold 5·10⁻¹⁰ + radius did not allow for this. Our design error, not the table's or FLINT's.

## What was measured (as a record only, not as a result)

Real table: mean 2.5·10⁻¹², maximum 2.998·10⁻⁹, 23,005 cases (23 %) above 5·10⁻¹⁰ + radius, Spearman(n, |d|) = 0.015. Perfect table: mean 1.5·10⁻¹², maximum 5.02·10⁻¹⁰, Spearman −0.0009. These numbers stay in `evidence/B/` but support no conclusion while the control does not pass.

## Next

Test B2 repeats the measurement with exact decimal arithmetic. Its pre-registration is written and committed before running it, and it declares that these data were already seen.
