Translation of [prereg/TC003C-millon-de-ceros-completo.md](../TC003C-millon-de-ceros-completo.md), registered on 2026-11-25. Translated with AI assistance after registration; the Spanish original is the registered document and prevails.

# TC003C · Zeros 300,001…1,000,000 that TC003 did not cover, against `zeros6`

Registered on 2026-11-25, before writing any script for this test and before computing anything for it.

AI use: the pre-registration, the predictions and the scripts are written by an AI assistant (Claude) at the request of Cristian Guerra. It completes [TC003](TC003-millon-de-ceros-odlyzko.md) with the same method, the same tolerances and the same controls. It does not modify any file used by the receipts of TC003, TC004 or TC005.

## Scope

Every n from 1 to 10⁶ that the seven windows and the block of TC003 did not check (TC003 covered n = 1…300,000, 399,001…401,000, 499,001…501,000, …, 899,001…901,000, and 999,001…1,001,000):

| Stretch | n | count |
|---|---|---|
| 1 | 300,001 … 399,000 | 99,000 |
| 2 | 401,001 … 499,000 | 98,000 |
| 3 | 501,001 … 599,000 | 98,000 |
| 4 | 601,001 … 699,000 | 98,000 |
| 5 | 701,001 … 799,000 | 98,000 |
| 6 | 801,001 … 899,000 | 98,000 |
| 7 | 901,001 … 999,000 | 98,000 |

Total: 687,000 zeros. With the 313,000 from TC003 that are in n ≤ 10⁶ (300,000 + 6·2000 + 1000), the full 10⁶ are covered. Estimate: ~6 ms per zero per process (TC003: 314,000 zeros in 1116.9 s with 2 processes and shared CPU) ⇒ ~35 min with 2 processes if the CPU is free; with other agents running, more.

## Fixed inputs

- Table: Odlyzko's `zeros6.gz` (https://www-users.cse.umn.edu/~odlyzko/zeta_tables/zeros6.gz), the one already downloaded in `evidence/TC003/zeros6.gz`. Expected SHA-256: `6acacb4707c429bf368f32823a8eef0e0737b6318d3e144c78975a4986d155da`; it is verified again before using it (verified on 2026-11-25: it matches). If it does not match, the test stops.
- Calculator: python-flint 0.9.0 (FLINT 3.6.0), Python 3.13.18, Linux x86_64, `acb.zeta_zeros`, precision 64 bits, blocks of 2000, `multiprocessing.Pool(2)`, `nice -n 10`. Comparison in `decimal.Decimal` (40 digits).

## Seen before registering (declared)

From TC003 (314,000 zeros: 1…300,000 and seven windows of 2000): 0 failures of H1; largest difference 3.0336·10⁻⁹ (n = 999,569, which is in a TC003 window, not in this scope); mean 4.88·10⁻¹⁰; histogram by bins of 10⁻⁹: 271,512 / 30,265 / 12,222 / 1 / 0; maximum radius 5.86·10⁻¹⁴; real part exactly ½ in all 314,000; exact N(T) at the 15 ends; N(600,269.678) = 10⁶ and N(600,269.677) = 999,999; controls C1 to C4 responded. From the TC003 smoke test, the time per zero. No line of the table and no FLINT zero inside the seven stretches above has been seen, except for the TC003 smoke test: the first zero of the stretches that start at 300,000 (300,000 itself is not in scope; the smoke test took 20,000 zeros from 300,000, that is n = 300,000…319,999, of which 300,001…319,999 are in stretch 1: the first zero of the smoke test and the maximum radius of the smoke test were seen, not the values).

## Hypotheses (on the 687,000 zeros in scope; the same as TC003)

- **H1 · values.** |γₙ(Odlyzko) − FLINT midpoint| ≤ 4·10⁻⁹ + radius. Prediction: 0 failures. Reported: maximum, mean, histogram by bins of 10⁻⁹ and failing indices.
- **H2 · exact count.** For the end e of each stretch, with T_e the midpoint of γₑ and γₑ₊₁ from the table, `zeta_nzeros(T_e)` = e exactly (radius 0); for the start s of each stretch, with T′ the midpoint of γₛ₋₁ and γₛ, `zeta_nzeros(T′)` = s − 1. Prediction: all 14 ends exact. N(600,269.678) = 10⁶ is also repeated.
- **H3 · real part** exactly ½ (radius 0) in all 687,000. Prediction: all.
- **H4 · radius** of the imaginary part ≤ 10⁻¹⁰. Prediction: all.
- **H5 · coverage.** The TC003 indices (in n ≤ 10⁶) and those of TC003C are disjoint and their union is exactly {1, …, 10⁶}. Prediction: so (checked with the two FLINT files).

## Controls (the same rules as TC003; if one does not respond, that part is INVALID)

- **C1.** A table value +10⁻⁶ at an index chosen with `random.Random(20261125).randrange` over the indices of this scope: fails only there.
- **C2.** Indices shifted by one: fails ≥ 99 %.
- **C3.** Tolerance 10⁻¹²: fails more than 50 %.
- **C4.** T = 600,269.677 gives N = 999,999, not 10⁶.

## What is done with the result

Same as TC003: it is published as is, including failures with index, both values and the difference. Tolerance (4·10⁻⁹), bound (10⁻¹⁰), scope and controls are not changed. If a failure appears, it is published and classified (table error or FLINT error: not decided here). It says something only about the agreement between a table and FLINT; nothing about the truth of RH.

## Evidence kept

`evidence/TC003C/`: receipts from `tools/evidencia.py` (computation and comparison), `resumen.json`, and `.gitignore` (large files with their SHA-256 in receipt and results). New scripts in `experiments/TC003C/`.
