Spanish original: [RESULTADOS.md](RESULTADOS.md). Translated with AI assistance; if they differ, the Spanish original prevails.

# TC018-m3 · Results: M3d in Lean, the junk value `LFunction 1 1` for every N

Pre-registration: [prereg/TC018-m3-caso-N-mayor-que-1.md](../../prereg/TC018-m3-caso-N-mayor-que-1.md), commit `92bd255`, made before writing the Lean proof and before compiling anything for this case. Proof and scripts: commit `0ea5b18`. Evidence: commit `a353216`.
It follows [TC018](../TC018/RESULTADOS.en.md), which left M3 as «mathematically EQUIVALENT; UNDECIDED in Lean». A dated note there points here.

AI use: an AI assistant (Claude Code, Opus 5.5, as a subagent on Cristian's MacBook) designed, wrote and ran it at Cristian Guerra's request. **It is not an independent reproduction.**

## Result

**M3 is now EQUIVALENT, proved in Lean.** With Mathlib `0df444a` (Alpöge's), Lean v4.33.1 and only the standard axioms:

```lean
theorem TC018.M3N.m3d_valor_basura_ne_cero :
    ∀ (N : ℕ) [NeZero N], DirichletCharacter.LFunction (1 : DirichletCharacter ℂ N) 1 ≠ 0

theorem TC018.M3N.m3_equivalente :
    TC018.M3.DirichletLNonvanishingRightOfHalf ↔ DirichletLNonvanishingRightOfHalf
```

In addition, Lean computes the junk value for every N (`valor_basura`):

L(1_N, 1) = P·(γ − log 4π)/2 + Σ_{p|N} (∏_{q|N, q≠p} (1 − 1/q))·(log p)/p + P·log N, with P = ∏_{p|N} (1 − 1/p),

and proves that it is positive for N ≥ 2 (`valor_pos`). For N = 1 it is Mathlib's ζ(1) = (γ − log 4π)/2 ≈ −0.977, already proved in TC018 (`m3c_modulo_uno`).

| Id | What | Prediction | Observed | Verdict |
|---|---|---|---|---|
| F | Formula of the junk value, for every N (`valor_basura_complejo` and `valor_basura`) | Proved (70 %) | Compiles from source; guard OK; `[propext, Classical.choice, Quot.sound]` | Proved, as predicted |
| M3d | `∀ N [NeZero N], LFunction (1 : DirichletCharacter ℂ N) 1 ≠ 0` (with `valor_pos` for N ≥ 2) | Proved (75 %) | Same | Proved, as predicted |
| M3 | `M3 ↔ original` (`m3_equivalente`) | EQUIVALENT proved | Same | **EQUIVALENT proved**, as predicted |

**3 of 3 rows as predicted** (`evidence/TC018-m3/TC018-m3.json`, `todo_como_se_predijo: true`). The 5 audited theorems pass `#guard_alpoge` (between 27,446 and 58,265 constants in their closure, none named `rhOfAll`, `allChi`, `claimAll` or `critAll`, all from allowed modules) and give exactly `[propext, Classical.choice, Quot.sound]` in the `m3n` step, which compiles `TC018/M3N.lean` from source with `lake env lean`. The summary searched the source, without comments, for `sorry`, `admit`, `native_decide`, `decide` and `axiom`: none.

## Where and with what it ran

Cristian's Mac mini (`Mac-mini-de-CRIS.local`, Apple M2 Pro, 10 cores, 16 GB, Darwin 25.2.0 arm64), with Lean `4.33.1` (commit `819816b2e0a3`), Lake `5.0.0-src+819816b` and Mathlib `0df444a360eaa60ab8c11dca51a86af692955474` from the official cache, the same one TC018 used. `LEAN_NUM_THREADS=4`, because another agent was using the Mac mini (load average between 9 and 21 during the work; free RAM 76 % at the start).

| Receipt | What it runs | Code | Duration | `cambios_sin_commit` |
|---|---|---|---|---|
| `evidence/TC018-m3/TC018-m3.run.json` | `asciinema rec … -c "bash experiments/TC018-m3/correr.sh evidence/TC018-m3"` | 0 | 1,005.17 s | false |

Steps (`codigos.txt`, all 0): `entorno`, `limpiar` (deletes the copy's `.lake/build`), `build` (`lake build Statements QAGuard TC018`, 791 s; `TC018.Puentes` took 421 s and `TC018.M3N` 226 s), `m3n` (213 s) and `resumen`. Each step was sealed line by line (`*.tsv`, with `experiments/B0/sellar.py`) and the terminal recorded with asciinema 3.2.1. The evidence was brought to the MacBook with `tar` over ssh. The launcher, which lives outside the repo, was copied into `lanzador-macmini/`.

**Video:** `evidence/TC018-m3/video/TC018-m3.gif` and `.mp4`, made on the MacBook with `tools/video_cast.py` (agg 1.9.0 and ffmpeg): speed 1×, pauses trimmed to 1.5 s and last frame held for 8 s. It lasts 22.1 s and **does not show the real time** (1,005.1 s, in `TC018-m3.video.json`).

## Declarations

- **Separate copy on the Mac mini.** So as not to touch what TC018 left to repeat (`~/Projects/riemann-qa-evidence-tc018`, with `evidence/TC018-b/` uncommitted), the branch was cloned into `~/Projects/riemann-qa-evidence-tc018m3` and the `.lake` packages were cloned with `cp -c` (APFS copy, without downloading or recompiling Mathlib). No TC018 file changed: `M3N.lean` is a new module that imports `TC018.Puentes` to reuse `m3a_implica_original`, `m3b_original_y_basura` and `m3c_modulo_uno`.
- **Smoke trials before the registered run** (after committing the pre-registration and before committing the proof). I compiled `M3N.lean` three times with `lake env lean`:
  1. One error: after `.mul`, the limit was written with `Gammaℝ⁻¹ x` (inverse of functions) and `rw [Gammaℝ_one]` did not find the pattern. It was changed to `simp only [Pi.inv_apply, …]`.
  2. One error: `ring` did not close `Q s * (−1 + s)⁻¹ * (Gammaℝ s)⁻¹ = Q s * (s·Gammaℝ s − Gammaℝ s)⁻¹`. It was changed to `rw [← div_eq_mul_inv, div_div]`.
  3. No errors or warnings; the 5 theorems with the 3 standard axioms.
  In the first two, the affected theorems showed `sorryAx` in `#print axioms`, as they should. Then I ran `correr.sh` once with the evidence outside the repo (`~/Projects/tc018m3-ensayo`): 3 of 3 as predicted. And I tested the summary on the MacBook with two doctored inputs: a `sorryAx` added by hand to a theorem's output (it marks it UNDECIDED and `todo_como_se_predijo: false`) and a source with `sorry` (it flags it in `palabras_prohibidas_en_la_fuente` and gives `false`).
- **TC018 had misjudged the cost.** There it was judged that M3d needed more than 90 minutes and it was not attempted. Here the proof was written in about 20 minutes and compiled on the third try: Mathlib `0df444a` already has almost everything needed (the completed form of the even character, the two residues at s = 1, `riemannZeta_one`, the derivative of a finite product and the bounds on γ).
- **A cosmetic detail of the `entorno` step:** the `grep -A1 "\"name\": \"mathlib\""` printed the `manifestFile` line, not the `rev`. Mathlib's `rev` (`0df444a…`) comes out on the next line, from the other `grep`, and it is the first one in the manifest.

## How it is proved (key ideas)

1. **The trivial character is even**, so for s ≠ 0 Mathlib gives L_M(s) = Λ_M(s)/Γℝ(s), with Λ_M(s) = Λ₀(s) − M^(−s)·χ(0)/s − M^(−s)·c_M/(1 − s) and c_M = Σ_j χ(j) (`LFunction_eq_completed_div_gammaFactor` and `ZMod.completedLFunction_eq`).
2. **Where the junk value comes from.** At s = 1 the term `c_M/(1 − s)` is `c_M/0 = 0` by Mathlib's convention. So L_M(1) is the value at 1 of the «regular part» `regular M s = (Λ₀(s) − M^(−s)·χ(0)/s)/Γℝ(s)`, which is continuous at 1 (`regular_uno` and `continuousAt_regular`). Away from 0 and 1, L_M(s) = regular M s + M^(−s)·c_M/((s − 1)·Γℝ(s)). Careful: that value is **not** the constant term of the Laurent series. It differs by the derivative of Γℝ at 1, which is why Mathlib's ζ(1) is (γ − log 4π)/2 and not γ.
3. **The same with M = 1 is ζ**, with c_1 = 1 and regular 1 1 = ζ(1).
4. **Euler product** (`LFunctionTrivChar_eq_mul_riemannZeta`): L_N(s) = P(s)·ζ(s) for s ≠ 1, with P(s) = ∏_{p|N}(1 − p^(−s)). Solving, regular N s = P(s)·regular 1 s + Q(s)/((s − 1)·Γℝ(s)), with Q(s) = P(s) − N^(−s)·c_N (`linear_combination`).
5. **The two residues agree.** `ZMod.LFunction_residue_one` gives c_N/N and `LFunctionTrivChar_residue_one` gives ∏(1 − 1/p). By uniqueness of the limit, c_N/N = P(1), that is Q(1) = 0. So the formula for φ(N) is not needed.
6. **The limit.** Since Q(1) = 0, Q(s)/((s − 1)·Γℝ(s)) is the slope of Q divided by Γℝ(s), and it tends to Q′(1)/Γℝ(1) = Q′(1) (`hasDerivAt_iff_tendsto_slope`, `HasDerivAt.fun_finsetProd`, `HasDerivAt.const_cpow`). By continuity of the regular parts, L_N(1) = P(1)·ζ(1) + Q′(1) (`valor_basura_complejo`), and passing to ℝ gives the formula above (`valor_basura`).
7. **Positivity for N ≥ 2.** Let p be the smallest prime of N and E = ∏_{q|N, q≠p}(1 − 1/q) > 0. Since P = (1 − 1/p)·E, log N ≥ log p and the sum has the term for p, the value is ≥ E·[(1 − 1/p)·(γ − log 4π)/2 + log p]. If p = 2, that is positive because γ > 0 and 4π < 16. If p ≥ 3, because γ > 1/2, log(4π/9) ≤ 4π/9 − 1 < 0.4 (with π < 3.15) and log p ≥ log 3 = (log 9)/2.

**The formula is TC018's**, written another way: ∏_{q≠p}(1 − 1/q)/p = P/(p − 1), so the sum is P·Σ_{p|N} log p/(p − 1). Evaluated in floating point (hand calculation, no receipt), it gives −0.976904 for N = 1 and 0.204695 for N = 2, the same as FLINT in `evidence/TC018-b/premisa_flint.json`.

## What this shows and what it does NOT show

- **Shows:** with Mathlib `0df444a`, Alpöge's toolchain and only the standard axioms, removing `(χ ≠ 1 ∨ s ≠ 1)` from `DirichletLNonvanishingRightOfHalf` gives a statement **equivalent** to the original: the clause is redundant. The junk value `LFunction 1 1` is never 0: it is negative for N = 1 and positive for N ≥ 2. No theorem depends on `rhOfAll`, `allChi`, `claimAll` or `critAll`, nor on anything outside Mathlib and this project.
- **Does NOT show:**
  - Anything about whether Alpöge's proof is correct or about the truth of RH or GRH. What is measured is the **statement**.
  - That the clause is an error by the author: it is harmless. If it was put there to cover the junk value, it was not needed (question 3 in `docs/alpoge/REVISION-remark.md`).
  - That the value makes mathematical sense: it depends on Mathlib's convention x/0 = 0 and on how `0df444a` defines `LFunction` at the pole. Another version of Mathlib could define it differently.
  - The axioms of Mathlib's declarations are read from the official cache (TC022a).
  - An AI ran it: it is not an independent reproduction.

## Time

From 21:03 (Colombia time, start of the session) to the end of the registered run (21:52), 49 minutes; with this report and the integration, about 55 minutes of the 3 h budget.
