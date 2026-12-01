Spanish original: [RESULTADOS.md](RESULTADOS.md). Translated with AI assistance; if they differ, the Spanish original prevails.

# TC003 · Results: zeros of ζ with FLINT against Odlyzko's `zeros6` (314,000 of the 10⁶)

Pre-registration: [prereg/TC003-millon-de-ceros-odlyzko.md](../../prereg/TC003-millon-de-ceros-odlyzko.md), commit `7b47a14`, made before downloading the table. Scripts: [calcular.py](calcular.py) and [comparar.py](comparar.py), commit `1f43383`, made before running.
Run on 2026-11-25 in a Linux x86_64 cloud container (4 vCPU, shared with other processes), Python 3.13.18, python-flint 0.9.0 (FLINT 3.6.0), 64-bit precision. An AI assistant (Claude) ran it at Cristian Guerra's request, with `tools/evidencia.py`; receipts in `evidence/TC003/` (`TC003-calculo.run.json`: 1116.9 s, code 0; `TC003-comparacion.run.json`: 6.3 s, code 0; both with `cambios_sin_commit: false`).

## Inputs

- `zeros6.gz`: SHA-256 `6acacb4707c429bf368f32823a8eef0e0737b6318d3e144c78975a4986d155da`, **same as registered**; 2,001,052 lines. Not uploaded (14 MB); URL in the pre-registration.
- Full FLINT output (`evidence/TC003/cache/flint.tsv`, ignored because of size): SHA-256 `5f0fc1b9e7fc35fdb17cefdeb93594ebf0864c57dd3d45b30d7083915a49ca65`, 314,000 rows. All the differences (`difs.tsv`, ignored): SHA-256 `d28830c6d16ca55b939f9ef3f99d4cc6171a6053a151efe6207b25cc5d001f14`. Summary: [evidence/TC003/resumen.json](../../evidence/TC003/resumen.json), SHA-256 `94009fb4…755c`. They are regenerated with the receipts' commands.

## Declarations

- **Smaller scope than the plan's.** The 10⁶ zeros were not verified: a scope of 314,000 was registered before running (n = 1…300,000 and seven windows of 2000 zeros, the last one with zeros 999,001…1,001,000). **Zeros 300,001…398,999, 401,001…498,999 and so on up to 998,999 were not checked.** Reason: ~6 ms per zero and per process, about 50 min for 10⁶ with two processes, over the ~20 min that were set.
- **Smoke test** (before registering, on ranges that are not the test's): 2000 zeros from 500,000 (12.9 s), 2000 from 900,001 (12.4 s) and 20,000 from 300,000 (115 s). The first zero of each stretch and the maximum radii were seen; zero 300,000 is in the contiguous block. Declared in the pre-registration.
- **Process deviation:** the `.gitignore` of `evidence/TC003/` went into the same commit as the pre-registration (`7b47a14`), not a separate one. It changes no prediction.
- Two computation processes ran with `nice -n 10`; the duration (18.6 min) includes competing for CPU with other agents.

## Hypotheses

| | Registered prediction | Observed | Verdict |
|---|---|---|---|
| H1 · values | 0 failures with \|table − FLINT\| ≤ 4·10⁻⁹ + radius, over the 314,000 zeros | 0 failures; largest difference **3.0336·10⁻⁹** (n = 999,569); mean 4.88·10⁻¹⁰; histogram in bins of 10⁻⁹: [0,1) 271,512, [1,2) 30,265, [2,3) 12,222, [3,4) 1, ≥ 4: 0 | ✓ holds |
| H2 · exact count | Exact N(T) at the 15 block and window ends, and N(600,269.678) = 10⁶ | the 15 ends give exactly the expected index (radius 0); N(600,269.678) = 1,000,000 exact | ✓ holds |
| H3 · real part | exact ½ (radius 0) in the 314,000 balls | 314,000 of 314,000 | ✓ holds |
| H4 · radius | radius of the imaginary part ≤ 10⁻¹⁰ | maximum 5.86·10⁻¹⁴; 0 above the bound | ✓ holds |
| H5 · table | 2,001,052 lines, strictly increasing | 2,001,052, increasing | ✓ holds |

Zero 10⁶: FLINT 600,269.6770124449554941748 (± 5.7·10⁻¹⁴); table 600,269.677012445. Zero 10⁶ + 1: FLINT 600,270.30109071170; table 600,270.301090712.

## Controls

| | What was broken | Prediction | Observed | Verdict |
|---|---|---|---|---|
| C1 | one table value +10⁻⁶ (index 4987, seed 20261125) | fails only at that index | 1 failure, at 4987 | ✓ the comparator detects it |
| C2 | indices shifted by one | ≥ 99 % fail | 314,000 of 314,000 (100 %); maximum difference 6.887 | ✓ |
| C3 | tolerance 10⁻¹² | more than 50 % fail | 313,481 of 314,000 (99.83 %) | ✓ |
| C4 | T = 600,269.677 (the plan's bound) | N = 999,999, not 10⁶ | `999999.000000000000` | ✓ the counter tells the faulty criterion from the corrected one |

All four controls responded, so the comparator is not asleep.

## Unpredicted observations (without interpretation)

- The largest difference (3.03·10⁻⁹) is 1·10⁻⁹ from the tolerance, as in test A with `zeros1` (2.998·10⁻⁹); the mean (4.9·10⁻¹⁰) is almost B2's for `zeros1` (4.9·10⁻¹⁰, a different measure: here the mean absolute difference, there the one by height bins). The `zeros6` table in these stretches behaves like `zeros1`.
- The differences above 2·10⁻⁹ are 12,223 of 314,000 (3.9 %); rounding to 9 decimals would only explain up to 5·10⁻¹⁰. As in B2, the table has a real error larger than rounding but within what it declares. The origin was not investigated.

## What this shows and what it does NOT show

- **Shows:** on 314,000 zeros (the first 300,000 and seven windows of 2000 up to zero 1,001,000), Odlyzko's `zeros6` table and FLINT agree within 4·10⁻⁹ + radius; the real part of every ball is exactly ½; N(T) is exact at the ends; zero 10⁶ is the 10⁶-th and N(600,269.678) = 10⁶, while the plan's bound (600,269.677) gives 999,999 (DEF-09 confirmed).
- **Does NOT show:** anything about the truth of the Riemann hypothesis. It does not cover the 10⁶ zeros (69 % unchecked). The second source is a table, but FLINT is both tool and guard: an error shared by FLINT would not be seen. It is not an independent reproduction: its author ran it with AI assistance.
