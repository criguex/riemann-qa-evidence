Translation of [prereg/A-odlyzko-zeros1.md](../A-odlyzko-zeros1.md), registered on 2026-10-28. Translated with AI assistance after registration; the Spanish original is the registered document and prevails.

# Test A · Odlyzko's first 100,000 zeros against FLINT

Registered on 2026-10-28, before downloading the table and before running any comparison.

## Fixed inputs

- Table: Andrew Odlyzko, `zeros1.gz` (first 100,000 zeros, 9 decimals), https://www-users.cse.umn.edu/~odlyzko/zeta_tables/index.html. Expected SHA-256 of the `.gz`: `0d17d50f8b2a8bd128219ea03c8bce55d7d947ec8f27d7f56f30973c2e91bad0` (taken from the phase 0 inventory). If the hash does not match, the test stops and this is recorded.
- Calculator: python-flint 0.6.0 (Python 3.9.6, macOS arm64), functions `acb.zeta_zeros(n, num)` (rigorous balls) and `arb.zeta_nzeros(t)`. Precision: 64 bits.

## Hypotheses

- **H1.** For every n from 1 to 100,000, |γₙ(Odlyzko) − midpoint of the FLINT ball| ≤ 3·10⁻⁹ + ball radius. (The table rounds to 9 decimals: the rounding error is ≤ 5·10⁻¹⁰; the margin covers the error the table declares.)
- **H2.** `arb.zeta_nzeros(74921)` contains exactly 100,000. (t = 74,921 lies between zero 100,000, `74920.827498994`, and zero 100,001, `74921.929793960`.)
- **H3.** The table has exactly 100,000 lines, strictly increasing.

## Controls (must fail on purpose)

- **C1.** A copy of the table with a single value altered by 10⁻⁶ (index chosen with seed 20261028) must fail H1 at exactly that index and at no other.
- **C2.** A copy with the indices shifted by one (the first line is deleted) must fail H1 massively.
- **C3.** With the tolerance reduced to 10⁻¹² (below the table's 9-decimal rounding), H1 must fail for most zeros. If it does not fail, the comparator is not measuring what we think.

## What is done with the result

- If H1, H2 or H3 fail, the result is published as is, with the index, both values and the difference. The tolerance is NOT changed after seeing the data.
- If a control does not fail, the test is declared invalid (the comparator is asleep) and the comparator is fixed before any conclusion.
- This test only says whether Odlyzko's table and FLINT agree on these 100,000 zeros. It says nothing about the truth of the Riemann hypothesis.

## Evidence kept

`evidence/A/`: hash of the table, exact environment version (`pip freeze`), comparator code with its hash, full output, exit code, duration and the list of failing indices (empty or not).
