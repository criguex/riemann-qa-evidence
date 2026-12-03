Spanish original: [RESULTADOS.md](RESULTADOS.md). Translated with AI assistance; if they differ, the Spanish original prevails.

# TC003C · Results: the 687,000 missing zeros, against `zeros6`

Pre-registration: [prereg/TC003C-millon-de-ceros-completo.md](../../prereg/TC003C-millon-de-ceros-completo.md), commit `11c3022`, made before writing any script. New scripts ([calcular.py](calcular.py), [comparar.py](comparar.py)): commit `ff08a21`, after the pre-registration and before running; no file of TC003, TC004 or TC005 was touched.
Run on 2026-11-25 in a Linux x86_64 cloud container (4 vCPU, shared with other agents), Python 3.13.18, python-flint 0.9.0 (FLINT 3.6.0), 64 bits. An AI assistant (Claude) ran it at Cristian Guerra's request, with `tools/evidencia.py`; receipts in `evidence/TC003C/` (`TC003C-calculo.run.json`: 2039.1 s, code 0; `TC003C-comparacion.run.json`: 12.0 s, code 0; both with `cambios_sin_commit: false`).

## Inputs

- `zeros6.gz`: SHA-256 `6acacb4707c429bf368f32823a8eef0e0737b6318d3e144c78975a4986d155da`, checked again before using it (same as registered).
- FLINT output (`evidence/TC003C/cache/flint.tsv`, ignored): SHA-256 `13e55846b051e6f48ffefb17b243d4ae2138f1168925888f3d3efa932f3c23f5`, 687,000 rows. Differences (`difs.tsv`, ignored): `0b7ced0680fecd2af3f7596eccaa49133905abc6123f4d172c494cc03ab3b9a4`. Summary: [evidence/TC003C/resumen.json](../../evidence/TC003C/resumen.json), `3a7ccc45…baba`.

## Declarations

- Everything seen in TC003 is declared in the pre-registration (0 failures, maximum 3.0336·10⁻⁹ at n = 999,569, etc.). The predictions were the continuation of that.
- The computation took 34 min with 2 processes and `nice -n 10`, with other agents using the CPU.
- The comparison also receives TC003's FLINT output (`--previo`) only for H5 (coverage).
- `cero_1e6` in the summary says `None` for FLINT: zero 10⁶ is not in this scope (it is in TC003).

## Hypotheses

| | Registered prediction | Observed | Verdict |
|---|---|---|---|
| H1 · values | 0 failures with \|table − FLINT\| ≤ 4·10⁻⁹ + radius over 687,000 | 0 failures; largest difference **3.0194·10⁻⁹** (n = 969,646); mean 4.91·10⁻¹⁰; bins of 10⁻⁹: [0,1) 592,907, [1,2) 66,654, [2,3) 27,433, [3,4) 6, ≥ 4: 0 | ✓ holds |
| H2 · exact count | Exact N(T) at the 14 ends; N(600,269.678) = 10⁶ | the 14 ends give the expected index with radius 0; N(600,269.678) = 1,000,000 | ✓ holds |
| H3 · real part | exact ½ in the 687,000 | 687,000 of 687,000 | ✓ holds |
| H4 · radius | ≤ 10⁻¹⁰ | maximum 5.862·10⁻¹⁴; 0 above the bound | ✓ holds |
| H5 · coverage | TC003 (n ≤ 10⁶) and TC003C disjoint, union = {1…10⁶} | 313,000 + 687,000, intersection 0, union 1,000,000 = {1…10⁶} | ✓ holds |

## Controls

| | What was broken | Prediction | Observed | Verdict |
|---|---|---|---|---|
| C1 | one value +10⁻⁶ (index 309,973, seed 20261125) | fails only there | 1 failure, at 309,973 | ✓ |
| C2 | indices shifted by one | ≥ 99 % fail | 687,000 of 687,000 (100 %); maximum difference 1.798 | ✓ |
| C3 | tolerance 10⁻¹² | more than 50 % | 685,874 of 687,000 (99.84 %) | ✓ |
| C4 | T = 600,269.677 | N = 999,999 | `999999.000000000000` | ✓ |

## Coverage between TC003 and TC003C

With TC003 (313,000 zeros with n ≤ 10⁶; its windows reach n = 1,001,000, 1000 more zeros, outside the million) and TC003C (687,000), **all 10⁶ zeros, n = 1…1,000,000**, are covered (H5), each against `zeros6` within 4·10⁻⁹ + radius, with exact real part ½ in each ball.

## Unpredicted observations (without interpretation)

- Same as in TC003: the largest difference is 1·10⁻⁹ from the tolerance and there are 27,439 cases (4.0 %) above 2·10⁻⁹; the mean is almost identical (4.91·10⁻¹⁰ against 4.88·10⁻¹⁰). The largest difference of the 10⁶ zeros is TC003's (3.0336·10⁻⁹, n = 999,569).

## What this shows and what it does NOT show

- **Shows:** the first 10⁶ zeros of `zeros6` agree with FLINT (64-bit balls) within 4·10⁻⁹ + radius, all with exact real part ½, and the exact count N(T) agrees at the ends of each stretch and at 600,269.678 (= 10⁶).
- **Does NOT show:** anything about the truth of the Riemann hypothesis. The exact count was checked at the stretch ends, not at each zero; completeness between ends rests on the order of the table and on N. FLINT is both tool and guard. It is not an independent reproduction: its author ran it with AI assistance.
