Translation of [prereg/TC009-d2-modelo-sin-rejilla-chica.md](../TC009-d2-modelo-sin-rejilla-chica.md), registered on 2026-11-25. Translated with AI assistance after registration; the Spanish original is the registered document and prevails.

# TC009-d2 · Counterfactual model with Schoenfeld's envelope, grid from x = 10⁴

Registered on 2026-11-25, after running `TC009-d` and before writing the d2 code. It follows the repo's B → B2 pattern: part (d) of [TC009-densidad-primos-y-monitores.md](TC009-densidad-primos-y-monitores.md) had a control that did not respond, and that part (only mutant M6) is declared **INVALID**. Done by an AI assistant (Claude) at the request of Cristian Guerra.

**Mandatory label: model; the real primes do not change.** It says nothing about the truth of RH.

## What was already seen before registering (from `evidence/TC009/TC009-d.json`)

| TC009-d pre-registration | Prediction | Observed |
|---|---|---|
| H5 (convergence) | decreasing; E₁₀₀₀₀₀ ≤ E₁₀/10 | holds |
| H6 (true ψ inside the envelope) | 0 violations | 0; max ratio 0.918 at n = 96 |
| H7 (sound model, grid 10²…10¹²) | max R < 1 | max R = 0.769 at x = 100.58 |
| M6 (false pair β = 0.75) | alert; max R ≥ 3; first alert x in [10⁶, 10¹⁰] | alert (1056 of 4000 points); max R = 4.51 at x ≈ 8.3·10¹¹; **first alert x = 100.0 (failed prediction)** |
| C-d2 (pair on the line, β = 0.5) | max R < 1 (no alert) | **alert at 1 point: R = 1.0006 at x = 100.58. The control did not respond** |

Diagnosis (after seeing the data, declared as such): at x ≈ 100 Schoenfeld's envelope leaves little room (the sound model already reaches R = 0.77), so any extra term, whatever its β, crosses R = 1 there. The alert at x ≈ 100 does not distinguish the false pair (β = 0.75) from the legitimate pair (β = 0.5): the first alert x does not measure what was meant to be measured. Part (d) as registered, for M6, is INVALID by the rule "if a control does not respond". H5, H6, H7 and C-d1 do not depend on that control and stand as they are.

## Design change (post hoc, declared)

The monitor's grid goes from 100…10¹² to **10⁴…10¹²**: x_j = 10^(4 + 8·j/3999), j = 0…3999 (4000 points). It is a decision taken after seeing that the problem is at x ≈ 100; it is not an independent prediction. Nothing else changes: same inputs, same K = 100,000, same envelope √x ln²x/(8π), same threshold R > 1, same γ′ = γ₁ (14.134725…), same sum of four zeros with the symmetry of the functional equation.

Inputs: `evidence/A/zeros1.gz`, SHA-256 `0d17d50f8b2a8bd128219ea03c8bce55d7d947ec8f27d7f56f30973c2e91bad0`; Python 3.13.18 (`/home/user/venv-rh/bin/python -I`), numpy 2.5.5. Source of the envelope: Schoenfeld (1976), Math. Comp. 30: under RH, |ψ(x) − x| < √x ln²x/(8π) for x ≥ 73.2; the theorem number is **unconfirmed** (arxiv.org and ams.org give HTTP 403 from the proxy).

## Hypotheses, control and mutants

- **H7b (sound).** Max R < 1 on the new grid. (It is known that on the old grid the maximum was at x = 100.58, which is now outside; the maximum over 10⁴…10¹² is unknown.)
- **C-d2b (control, pair on the line).** The same control: the first zero is added counted twice. **Prediction:** max R < 1 (no alert). If it alerts again, d2 is also INVALID and no d3 is done without understanding why.
- **M6b (mutant, false pair β = 0.75, zeros {0.75 ± iγ₁, 0.25 ± iγ₁}).** **Prediction:** alert (**KILLED**); max R ≥ 3; first alert x in [10⁷, 10¹⁰]. Reason (hand calculation): the pair's maximum amplitude is ≈ 0.141·x^0.75 and it exceeds the envelope only if 3.55·x^0.25 > ln²x, that is x ≳ 7·10⁷; with the sound model below R ≈ 0.3 in this region (assumption), the crossing comes somewhat earlier.
- **β sweep (new, informative).** For β ∈ {0.55, 0.6, 0.75, 0.9}, the same false pair {β ± iγ₁, (1 − β) ± iγ₁}. **Prediction:** β = 0.55 and 0.6 do not alert anywhere on the grid (the ratio of the amplitude to the envelope at 10¹² is ≈ 0.02 and 0.07, hand calculation); β = 0.75 and 0.9 alert; the first alert x for β = 0.9 is smaller than that for β = 0.75. Expected reading: at these heights, with a single pair, the envelope only sees large departures from the critical line.

## What is done with the result

It is published as is, with the figures and the file. The thresholds do not change after seeing the data. This test only says how a finite sum of the explicit formula behaves against Schoenfeld's envelope. **The real primes do not change.** It says nothing about the truth of RH and it is not an independent reproduction.

## Evidence kept

`evidence/TC009/TC009-d2.{run.json,out,err}` and `TC009-d2.json`.
