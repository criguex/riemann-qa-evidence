Spanish original: [RESULTADOS.md](RESULTADOS.md). Translated with AI assistance; if they differ, the Spanish original prevails.

# TC004 · Results: the Lehmer pair 6709–6710 and the coarse grid

Pre-registration: [prereg/TC004-par-de-lehmer-malla-gruesa.md](../../prereg/TC004-par-de-lehmer-malla-gruesa.md), commit `2d93465`, made before writing the scanner. Script: [escaner.py](escaner.py), commit `187c923`, SHA-256 `3d22b7526b842800…` (in full in each receipt), made before running.
Run on 2026-11-25 in a Linux x86_64 cloud container, Python 3.13.18, python-flint 0.9.0 (FLINT 3.6.0), 128 bits, mpmath 1.4.1 for G2. An AI assistant (Claude) ran it at Cristian Guerra's request, with `tools/evidencia.py`; receipts and outputs in `evidence/TC004/` (`TC004-principal`, `TC004-control`, `TC004-base`, `TC004-M1` … `TC004-M6`; all with `cambios_sin_commit: false`).

The gap of the pair (0.0376984977261401884, R0/H1) is cited, not repeated as a hypothesis. In this test, FLINT's midpoints give 7005.062866174920581 and 7005.100564672646721 (`TC004-principal.json`), difference 0.03769849772614.

## Declarations

- **Already seen before registering:** FLINT's list of zeros 6690–6729 and N(7003) = 6707, N(7008) = 6711, to choose the windows. Z(t) had not been evaluated.
- **Smoke test of the scanner**, on a window that is not the registered one ([7100, 7103], zeros 6815–6818): steps 0.3 and 0.07 offset 0, mutant M4, and G2 with and without the θ mutant. Everything responded without error; the test's windows were not looked at.
- **H6 (isolation of the balls) without its own receipt:** the pre-registration asked for disjoint balls with a gap between 0.0376 and 0.0378. The midpoint gap does come from the receipt (0.0376985); the ball radius was not saved in the output. R0 measured the gap with ± 6.8·10⁻²⁸. Unconfirmed in this test.
- C3 is evaluated with the run of mutant M3 (same θ check).

## Hypotheses

Main window [7003, 7008], 5 steps × 20 offsets = 100 configurations; zeros in the window: 6708 (7004.0437), 6709, 6710, 6711 (7006.7397).

| | Registered prediction | Observed | Verdict |
|---|---|---|---|
| H1 · which ones miss | miss the pair: 0 (h 0.01), 5 (0.05; j = 1…5), 12 (0.1; j = 1…12), 16 (0.2; j = 0…6 and 11…19), 18 (0.5; j = 0…2 and 5…19); 51 of 100; in each, difference 2 and G4 flags 6709 and 6710 | exactly those sets of j; 51 of 100; in the 51, difference 2 and not located = [6709, 6710]; in the remaining 49, difference 0 | ✓ holds |
| H2 · the guard does not go quiet | G1 fails in 51 of 51 with a miss; no false alarms | G1 fails if and only if G4 fails, in all 100 | ✓ holds |
| H3 · control window [7016, 7021] (minimum gap ≈ 0.647) | 100 of 100 PASS | 100 of 100 PASS (0 misses, no step) | ✓ holds |
| H4 · determination | 0 undetermined evaluations | 0 in the 200 configurations | ✓ holds |
| H5 · θ against `mpmath.siegeltheta` | 22 of 22 within radius + 10⁻²⁰ | 22 of 22 | ✓ holds |
| H6 · isolation | disjoint balls, gap in [0.0376; 0.0378] | midpoint gap 0.0376985; disjointness without a receipt | partial (see declarations) |

Measured fraction of offsets that miss the pair: h = 0.01 0 %; 0.05 25 %; 0.1 60 %; 0.2 80 %; 0.5 90 %. The plan's scenario 1 step of 0.05 misses the pair at 5 of 20 offsets (j = 1…5); with offset 0 (points at 7005.05 and 7005.10) it sees it.

## Controls

| | What was tested | Prediction | Observed | Verdict |
|---|---|---|---|---|
| C1 | fine grid h = 0.01 | 20 of 20 PASS | 20 of 20 | ✓ |
| C2 | guard awake: h = 0.2, j = 0 | G1 FAILS, difference 2 | 2 changes seen of 4; G1 and G4 fail (not located 6709, 6710) | ✓ |
| C3 | G2 with mutant θ (log 2π) | fails at ≥ 20 of 22 points | 22 of 22 | ✓ |

## Mutants (WAR)

Baseline (h = 0.01, j = 0, main window): PASS, 4 changes of 4 expected, G1 to G4 pass.

| Mutant | What was broken | Prediction | Observed | Guards that failed | Verdict |
|---|---|---|---|---|---|
| M1 | h = 0.2, j = 0 | KILLED by G1 and G4 | 2 changes of 4 | G1, G4 | ✓ KILLED, as predicted |
| M2 | undetermined taken as positive | SURVIVED (equivalent here) | 4 of 4; 0 undetermined | none | ✓ SURVIVED, as predicted: equivalent in this window; a blind spot if an undetermined value appeared |
| M3 | θ with log 2π | KILLED by G2 (no prediction for G1) | 4 of 4 changes | only G2 (22 of 22 points) | ✓ KILLED by G2 |
| M4 | only counts changes from + to − | KILLED by G1 | 2 of 4 | G1, G4 (not located 6709 and 6711) | ✓ KILLED |
| M5 | discards the last cell | SURVIVED (equivalent) | 4 of 4 | none | ✓ SURVIVED, as predicted (there are no zeros in [7007.99; 7008]) |
| M6 | the guard uses b′ = 7008.5 | KILLED by G1 (false alarm) | N(b′) − N(a) = 5, 4 changes | G1 | ✓ KILLED |

WAR score: 4 of 6 mutants killed; the 2 survivors are the predicted equivalents (M2, M5). Exit codes: base 0, M1 1, M2 0, M3 1, M4 1, M5 0, M6 1. 6 of 6 match what was registered.

## Unpredicted observations (without interpretation)

- **M3:** with the wrong θ, G1 and G4 do **not** see it: it counts 4 of 4 and locates all zeros. Only G2 catches it (the comparison of θ against mpmath). For these guards, which look at where the zeros are, an error in the phase that does not change the sign of Z (here Z ends up multiplied by cos δ(t), which does not change sign in the window) gets through. It was not measured in other windows.
- **M4:** besides G1, G4 flags 6709 and 6711 as not located: it misses the crossings from − to +, so the pair is not the only one affected.
- The fraction of offsets that miss the pair matches 1 − w/h only approximately (w = 0.0377: 25 % vs 24.6 % at h = 0.05; 62 % vs 60 % at h = 0.1): the discrete spread of 20 offsets decides it, and the exact rule predicted it.

## What this shows and what it does NOT show

- **Shows:** a sign-change grid skips the Lehmer pair 6709–6710 when no point falls between them, and this depends on the offset: with h = 0.05 it is missed at 5 of 20 offsets, with h = 0.5 at 18 of 20, and with h = 0.01 never. Whenever it was missed, the exact N(b) − N(a) guard detected it (51 of 51), with no false alarms. In a window without close pairs no step up to 0.5 misses zeros. The guards killed 4 of 6 mutants; the other 2 are equivalent here.
- **Does NOT show:** anything about the Riemann hypothesis. It is a 5-unit window near t ≈ 7005; it does not generalize to other heights. FLINT is both tool and guard (G1, G4); an error shared by FLINT would not be seen. It is not an independent reproduction: its author ran it with AI assistance.
