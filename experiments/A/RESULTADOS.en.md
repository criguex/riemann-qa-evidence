Spanish original: [RESULTADOS.md](RESULTADOS.md). Translated with AI assistance; if they differ, the Spanish original prevails.

# Test A · Results

Pre-registration: [prereg/A-odlyzko-zeros1.md](../../prereg/A-odlyzko-zeros1.md), commit `8e9e56a`, made before downloading the table and before running.
Run on 2026-10-28 on a Mac (Apple Silicon), Python 3.9.6, python-flint 0.6.0, 64-bit precision. An AI assistant (Claude) ran it under the direction of Cristian Guerra.

## Inputs

- Odlyzko's `zeros1.gz`: SHA-256 `0d17d50f8b2a8bd128219ea03c8bce55d7d947ec8f27d7f56f30973c2e91bad0`, same as registered. 100,000 lines.
- Comparator: [comparar.py](comparar.py), hash in `evidence/A/comparar.py.sha256`.

## Hypotheses

| | Prediction | Observed | Verdict |
|---|---|---|---|
| H1 | All 100,000 values within ≤ 3·10⁻⁹ + FLINT ball radius | 0 failures; largest difference 2.998·10⁻⁹ | ✓ holds |
| H2 | `zeta_nzeros(74921)` = 100,000 | `100000.000000000000` | ✓ holds |
| H3 | 100,000 strictly increasing lines | 100,000, increasing | ✓ holds |

## Controls

| | What was broken | Prediction | Observed | Verdict |
|---|---|---|---|---|
| C1 | A single value altered by 10⁻⁶ (index 81,009, seed 20261028) | Fails only at that index | 1 failure, at index 81,009 | ✓ the comparator detects it |
| C2 | Indices shifted by one (first line removed) | Massive failure | 99,999 of 99,999 fail; maximum difference 6.89 | ✓ the comparator detects it |
| C3 | Tolerance of 10⁻¹², below the table's rounding | Most fail | 99,465 of 100,000 fail | ✓ the comparator measures what we think |

All three controls failed as predicted, so the comparator is not asleep. Exit codes: real 0, C1 1, C2 1, C3 1 (`evidence/A/codigos.txt`). Each run took about 10 minutes.

## Observation (not predicted, recorded without interpretation)

The largest difference between the table and FLINT is 2.998·10⁻⁹, very close to the 3·10⁻⁹ margin that was set from the precision Odlyzko declares. With 9 decimals, rounding alone would explain only 5·10⁻¹⁰. It is not a failure, because it meets what was registered, but it suggests that some values in the table have a real error of the order the table declares. A follow-up test can measure the full distribution of the differences, with its prediction written first.

## What this shows and what it does NOT show

- **Shows:** Odlyzko's public table of the first 100,000 zeros matches an independent, rigorous computation (FLINT, ball arithmetic) within the declared precision, and there are exactly 100,000 zeros up to t = 74,921. The comparator detects a 10⁻⁶ error in a single value.
- **Does NOT show:** anything about the Riemann hypothesis. That these zeros lie on the critical line was already known; here we only check that a published table and an independent tool agree. Nor is it a reproduction by someone else: its author ran it with AI assistance.
