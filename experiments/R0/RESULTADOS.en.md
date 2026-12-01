Spanish original: [RESULTADOS.md](RESULTADOS.md). Translated with AI assistance; if they differ, the Spanish original prevails.

# Test R0 · Results

Pre-registration: [prereg/R0-revision-plan-externo.md](../../prereg/R0-revision-plan-externo.md), commit `1873f7f`, pushed to GitHub before writing the script. Script: [verificar_afirmaciones.py](verificar_afirmaciones.py), commit `1153c6a`, SHA-256 `1e1c4caf98a4403a4f47596ce09b2663a123d30d0d2fe8c090681b5d4f301b9b`.

Run on 2026-11-25 in a Linux x86_64 cloud container (Ubuntu 24.04.5, 4 vCPU), Python 3.13.18, python-flint 0.9.0 (FLINT 3.6.0), 128-bit precision. An AI assistant (Claude) ran it at Cristian Guerra's request, with `tools/evidencia.py`; the evidence is in `evidence/R0/` (`R0.run.json`, `R0.out`, `R0.err`, `R0.json`). Duration: 3.07 s. Exit code: 0 (all four controls responded).

## Declarations

- **Smoke test before the run.** To learn the python-flint API, zeros 100 and 101, zero 100,000 and N(74,921) were computed; these values are not in the pre-registration. It showed that zeros 100 and 101 have an exact real part: that anticipated H4 in 2 of its 1000 cases.
- **`cambios_sin_commit: true` in the receipt.** This is due to the `lean/` folder, which was being installed in parallel and was not yet in git; R0 does not use it. The files R0 does use (script, pre-registration, plan and table) were committed, and their SHA-256 in the receipt match the committed ones.

## Hypotheses

| | Registered prediction | Observed | Verdict |
|---|---|---|---|
| H1 · Lehmer pair | gap between 0.03 and 0.05; γ₆₇₀₉ within ≤ 0.0005 of 7005.0628 | γ₆₇₀₉ = 7005.0628661749205813…, γ₆₇₁₀ = 7005.1005646726467215…, gap **0.0376984977261401884** (± 6.8·10⁻²⁸); γ₆₇₀₉ is 6.6·10⁻⁵ from 7005.0628 | ✓ holds. **The plan's figure (0.00018) is a defect: the real gap is 209 times larger** |
| H2 · millionth zero | γ₁₀₀₀₀₀₀ between 600,269.676 and 600,269.678; N(600,269.677) = 999,999 (low confidence) | γ₁₀₀₀₀₀₀ = **600,269.6770124449555…**; N(600,269.677) = **999,999** (exact) | ✓ holds. **The plan's interval (t ≤ 600,269.677) leaves out the millionth zero by 1.24·10⁻⁵** |
| H3 · Robin | 5040 fails by more than 50 (it is not an equality); 5039, 5041 and 10⁸ satisfy it; the failures between 2 and 5040 are MathWorld's 27 | σ(5040) = 19,344 exceeds e^γ·5040·ln ln 5040 by **106.94**; 5039 (σ = 5040), 5041 (σ = 5113) and 10⁸ (σ = 249,511,591) satisfy it; the 27 measured failures are exactly MathWorld's; no undetermined case | ✓ holds. **At 5040 there is no «equality»: it is a strict violation** |
| H4 · real part | the first 1000 zeros with real part exactly ½ | 1000 of 1000 with exact real part ½ (radius 0); maximum radius of the imaginary part 6.0·10⁻³⁶ | ✓ holds. **«Re(ρₙ) = 0.5 ± 2⁻¹²⁸» does not describe what is computed: the uncertainty is only in the imaginary part** |

## Controls

| | What was tested | Prediction | Observed | Verdict |
|---|---|---|---|---|
| C1 | H1 comparator with synthetic gaps | 0.00018 → «plan correct»; 0.0379 → «defect» | same | ✓ responds |
| C2 | H4 detector with synthetic balls | 0.5 ± 2⁻¹²⁸ → «not exact»; 0.5 → «exact» | same | ✓ responds |
| C3 | H3 comparator with the constant mutated | e^γ → 1.70: at least one failure in 5041–100,000; e^γ → 2.0: 5040 stops failing | 12 failures (the first at 7560); 5040 satisfies it | ✓ responds |
| C4 | another source for H1 | Odlyzko within ≤ 3·10⁻⁹ + FLINT radius | 6709: 7.9·10⁻¹¹; 6710: 1.35·10⁻⁹ | ✓ responds |

## Observations (not registered as hypotheses)

- **The plan's script misreports its own size.** It prints «16249 bytes»; the file is 16,273 bytes. It counts characters before `strip()`, not bytes. It is small, but it is the kind of figure that gets repeated without checking.
- **Robin between 5041 and 100,000** with the real constant: no failure and no undetermined case. It was not registered; it is noted only as a fact.
- **Possible external erratum, unconfirmed.** The search summary of Nov 25 attributes to Wikipedia the height 7005.06266 for γ₆₇₀₉. FLINT and Odlyzko agree on 7005.06287 (within 7.9·10⁻¹¹). The page was not opened: it remains to be checked before claiming anything.

## What this shows and what it does NOT show

- **Shows:** of the four figures checked, three in external plan v1.0 are wrong or badly framed: the Lehmer pair gap (209 times smaller than the real one), the bound of the million-zeros interval (it leaves out the last one) and the «real part ± 2⁻ᴾ» (not what is computed). The fourth (Robin at 5040) is essentially correct, but it is not an equality. All four of the assistant's predictions held, and all four controls responded.
- **Does NOT show:** anything about the truth of the Riemann hypothesis. Nor does it validate the rest of the plan: the defects that are not figures (logic, scope, sources) are in [plan-externo/v1.0/REVISION.md](../../plan-externo/v1.0/REVISION.md). It is not an independent reproduction: an AI assistant ran it with FLINT, which is also the tool of tests A, B2 and C.
