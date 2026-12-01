Translation of [prereg/B2-error-de-la-tabla-decimal.md](../B2-error-de-la-tabla-decimal.md), registered on 2026-10-28. Translated with AI assistance after registration; the Spanish original is the registered document and prevails.

# Test B2 · The error of Odlyzko's table, measured in exact decimal

Registered on 2026-10-28, after test B was declared invalid and before running B2. **Declaration:** the data from B (in floating point) have already been seen: mean 2.5·10⁻¹², 23 % above 5·10⁻¹⁰, Spearman 0.015. The predictions below are written knowing that; B2 fixes the measurement, it does not seek to confirm.

## What changes from B

- FLINT stores the midpoint of each zero as decimal text with 25 significant digits (not as a float), together with the ball radius.
- The table is read as text and converted with `decimal.Decimal` (40-digit precision). All subtractions and comparisons are done in `Decimal`.
- The perfect table of the control is the FLINT midpoint rounded to 9 decimals in `Decimal` (ROUND_HALF_EVEN).

## Hypotheses

- **H1 · no bias.** The mean of dₙ is between −1·10⁻¹⁰ and +1·10⁻¹⁰.
- **H2 · more than rounding.** The fraction of |dₙ| > 5·10⁻¹⁰ + radius is greater than 0 and less than 50 %.
- **H3 · the error grows with height.** The Spearman correlation between n and |dₙ| is greater than 0.1.

## Control

- **C1 · perfect table.** Fraction of |dₙ| > 5·10⁻¹⁰ + radius equal to 0, and mean between −1·10⁻¹⁰ and +1·10⁻¹⁰. If it fails, B2 is invalid.

## What is done with the result

Same as in B: each hypothesis is reported as is; thresholds are not changed; if the control fails, the test does not count.

## What this does NOT show

Nothing about the Riemann hypothesis. It describes the error of a public table within the precision the table declares (3·10⁻⁹).
