Spanish original: [RESULTADOS.md](RESULTADOS.md). Translated with AI assistance; if they differ, the Spanish original prevails.

# TC010 · Results

> **Note of 2026-11-25 (F1):** the from-memory figures and sources of this test were later confirmed at the original source, except those still noted as pending. See [F1](../F1/RESULTADOS.en.md).

Pre-registration: [prereg/TC010-miller-rabin-y-cota-de-bach.md](../../prereg/TC010-miller-rabin-y-cota-de-bach.md), commit `8509223`, made before writing the Rust program and the Python script.
Run on 2026-11-25 in a Linux x86_64 container (4 shared vCPU; Rust with 2 threads and `nice -n 10`), rustc/cargo 1.97.0 (standard library only), Python 3.13.18 (`-I`), gmpy2 2.2.1, python-flint 0.9.0 (FLINT 3.6.0), numpy 2.5.5, sympy 1.14.0. An AI assistant (Claude) ran it at Cristian Guerra's request. Four runs with `tools/evidencia.py`, clean tree (`cambios_sin_commit` = false); evidence in `evidence/TC010/` (`TC010-a`, `-a7`, `-b`, `-c`; `sweep_2e32_ge3.tsv`, `sweep_1e7_ge3.tsv`, `TC010-b.json`, `TC010-c.json`). The Rust binary and its source are hashed as inputs of the receipt.

Bach's bound is conditional on GRH. Here only a finite range of integers is checked. None of this says anything about RH or GRH.

## Declarations

- **Unregistered smoke test:** the same Rust program with limit 10⁸ (3.3 s); results written in «Already seen» of the pre-registration (maximum 7 at 25,326,001, 0 violations). The 2³² range came from there.
- **No deviations** from what was registered in range, bound or code. The committed code is the smoke test's plus the Python script.
- **Sources unconfirmed in this session:** OEIS A014233, Bach 1990, Wikipedia: oeis.org, ams.org and wikipedia give HTTP 403 from the proxy. The «from memory» figures (11 at 3215031751; π(2³²) = 203,280,221; the five pseudoprimes) were checked here by computation; that they are OEIS's remains **unconfirmed**.

## Hypotheses

Sources: `TC010-a.out` (sweep up to 2³², 250 s), `TC010-a7.out` (up to 10⁷), `TC010-b.json`, `TC010-c.json`.

| Hypothesis | Registered prediction | Observed | Verdict |
|---|---|---|---|
| H1 · a ≤ 2 ln² n, every odd composite n < 2³² | 0 violations | 0 violations in 1,944,203,427 odd composites; the Python check up to 10⁷ also gives 0 | ✓ holds |
| H2 · maximum of the smallest witness | 11, first n = 3,215,031,751 | 11 at n = 3,215,031,751 (a single n with w = 11) | ✓ |
| H2 · maximum of the ratio w/(2 ln² n) | 0.207134 at n = 9 | 0.207134 at n = 9, a = 2 | ✓ |
| H3 · odd primes < 2³² | 203,280,220 | 203,280,220 | ✓ (π(2³²) = 203,280,221 from memory, unconfirmed) |
| H3 · odd primes < 10⁷ | 664,578 | 664,578 in Rust, in Python and with `sympy.primepi(10⁷ − 1) − 1` | ✓ |
| H4 · independent Python = Rust up to 10⁷ | 0 differences | 0 differences in the list of 162 pairs (n, w ≥ 3), in the histogram and in the counts | ✓ |
| H5 · five pseudoprimes | composite; k ≥ 1, 4, 9, 12, 13; w ≤ 2 ln² n | all five composite; k = 1, 4, 11, 12, 13; w = 3, 11, 37, 14, 22; all w ≤ 2 ln² n | ✓ |

Histogram of the smallest witness for n < 2³² (`TC010-a.out`): a = 2: 1,944,201,113; a = 3: 2,210; a = 5: 98; a = 7: 5; a = 11: 1. Up to 10⁷: a = 2: 4,335,259; a = 3: 155; a = 5: 7 (maximum 5 at n = 1,373,653). In total 2,314 odd composites up to 2³² have w ≥ 3 (`sweep_2e32_ge3.tsv`).

H5 by number (`TC010-c.json`; the ratio is w/(2 ln² n), computed from the JSON values):

| n | Factorization (FLINT) | k prime bases | Smallest witness w | 2 ln² n | w/(2 ln² n) |
|---|---|---|---|---|---|
| 2047 | 23 · 89 | 1 | 3 | 116 | 0.026 |
| 3215031751 | 151 · 751 · 28351 | 4 | 11 | 958 | 0.012 |
| 3825123056546413051 | 149491 · 747451 · 34233211 | 11 | 37 | 3,662 | 0.010 |
| 318665857834031151167461 | 399165290221 · 798330580441 | 12 | 14 | 5,858 | 0.0024 |
| 3317044064679887385961981 | 1287836182261 · 2575672364521 | 13 | 22 | 6,376 | 0.0035 |

The factorizations of the first three match what was predicted from memory; those of the last two were not predicted.

## Controls

| Control | Prediction | Observed | Verdict |
|---|---|---|---|
| C1 · Rust list with one pair altered | 1 difference, at that n | index 2 (n = 4033): 1 difference, at n = 4033 | ✓ the comparator responds |
| C2 · bound 0.05·ln² n | violations, the first at n = 9 | 178 violations up to 10⁷; first at n = 9 | ✓ the check responds |
| C3 · oracle | sieve = `fmpz.is_prime` on odd numbers < 10⁵ | 0 differences; the five pseudoprimes: `is_prime` = False | ✓ |
| C4 · Rust sieve = numpy sieve | same count | 664,578 in both (H3, H4) | ✓ |

## Miller–Rabin mutants (oracle: sieve for odd n < 10⁵ and `fmpz.is_prime` for the five pseudoprimes)

| Mutant | Prediction | Observed | Verdict |
|---|---|---|---|
| REF · all bases 2 ≤ a ≤ ⌊2 ln² n⌋ | PASS | 0 errors for n < 10⁵ and 0 on the five | **PASS** |
| MA · base 2 only | KILLED; first failure n = 2047 | first failure 2047; 16 errors for n < 10⁵; fails the 4 large pseudoprimes | **KILLED** |
| MB · first 12 bases | KILLED by 318665857834031151167461; 0 errors for n < 10⁵ | 0 errors < 10⁵; fails 318665857834031151167461 and 3317044064679887385961981 | **KILLED** |
| MC · first 13 bases | KILLED by 3317044064679887385961981 | fails only that one | **KILLED** |
| MD · first 4 bases | KILLED by 3215031751 | 0 errors < 10⁵; fails 3215031751 and the other three large ones | **KILLED** |
| ME · Fermat base 2 | KILLED; first failure n = 341 | first failure 341; 78 errors < 10⁵; fails 4 large ones | **KILLED** |
| MF · without the squaring loop | KILLED; first failure n = 5 | first failure 5; 4,783 primes misclassified < 10⁵ | **KILLED** |
| MG · bases a ≤ ln² n | SURVIVED | 0 errors on the whole set | **SURVIVED** |
| MH · bases a ≤ ln n | no firm prediction | 0 errors | **SURVIVED** |
| MI · first 14 bases (up to 43) | no firm prediction | 0 errors | **SURVIVED** |

Score: 6 of 6 mutants that should die died; 3 survived (one predicted, two without a firm prediction). The three survivors are classified as a **blind spot of the test set, not a Miller–Rabin bug**: in this set (odd numbers < 10⁵ and five pseudoprimes) no element needs a base larger than ln n or base 43. The bound 2 ln² n is loose on this set (for the five pseudoprimes the ratio w/(2 ln² n) is between 0.0024 and 0.026); telling MH from REF would require a composite whose smallest witness exceeds ln n, and Bach's bound does not promise that none exists (it only gives the upper cap under GRH). MC dies and MI does not because of the 3317… pseudoprime: it is inferred that base 43 is a witness for it (not measured separately).

## Unpredicted observations (without interpretation)

- 3825123056546413051 passes the first 11 bases, not just the 9 of the from-memory figure (the prediction was a lower bound).
- Two smallest witnesses are composite numbers: 14 (for 318665857834031151167461) and 22 (for 3317044064679887385961981); the other three (3, 11, 37) are prime. Nothing was predicted about whether the smallest witness is prime.
- The two largest pseudoprimes have the form k·(2k − 1): 399165290221 · 798330580441 (798330580441 = 2·399165290221 − 1) and 1287836182261 · 2575672364521 (2575672364521 = 2·1287836182261 − 1).
- Up to 2³², 99.9999 % of odd composites have smallest witness 2 (1,944,201,113 of 1,944,203,427).

## What this shows and what it does NOT show

- **Shows:** among odd composites below 2³² the smallest Miller–Rabin strong witness never exceeds 11 and the ratio to 2 ln² n never exceeds 0.2071 (at n = 9); the maximum in the range is the pseudoprime 3215031751. The five known strong pseudoprimes are composite, have the stated k, and their smallest witnesses are far below 2 ln² n. A trivial oracle (sieve or `fmpz.is_prime`) kills the mutants «base 2 only», «12 bases», «13 bases», «4 bases», «Fermat» and «no loop».
- **Does NOT show:** anything about RH or GRH. It does not confirm Bach's bound (conditional on GRH, for all n): it only checks it on a finite range. It does not say that 12 or 13 bases are safe in general (the 12- and 13-base pseudoprimes are counterexamples for those sets). It is not an independent reproduction: gmpy2 and FLINT are both tool and guard, and the same author wrote the Rust and Python implementations.
