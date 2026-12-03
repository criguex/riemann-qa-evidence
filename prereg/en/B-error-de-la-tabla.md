Translation of [prereg/B-error-de-la-tabla.md](../B-error-de-la-tabla.md), registered on 2026-10-28. Translated with AI assistance after registration; the Spanish original is the registered document and prevails.

# Test B · What the error of Odlyzko's table looks like

Registered on 2026-10-28, after test A and before running B. **Declaration:** test A already showed that the largest difference is 2.998·10⁻⁹ (more than the 9-decimal rounding, 5·10⁻¹⁰). The predictions below are written knowing that; B is a measurement, not a blind confirmation.

## Fixed inputs

- The same as test A: `zeros1.gz` (SHA-256 `0d17d50f…bad0`), python-flint 0.6.0, 64 bits.
- Difference per zero: dₙ = γₙ(table) − FLINT midpoint, for n = 1…100,000. The full list is kept.

## Hypotheses (predictions)

- **H1 · no bias.** The mean of dₙ is between −1·10⁻¹⁰ and +1·10⁻¹⁰.
- **H2 · more than rounding.** The fraction of zeros with |dₙ| > 5·10⁻¹⁰ + radius is greater than 0 and less than 50 %.
- **H3 · the error grows with height.** The Spearman correlation between n and |dₙ| is greater than 0.1.

## Control

- **C1 · perfect table.** A synthetic table is built by rounding FLINT's own values to 9 decimals. With it, the fraction of |dₙ| > 5·10⁻¹⁰ + radius must be 0 and the mean must be between −1·10⁻¹⁰ and +1·10⁻¹⁰. If not, the measurement is wrong and B is declared invalid.

## What is done with the result

Each hypothesis is reported as holds or does not hold, without changing thresholds. If H1 does not hold (there is bias) or H3 does (the error grows), it is recorded as an observation about the table, not as an error by Odlyzko: the table declares a precision of 3·10⁻⁹ and test A showed that it meets it.

## What this does NOT show

Nothing about the Riemann hypothesis. It only describes how the error of a public table is distributed within the precision the table itself declares.
