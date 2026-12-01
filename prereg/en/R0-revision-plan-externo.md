Translation of [prereg/R0-revision-plan-externo.md](../R0-revision-plan-externo.md), registered on 2026-11-25. Translated with AI assistance after registration; the Spanish original is the registered document and prevails.

# Test R0 · The figures in external plan v1.0, against FLINT and Odlyzko's table

Registered on 2026-11-25, before writing the checking script and before computing any of the values below.

AI use: this pre-registration, the predictions and the script are written by an AI assistant (Claude, cloud session) at the request of Cristian Guerra. The predictions come from the assistant's memory and from web searches on Nov 25, 2026; that is why they are put to the test and not taken as true.

## What is checked

On Nov 25, 2026, Cristian delivered a test plan in English (*Comprehensive Verification & QA Test Plan: Riemann Hypothesis…*, v1.0), with the Python script that generates it. Origin of the text: **unconfirmed** (the message that comes with it says «He generado el archivo Markdown completo…», "I have generated the complete Markdown file…"). Before executing the plan, its figures are checked. A plan with made-up data produces tests that measure something else.

## Fixed inputs

- Plan: `plan-externo/v1.0/riemann_hypothesis_test_suite.md`, SHA-256 `77622e2c1ce9badedcc7b67b183ab86e01942443eff4e68e8efef61e822c395c` (16,273 bytes), regenerated with `plan-externo/v1.0/generar_plan.py` (SHA-256 `b0632515aac2015e78f316a045173dbbf3d639c3e0a3575910ae0586da194f32`), a copy of the script pasted in the chat (it was pasted four times; the first copy was fixed).
- Table: Odlyzko `zeros1.gz`, already in the repo (`evidence/A/zeros1.gz`, SHA-256 `0d17d50f8b2a8bd128219ea03c8bce55d7d947ec8f27d7f56f30973c2e91bad0`).
- Calculator: python-flint 0.9.0 (FLINT 3.6.0), Python 3.13.18, Linux x86_64 (cloud container). Precision: 128 bits unless stated otherwise.

## Seen before registering (declared)

- When regenerating the plan, the script printed «Generated riemann_hypothesis_test_suite.md (16249 bytes)»; the file is 16,273 bytes. This is recorded as an observation, not as a prediction.
- Web searches on Nov 25: Wikipedia gives the heights 7005.06266 and 7005.10056 for the Lehmer pair; MathWorld lists 27 integers where Robin's inequality fails (2, 3, 4, 5, 6, 8, 9, 10, 12, 16, 18, 20, 24, 30, 36, 48, 60, 72, 84, 120, 180, 240, 360, 720, 840, 2520, 5040). No FLINT value has been computed yet.

## Hypotheses

| | Plan claim | Registered prediction | Verdict rule |
|---|---|---|---|
| **H1** · TC-004 | Lehmer pair ρ₆₇₀₉, ρ₆₇₁₀ with "t ≈ 7005.0628, spacing Δt ≈ 0.00018" | The gap γ₆₇₁₀ − γ₆₇₀₉ measured with FLINT is between 0.03 and 0.05; the height of γ₆₇₀₉ is within 0.0005 of 7005.0628 | The plan's figure is **correct** only if the measured gap is between 0.00009 and 0.00036 (factor 2 of the plan's value); otherwise it is a **defect** of the plan |
| **H2** · TC-003 | "first 10⁶ non-trivial zeros (0 < t ≤ 600,269.677)" | γ₁₀₀₀₀₀₀ is between 600,269.676 and 600,269.678, and N(600,269.677) = **999,999**: the plan's limit falls just below zero one million (low confidence) | The measured N is published. If it is 999,999, the plan's interval leaves out zero 10⁶ (boundary defect); if it is 1,000,000, the plan is correct and the prediction failed |
| **H3** · TC-007 | Robin "fails as expected at n = 5040 (equality/violation boundary)" and holds at 5039, 5041 and 10⁸ | At 5040 it fails **strictly** (σ(5040) exceeds e^γ·5040·ln ln 5040 by more than 50; it is not equality); 5039, 5041 and 10⁸ satisfy it; the failures between 2 and 5040 are exactly MathWorld's 27 | Each inequality is decided with 128-bit balls; if a ball does not decide, INDETERMINADO (undetermined) is reported. The list is compared as an exact set |
| **H4** · AC-02-POS and TC-003 | Each zero satisfies "Re(ρₙ) ∈ [0.5 − 2⁻ᴾ, 0.5 + 2⁻ᴾ]" and "Re(ρₙ) = 0.5 ± 2⁻¹²⁸" | In the first 1000 zeros FLINT gives, the real part is **exactly** ½ (radius 0): the zeros are located by sign changes of Z(t) on the line, and the uncertainty is only in the imaginary part | If any real part has a radius other than 0, the prediction fails and the plan's formulation makes sense |

## Controls (must respond as stated; if not, the part they control is declared invalid)

- **C1 · H1 comparator.** With a synthetic gap of 0.00018, the comparator must declare the plan's figure "correct"; with a synthetic one of 0.0379 it must declare "defect".
- **C2 · H4 detector.** A synthetic ball with real part 0.5 ± 2⁻¹²⁸ must come out "not exact"; one with real part exactly 0.5 must come out "exact".
- **C3 · H3 comparator.** With e^γ replaced by 1.70 (smaller constant, mutant), there must be at least one Robin "failure" between 5041 and 100,000. With e^γ replaced by 2.0 (larger), n = 5040 must stop failing.
- **C4 · another source.** Zeros 6709 and 6710 from Odlyzko's table must be within 3·10⁻⁹ + radius of FLINT's (the same tolerance as test A).

## What is done with the result

- Each hypothesis is published as is, including the assistant's predictions that fail: that measures how far one can trust figures given from memory by an AI, including this one.
- The plan's defects go to `plan-externo/v1.0/REVISION.md`, each with its evidence and its proposed fix. The original plan is not edited.
- The tolerances and ranges above are not changed after seeing the data.
- This test says nothing about the truth of the Riemann hypothesis: only whether the figures of a test plan match a rigorous computation and a published table.

## Evidence kept

`evidence/R0/`: receipt from `tools/evidencia.py` (prereg, commit, inputs with hash, environment, exit code, duration), full output, `R0.json` with each measured value and the script's hash.
