Spanish original: [RESULTADOS.md](RESULTADOS.md). Translated with AI assistance; if they differ, the Spanish original prevails.

# Test B2 · Results

Pre-registration: [prereg/B2-error-de-la-tabla-decimal.md](../../prereg/B2-error-de-la-tabla-decimal.md), commit `90ad8ca`, written after B was declared invalid and before running B2 (it declares that B's data had already been seen). Run on 2026-10-28 on a Mac (Apple Silicon), python-flint 0.6.0, `decimal` with 40 digits. An AI assistant (Claude) ran it under the direction of Cristian Guerra, with `tools/evidencia.py` (evidence in `evidence/B2/`).

## Control

| Control | Prediction | Observed | Verdict |
|---|---|---|---|
| C1 · perfect table (FLINT rounded to 9 decimals in `Decimal`) | 0 cases above 5·10⁻¹⁰ + radius; mean within ±10⁻¹⁰ | 0 cases; maximum 4.99989·10⁻¹⁰; mean 1.6·10⁻¹² | ✓ the measurement is valid |

## Hypotheses

| | Prediction | Observed | Verdict |
|---|---|---|---|
| H1 · no bias | mean of dₙ within ±10⁻¹⁰ | 2.5·10⁻¹² | ✓ holds |
| H2 · more than rounding | fraction with \|dₙ\| > 5·10⁻¹⁰ + radius between 0 and 50 % | 22,955 of 100,000 (23.0 %) | ✓ holds |
| H3 · the error grows with height | Spearman(n, \|dₙ\|) > 0.1 | 0.015 | ✗ does not hold |

Largest difference: 2.99311·10⁻⁹ (in floating point, test A had measured 2.998·10⁻⁹; the difference is the floating-point error that invalidated B). Maximum radius of the FLINT balls: 7.3·10⁻¹⁵, negligible next to the differences.

## Unpredicted observations (without interpretation)

- The mean absolute difference is about 4.9·10⁻¹⁰ in almost every height decile (4.3·10⁻¹⁰ in the first), against 2.5·10⁻¹⁰ for the perfect table: the table's typical error is about twice what rounding alone would leave, and it is almost the same across the 100,000 zeros.
- That the error does not grow with height (H3) was not predicted.

## What this shows and what it does NOT show

- **Shows:** Odlyzko's `zeros1` table has no bias, meets the precision it declares (3·10⁻⁹), and for 23 % of the zeros its error exceeds what rounding to 9 decimals would explain; that error does not grow with height in this range. Anyone using the table as exact to 9 decimals should know this.
- **Does NOT show:** anything about the Riemann hypothesis, nor that the table is wrong (it meets what it declares). Nor does it explain where the extra error comes from. It is not an independent reproduction.
