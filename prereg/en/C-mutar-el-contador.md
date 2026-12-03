Translation of [prereg/C-mutar-el-contador.md](../C-mutar-el-contador.md), registered on 2026-10-28. Translated with AI assistance after registration; the Spanish original is the registered document and prevails.

# Test C · Mutating our zero counter (WAR Paradigm)

Registered on 2026-10-28, before writing the counter and before running it.

## The verifier under test

Our own counter (`experiments/C/contador.py`) that counts the zeros of ζ on the critical line up to T = 1000 by sign changes of Hardy's Z function, Z(t) = Re(e^{iθ(t)} ζ(1/2 + it)), with θ(t) = Im log Γ(1/4 + it/2) − (t/2) log π, evaluated with FLINT balls (python-flint 0.6.0) at the Gram points g₋₁ … and at k = 8 subpoints inside each Gram interval.

## The guards (what must notice)

- **K1 · rigorous count:** the number of sign changes equals FLINT's `arb.zeta_nzeros(T)`.
- **K2 · table:** the number of sign changes equals the number of Odlyzko `zeros1` zeros below T.
- **K3 · precision:** no evaluation of Z gives a ball that contains 0 (undetermined sign).
- **K4 · location:** every Odlyzko zero below T falls inside an interval where the counter saw a sign change.

Baseline (not mutated): all four guards pass. If the baseline does not pass, C stops and the counter is fixed before mutating.

## Mutants and prediction (a single thing broken in each)

| Mutant | What is broken | Prediction |
|---|---|---|
| M1 | Z(t) changes sign at every t (it is multiplied by −1) | **SURVIVED**: the zeros do not move; it is an equivalent mutant for this counter |
| M2 | The Gram interval that contains zero number 100 is skipped | **KILLED** by K1, K2 and K4 |
| M3 | Precision of 6 bits instead of 64 | **KILLED** by K3 |
| M4 | θ(t) uses log(2π) instead of log π | **KILLED** by K1 or K2 (the sign pattern changes) |
| M5 | k = 1: only the Gram points are evaluated (the "Gram law") | **KILLED** by K1: the Gram law fails before T = 1000 and zeros are lost |

## What is done with the result

PASS (baseline) and KILLED / SURVIVED per mutant are reported, with the guard that saw it. A mutant that survives without being predicted is published as a finding (a blind spot of the guards). The predictions are not changed after running.

## What this does NOT show

Nothing about the Riemann hypothesis. It measures whether the guards of a zero counter detect planted errors. FLINT is both tool and guard (K1): an error shared by FLINT would not be detected here.
