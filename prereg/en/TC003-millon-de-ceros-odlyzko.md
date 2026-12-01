Translation of [prereg/TC003-millon-de-ceros-odlyzko.md](../TC003-millon-de-ceros-odlyzko.md), registered on 2026-11-25. Translated with AI assistance after registration; the Spanish original is the registered document and prevails.

# TC003 · Zeros of ζ with FLINT against Odlyzko's `zeros6` table (up to zero 10⁶)

Registered on 2026-11-25, before downloading the table and before computing any of the values below.

AI use: the pre-registration, the predictions and the scripts are written by an AI assistant (Claude) at the request of Cristian Guerra. It corrects TC-003 of external plan v1.0 according to [REVISION.md](../../plan-externo/v1.0/REVISION.md): DEF-03 (the real part is exactly ½, the uncertainty is only in the imaginary part), DEF-09 (it is defined by index, not by "t ≤ 600,269.677", which leaves out zero 10⁶) and DEF-08 (FLINT is both tool and guard; here the other source is Odlyzko's table).

## Fixed inputs

- Table: Andrew Odlyzko, `zeros6.gz` (2,001,052 zeros, ±4·10⁻⁹ declared), https://www-users.cse.umn.edu/~odlyzko/zeta_tables/zeros6.gz. Expected SHA-256 of the `.gz`: `6acacb4707c429bf368f32823a8eef0e0737b6318d3e144c78975a4986d155da` (from `docs/INVENTARIO.md`, lines 138 and 192). **If the hash does not match, the test stops and this is recorded.** It is downloaded with `curl --cacert "$(python -m certifi)"`. It is not uploaded to the repo (14 MB): the hash and URL are kept.
- Calculator: python-flint 0.9.0 (FLINT 3.6.0), Python 3.13.18, Linux x86_64, `acb.zeta_zeros(n, num)` and `arb.zeta_nzeros`. Precision 64 bits (as in test A).
- Comparison in `decimal.Decimal` (40 digits), not in floating point: that is the lesson of B → B2. FLINT stores the midpoint as text with 25 significant digits, and the radius.

## Scope: why it is not the full 10⁶

Smoke test (ranges that are not part of the test, values not registered; it is declared that the assistant saw them): `zeta_zeros(500000, 2000)` 12.9 s; `zeta_zeros(900001, 2000)` 12.4 s; `zeta_zeros(300000, 20000)` 115 s, with other load on the machine. About 6 ms per zero per process: the 10⁶ zeros would take about 100 min with one process and ~50 min with two, above the ~20 min that were set. A smaller N is registered **before running**:

- **Contiguous block:** n = 1 … 300,000.
- **Seven windows** of 2000 zeros, k = 4 … 10: n = 10⁵·k − 999 … 10⁵·k + 1000. The last one (k = 10) contains zeros 999,001 … 1,001,000, that is, zero 10⁶ and zero 10⁶ + 1, which are the ones the external plan had wrong.
- Total: 314,000 zeros (≈ 31 % of 10⁶). **The full 10⁶ zeros are not verified in this test**: the rest (300,001 … 399,000, etc.) is left unchecked and the results say so. Estimate: 314,000 · 6 ms / 2 processes ≈ 16 min.
- Two processes (`multiprocessing.Pool(2)`), `nice -n 10`, blocks of 2000.

## Seen before registering (declared)

- From the smoke test: zeros 500,000 (319,387.2193…), 900,001 (545,250.5361…) and 300,000 (201,090.1439…), and that the maximum radii of those stretches were 2.9·10⁻¹⁴, 5.9·10⁻¹⁴ and 1.5·10⁻¹⁴ (with precision 64). Zero 300,000 falls in the contiguous block; the other two are not in the windows.
- From R0: γ₁₀₀₀₀₀₀ = 600,269.6770124449555… and N(600,269.677) = 999,999 (exact). From the `zeros1` table and from R0: the first 1000 zeros have real part exactly ½.
- No line of `zeros6.gz` has been seen.

## Hypotheses (on the 314,000 zeros in scope)

- **H1 · values.** For every n in scope: |γₙ(Odlyzko) − midpoint of the FLINT ball| ≤ 4·10⁻⁹ + ball radius. Prediction: 0 failures. (The tolerance is the precision declared by the table; in test A the largest difference was 2.998·10⁻⁹ with a 9-decimal table.) Also reported: the maximum, the histogram of |d| in bins of 10⁻⁹ and the failing indices.
- **H2 · exact count.** For each end e of a block or window (e = 300,000 and e = 10⁵·k + 1000, k = 4…10), with T_e the midpoint between γₑ and γₑ₊₁ from the table: `arb.zeta_nzeros(T_e)` is exactly e, with radius 0. For each window start s (s = 10⁵·k − 999), with T′ the midpoint between γₛ₋₁ and γₛ: `zeta_nzeros(T′)` is exactly s − 1. Also, with T = 600,269.678 (the value that corrects the plan): N(T) = 10⁶. Prediction: all exact. If any N comes out with a nonzero radius, INDETERMINADO (undetermined) is reported; it is not rounded.
- **H3 · real part.** In the 314,000 balls, the real part is exactly ½ (radius 0 and equal to 0.5). Prediction: all.
- **H4 · radius.** The radius of the imaginary part is ≤ 10⁻¹⁰ in every ball. (The bound is set 40 times below the table's tolerance; what was seen in the smoke test is 10⁻¹⁴ and in R0 ≈ 10⁻³⁶ at 128 bits.) Prediction: all under the bound. The maximum is reported.
- **H5 · table.** `zeros6.gz` has exactly 2,001,052 lines, all strictly increasing, and line 10⁶ is the one for zero 10⁶ (H1 covers it).

## Controls (if one does not respond as stated, the part it controls is INVALID)

The controls reuse the FLINT values already computed (the computation is not repeated) and change only the table or the tolerance.

- **C1.** A single table value altered by +10⁻⁶ (index chosen with `random.Random(20261125).randrange` over the indices in scope) must fail H1 at exactly that index and at no other.
- **C2.** Table with the indices shifted by one (the first line is discarded, so the value of zero n becomes that of n + 1): H1 must fail in at least 99 % of the compared indices.
- **C3.** With the tolerance at 10⁻¹², H1 must fail in more than 50 % of the indices.
- **C4.** With T = 600,269.677 (the plan's limit), `zeta_nzeros` must give 999,999, not 10⁶: the count comparator tells the defective criterion from the corrected one.

## What is done with the result

- It is published as is, with the index, both values and the difference of each failure. The tolerance (4·10⁻⁹), the radius bound (10⁻¹⁰) and the scope are not changed after seeing the data.
- If the table's hash does not match, the test stops and this is recorded. If a control does not respond, that part is INVALID and is repeated with a new pre-registration that declares what was already seen.
- Positive result = "the table and FLINT agree on these 314,000 zeros" and "zero 10⁶ is the 10⁶th and N(600,269.678) = 10⁶". It says nothing about the truth of RH.

## Evidence kept

`evidence/TC003/`: receipts from `tools/evidencia.py` for both runs (computation and comparison), `resumen.json` (maxima, histogram, failing indices, SHA-256 of the full output and of the table hash), `.gitignore` that excludes the table and the large files. Full output of FLINT and of the differences: ignored files whose SHA-256 stays in the receipts and in the summary; they are regenerated with the commands in the receipt.
