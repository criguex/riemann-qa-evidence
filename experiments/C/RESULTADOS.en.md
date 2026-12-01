Spanish original: [RESULTADOS.md](RESULTADOS.md). Translated with AI assistance; if they differ, the Spanish original prevails.

# Test C · Results

Pre-registration: [prereg/C-mutar-el-contador.md](../../prereg/C-mutar-el-contador.md), commit `342b44d`, made before writing the counter.
Run on 2026-10-28 on a Mac (Apple Silicon), python-flint 0.6.0. An AI assistant (Claude) ran it under the direction of Cristian Guerra. Each run went through `tools/evidencia.py`; the evidence is in `evidence/C/` (`<id>.run.json`, `.out`, `.err`, `.json`).

**Declaration:** during development a smoke test of the unmutated counter was run at T = 100 (29 zeros, matched all three counts). It is not part of the results; the registered test is at T = 1000.

## Baseline

| | Counter | Rigorous FLINT | Odlyzko table | Undetermined | Guards |
|---|---|---|---|---|---|
| Unmutated | 649 | 649 | 649 | 0 | ✓ all four pass |

## Mutants

| Mutant | What was broken | Prediction | Observed | Guards that failed | Verdict |
|---|---|---|---|---|---|
| M1 | Z(t) × −1 | SURVIVED | 649 sign changes | none | ✓ **SURVIVED, as predicted** (equivalent mutant) |
| M2 | skips the Gram interval of zero 100 | KILLED by K1, K2, K4 | 648 | K1, K2, K4 | ✓ KILLED |
| M3 | 6-bit precision | KILLED by K3 | 1 change, 5,896 undetermined evaluations | K1, K2, K3, K4 | ✓ KILLED |
| M4 | θ(t) with log(2π) | KILLED by K1 or K2 | 738 | K1, K2, K4 | ✓ KILLED |
| M5 | Gram points only (k = 1) | KILLED by K1 | 605 | K1, K2, K4 | ✓ KILLED |

6 of 6 results match what was registered. WAR score: 4 of 5 mutants killed; the survivor is the predicted equivalent one.

## Unpredicted observations (recorded without interpretation)

- **M5:** counting only at Gram points misses 44 of the 649 zeros below T = 1000. How many would be missed was not in the pre-registration; it only predicted that some would be.
- **M3:** with 6 bits almost all evaluations were undetermined (5,896) instead of giving false signs: ball arithmetic warns instead of lying. That is why K3 detects it.
- **M1:** the survivor shows a real limit of these guards: all of them look at where the zeros are; none looks at the value of Z. An error that does not move the zeros cannot be seen this way; it would need a guard that compares Z(t) against a reference value.

## What this shows and what it does NOT show

- **Shows:** the four guards detect four of five errors planted in a zero counter, and the one they miss does not change the result they watch.
- **Does NOT show:** anything about the Riemann hypothesis. FLINT is both tool and guard (K1): an error shared by FLINT would not be seen here. It is not an independent reproduction.
