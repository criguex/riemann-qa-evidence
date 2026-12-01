Spanish original: [RESULTADOS.md](RESULTADOS.md). Translated with AI assistance; if they differ, the Spanish original prevails.

# TC-006 · π(x) against li(x) and Schoenfeld's bound · Results

> **Note of 2026-11-25 (F1):** the from-memory figures and sources of this test were later confirmed at the original source, except those still noted as pending. See [F1](../F1/RESULTADOS.en.md).

Pre-registration: [prereg/TC006-pi-contra-li.md](../../prereg/TC006-pi-contra-li.md), commit `e000b9e`, made before writing the code.
Code committed before running: `5740fb5`. Run on 2026-11-25 by an AI assistant (Claude) at Cristian Guerra's request, with `tools/evidencia.py` (receipts in `evidence/TC006/`, all with `cambios_sin_commit: false`).
Environment: Linux x86_64 container (kernel 6.18.44), Xeon 2.30 GHz, 2 threads, `nice -n 10`; rustc 1.97.0, Python 3.13.18, python-flint 0.9.0 (FLINT 3.6.0), mpmath 1.3.0, numpy 2.5.5.

This is the **numerical** part. The formal part is BLOCKED (DEF-02): proving in Lean that RH implies the bound is not possible today. Nothing here proves RH.

## Declarations

- **Unregistered smoke tests:** (1) the Rust program with 10 points up to 10⁹ (it matched the known π of 10, 100, … 10⁹); (2) the full script with points ≤ 10⁹ and caps of 10⁹ (30 s; the 6 hypotheses and the 4 controls passed). I saw those results before the registered run; nothing was changed afterwards.
- **Declared deviation:** the installed mpmath is 1.3.0, not 1.4.1 as the brief said (already noted in the pre-registration).
- Sieve cap: 10¹¹, as registered (the reduction rule was not needed: 55.5 s). Lucy went up to 10¹². The 7 points above 10¹¹ (137,438,953,472; 2·10¹¹; 274,877,906,944; 5·10¹¹; 549,755,813,888; 10¹² − 1; 10¹²) have **a single algorithm** plus the from-memory table for 10¹².
- Points: 96 (`experiments/TC006/puntos.txt`, SHA-256 in the receipt). Integer x only. The bound was tested on integers; it was not tested on real x between integers.
- The table of π(10^k) used in H2 comes from the **assistant's memory**, not from an open source: OEIS A006880 and arXiv do not respond from the container (HTTP 000). **Unconfirmed** against an external source. That it matches the computation is consistency, not independent verification.
- Schoenfeld's unconditional bound for 2657 ≤ x ≤ 1.101·10²⁶ is cited from https://arxiv.org/pdf/2109.02249 and from the brief; **unconfirmed in this session**.

## Hypotheses

| | Registered prediction | Observed | Verdict |
|---|---|---|---|
| H1 · two algorithms | sieve = Lucy where they overlap | 89 overlapping points (x ≤ 10¹¹), 0 discrepancies. Sieve 55.5 s, Lucy 2.7 s | **PASS** |
| H2 · from-memory table | π(10^k) = table, k = 1…12 | 12 of 12 match (π(10¹²) = 37,607,912,018; π(10¹¹) = 4,118,054,813) | **PASS** (source: memory, unconfirmed) |
| H3 · Schoenfeld on P | 0 violations, x ≥ 2657 | 69 points, 0 violations, 0 undetermined. Maximum ratio \|π − li\|/bound = 0.972 at x = 2658; at 10¹² it is 0.0348 | **PASS** |
| H4 · dense Schoenfeld | 0 violations on 2657 ≤ x ≤ 10⁶ | 997,344 integers, 0 violations, 0 undetermined (29.4 s) | **PASS** |
| H5 · threshold | the largest x < 2657 that violates is 2656 | 2656 (ratio 1.0187); 1,222 integers from 2 to 2656 do not end up in «satisfies» (they violate, or stay undetermined; the extremes shown violate) | **PASS** |
| H6 · the plan's form (√x ln x) | 0 violations on P and on 3 ≤ x ≤ 10⁶ | 0 violations, 0 undetermined | **PASS** |

Key values (from `evidence/TC006/tc006.json`): π(10^k) for k = 1…12 = 4; 25; 168; 1229; 9592; 78498; 664579; 5761455; 50847534; 455052511; 4118054813; 37607912018. At every tested point π(x) < li(x) (negative difference); at x = 10¹², π − li = −38,262.80….

## Controls

| Control | Prediction | Observed | Responds |
|---|---|---|---|
| C1 · envelope x^0.3 | at least 1 violation on P | 89 of 96 points violate; the first at x = 10 | yes |
| C2 · synthetic | 1.0001×bound: violates; 0.9999×: satisfies; ball containing the bound: undetermined | violates / satisfies / undetermined | yes |
| C3 · FLINT's li against mpmath | difference ≤ 10⁻³⁰·li + radius on all of P | 0 bad points of 96 | yes |
| C4 · numpy (third sieve) | = Rust and Lucy for x ≤ 10⁸ | 67 points, 0 discrepancies | yes |

## WAR mutants

Run with points ≤ 10⁹ (receipts `TC006-<mutante>.run.json`). KILLED = some guard fails.

| Mutant | Prediction | Observed | Guards that failed | Verdict |
|---|---|---|---|---|
| MS1 · sieve misses the first odd number of each segment | KILLED by H1, H2, C4 | first disagreement at x = 8,388,608 (564,161 vs 564,163); π(10⁷) = 664,577 | H1, H2, C4 | **KILLED**, as predicted |
| ML1 · Lucy counts 1 as prime | KILLED by H1, H2, C4 | Lucy gives 3 where it should give 4 at x = 10 | H1, H2, H3, C4 | **KILLED**; H3 also fell (not predicted: the wrong π near 2657 changes the bound's verdict) |
| MB1 · 1/(8π) → 1/(80π) | KILLED by H3 | violations at x = 2657… ; H4 with 997,344 violations | H3, H4 | **KILLED**, as predicted (H4 too, not listed) |
| ML2 · Li = li − li(2) in FLINT | KILLED only by C3; H3, H4, H6 survive | H3, H4 and H6 stay PASS; C3 fails at 74 points; H5 fails (largest x that violates = 1446) | C3, H5 | **KILLED**, as predicted; H5 was an unpredicted guard |

WAR score: 4 of 4 killed, 0 survivors. Blind spot confirmed: Schoenfeld's bound alone (H3, H4, H6) does not tell li from Li, because the offset of 1.045 is small compared with the bound. C3 (another tool) catches it and, as a side effect, H5 (the threshold changes).

## Unpredicted observations (without interpretation)

- C1: the x^0.3 envelope already fails at x = 10 and not «from x ≈ 10⁴» as I assumed when registering; it is enough that it fails somewhere.
- The ratio |π − li|/bound drops from 0.97 (x ≈ 2658) to 0.24 at x ≥ 10⁶ and to 0.029 at its minimum (x = 2·10¹¹): in the tested range the bound has a lot of margin for large x.
- The 1,222 integers below 2657 that do not satisfy the bound are a fact about the range, not a finding about RH.
- The bound was tested on integers; π − li is always negative at the 96 points, so the other sign is not seen (expected in this range; see Littlewood's theorem, not formalized).

## What this shows and what it does NOT show

- **Shows:** at the 96 points (up to 10¹²) and at all integers 2657 ≤ x ≤ 10⁶, |π(x) − li(x)| < √x·ln x/(8π); two independent algorithms give the same π(x) up to 10¹¹; the comparator detects a tightened bound, a wrong π and a shifted li.
- **Does NOT show:** anything about the truth of the Riemann hypothesis. Schoenfeld's bound is a theorem conditional on RH (and unconditional in that range thanks to zero verification): seeing that it holds on a finite range does not extend it. It is not an independent reproduction: FLINT computes li and is also a guard (C3 uses mpmath as a cross-check). The agreement with the table of π(10^k) is against the assistant's memory, unconfirmed.
