Translation of [prereg/TC004-par-de-lehmer-malla-gruesa.md](../TC004-par-de-lehmer-malla-gruesa.md), registered on 2026-11-25. Translated with AI assistance after registration; the Spanish original is the registered document and prevails.

# TC004 · The Lehmer pair 6709–6710 and the coarse mesh of a sign-change scanner

Registered on 2026-11-25, before writing the scanner and before evaluating Z(t) on any mesh.

AI use: the pre-registration, the predictions and the scripts are written by an AI assistant (Claude) at the request of Cristian Guerra. It corrects TC-004 according to [REVISION.md](../../plan-externo/v1.0/REVISION.md), DEF-05: the plan says "spacing Δt ≈ 0.00018"; the real gap is **0.03769849772614…** (R0/H1, [results](../../experiments/R0/RESULTADOS.md): γ₆₇₀₉ = 7005.0628661749205813…, γ₆₇₁₀ = 7005.1005646726467215…, ± 6.8·10⁻²⁸). That value is cited, not posed again as a hypothesis. What is tested here is something else: **when a coarse sign-change mesh skips the pair, and whether the count guard N(b) − N(a) always detects it**.

## The verifier under test and its guard

- **Scanner (the one under test):** evaluates Z(t) = Re(e^{iθ(t)} ζ(½ + it)), θ(t) = Im lgamma(¼ + it/2) − (t/2)·log π, with FLINT balls (python-flint 0.9.0, FLINT 3.6.0, 128 bits), at the points t = a + o + k·h ≤ b, and counts the pairs of consecutive points with opposite sign. A point whose ball contains 0 is **undetermined**: it is counted and reported; the scanner does not compare across it and does not guess its sign.
- **Guards:**
  - **G1 · count:** sign changes = exact N(b) − N(a), with `arb.zeta_nzeros` at integer a and b (radius 0).
  - **G2 · θ:** |θ_FLINT − `mpmath.siegeltheta`| ≤ ball radius + 10⁻²⁰ (mpmath with 40 digits) at 22 points: t = a + 0.25·j, j = 0…20, and t = 14.134725.
  - **G3 · determination:** no undetermined evaluation.
  - **G4 · location:** each of the N(b) − N(a) zeros that FLINT gives (`acb.zeta_zeros`) falls between two points of opposite sign. It serves to say which one was lost.
- A result is PASA (PASS) if G1, G3 and G4 pass (G2 is evaluated separately, once per run).

## Windows and meshes

- **Main window:** [a, b] = [7003, 7008]. From the list of zeros 6690–6729 the assistant already saw (declared below), it contains γ₆₇₀₈ (≈ 7004.04), γ₆₇₀₉, γ₆₇₁₀ and γ₆₇₁₁ (≈ 7006.74); N(b) − N(a) = 4. The other zeros are more than 1.0 apart: only the Lehmer pair can be lost with h ≤ 0.5.
- **Control window, without close pairs:** [a, b] = [7016, 7021]; it contains γ₆₇₂₂ … γ₆₇₂₆, N(b) − N(a) = 5, minimum gap between neighbors ≈ 0.647 (> 0.5 = the largest step).
- **Steps:** h ∈ {0.01; 0.05; 0.1; 0.2; 0.5}. Step 0.05 is the one in scenario 1 of the plan.
- **Offsets:** o = j·h/20, j = 0 … 19 (20 per step; 100 configurations per window). The points are built in exact decimal and passed to `arb` from text.

## Seen before registering (declared)

- FLINT's list of zeros 6690–6729 (heights with 15 digits and consecutive differences) and N(7003) = 6707, N(7008) = 6711, to choose the windows. Z(t) has not been evaluated at any point.
- From R0: γ₆₇₀₉, γ₆₇₁₀ and their gap (above). From test C: the counter works with Hardy's Z and balls, and M5 (Gram points only) loses zeros.

## Prediction rule

A pair of zeros separated by w = 0.0377 is **lost** by a mesh of step h if and only if **no mesh point falls in [γ₆₇₀₉, γ₆₇₁₀]**: both zeros end up in the same cell, Z does not change sign between the two ends of the cell and the scanner sees nothing. If a point falls between them, the scanner sees both changes. With the R0 values (exact decimal, without evaluating Z), the rule gives, for the main window with a = 7003:

| h | offsets j that lose the pair (of 20) |
|---|---|
| 0.01 | none (0) |
| 0.05 | j = 1, 2, 3, 4, 5 (5) |
| 0.1 | j = 1 … 12 (12) |
| 0.2 | j = 0 … 6 and 11 … 19 (16) |
| 0.5 | j = 0, 1, 2 and 5 … 19 (18) |

(With h = 0.01 > w = 0.0377 no cell with both zeros fits; the fraction of offsets that lose the pair is ≈ 1 − w/h when h > w.)[^f30]

## Hypotheses

- **H1 · which ones are lost.** In the main window, the set of configurations (h, j) with G1 in FALLA (FAIL) is **exactly** the one in the table above (0 + 5 + 12 + 16 + 18 = 51 of 100). In each one, N(b) − N(a) − changes = 2 and G4 points to γ₆₇₀₉ and γ₆₇₁₀ as the ones not located. In the other 49, the difference is 0.
- **H2 · the guard does not stay quiet.** Every configuration in which the pair is lost (G4 points to γ₆₇₀₉ and γ₆₇₁₀) has G1 in FALLA: 51 of 51 (no false negatives). No configuration with complete G4 has G1 in FALLA (no false alarms).
- **H3 · control window.** In the control window, all 100 configurations PASS (0 losses), because the minimum gap (≈ 0.647) exceeds the largest step.
- **H4 · determination.** 0 undetermined evaluations in the 200 configurations (no mesh touches a zero closer than 128 bits can resolve). If any appears, it is reported which one and the result of that configuration is not interpreted.
- **H5 · θ.** G2 passes at the 22 points (|Δθ| ≤ radius + 10⁻²⁰).
- **H6 · isolation of the pair.** `acb.zeta_zeros(6709, 2)` gives two disjoint balls with a gap between 0.0376 and 0.0378 (it confirms R0; it is not a new hypothesis about the value).

## Controls (if they do not respond, that part is INVALID)

- **C1 · fine mesh.** With h = 0.01 (all 20 offsets) the pair is always seen: 20 of 20 PASS in the main window.
- **C2 · guard awake.** The configuration h = 0.2, j = 0 (pair lost by the rule) must give G1 in FALLA with difference 2. If G1 passes, the guard is asleep.
- **C3 · G2 is not blind.** With a mutant θ (log 2π instead of log π) G2 must fail at at least 20 of the 22 points.

## Mutants of the scanner and of the guard (WAR)

Each mutant is run in isolation, in the main window with h = 0.01 and j = 0 (baseline: PASS with G1…G4), except M1. KILLED = the mutant changes the verdict with respect to the baseline (some guard fails where the baseline passes).

| Mutant | What is broken | Prediction |
|---|---|---|
| M1 | h = 0.2 with j = 0 (the plan's coarse mesh: the pair is lost) | KILLED by G1 (difference 2) and G4 |
| M2 | An undetermined point is taken as positive sign (instead of being reported) | SURVIVED: in this window there are no undetermined points (H4), the mutant is equivalent here; it is a blind spot of the guard set if one appeared |
| M3 | θ with log(2π) instead of log π | KILLED by G2 (certain); G1 is not predicted |
| M4 | The scanner only counts changes from + to − (not those from − to +) | KILLED by G1 (it counts half: 2 of 4) |
| M5 | The scanner discards the last cell [b − h, b] | SURVIVED: there are no zeros in [7007.99, 7008]; equivalent here |
| M6 | The guard uses b′ = 7008.5 in N(b′) − N(a) (it counts γ₆₇₁₂ ≈ 7008.11) | KILLED by G1 (gives 5 ≠ 4: a false alarm on a case that should pass) |

## What is done with the result

- Each prediction is reported as is; if the loss rule does not match what is measured in some configuration, the configuration is published and the rule is not changed. Survivors are published and classified (equivalent or blind spot).
- The steps, offsets and windows are not changed after seeing data.
- What it says: a fine mesh (0.01) or a count guard with exact N detects the pair; a 0.05 mesh loses it for a fraction of the offsets. It says nothing about the truth of RH.

## Evidence kept

`evidence/TC004/`: one receipt from `tools/evidencia.py` per run (main window, control window, baseline and each mutant), with the JSON output of each configuration.

[^f30]: Erratum, noted after registration: the Spanish original says «h = 0,01 > w = 0,0377» and this translation keeps it; it should be «<» (0.01 is smaller than 0.0377, which is why no cell holds both zeros). The original is not edited. See F30 in [FINDINGS.md](../../FINDINGS.md) ([English](../../FINDINGS.en.md)).
