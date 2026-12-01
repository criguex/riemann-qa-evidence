Translation of [prereg/TC018-m3-caso-N-mayor-que-1.md](../TC018-m3-caso-N-mayor-que-1.md), registered on 2026-11-25. Translated with AI assistance after registration; the Spanish original is the registered document and prevails.

# Test TC018-m3 · M3d in Lean: the junk value `LFunction 1 1` for N ≥ 2

Registered on 2026-11-25 at 21:06 (Colombia time), before writing the Lean proof, before writing `experiments/TC018-m3/` and before compiling anything for this case.
It follows [TC018](TC018-alpoge-mutantes-del-enunciado.md), which left M3 as «EQUIVALENT matemáticamente; INDECIDIDO en Lean» ("mathematically EQUIVALENT; UNDECIDED in Lean") (see `experiments/TC018/RESULTADOS.md`).

AI use: written and run by an AI assistant (Claude Code, Opus 5.5, as a subagent on Cristian's MacBook) at the request of Cristian Guerra. **It is not an independent reproduction.**

## What is checked

M3 removes `(χ ≠ 1 ∨ s ≠ 1) →` from `DirichletLNonvanishingRightOfHalf`. TC018 proved in Lean `m3_iff : M3 ↔ (original ∧ ∀ N [NeZero N], LFunction (1 : DirichletCharacter ℂ N) 1 ≠ 0)` and the case N = 1 (`m3c_modulo_uno`). N ≥ 2 is missing, which only has numeric support (FLINT, N ≤ 30).

Goal: prove in Lean, with Mathlib `0df444a` and Alpöge's toolchain (v4.33.1),

1. `∀ N [NeZero N], DirichletCharacter.LFunction (1 : DirichletCharacter ℂ N) 1 ≠ 0`, and with that
2. `M3.DirichletLNonvanishingRightOfHalf ↔ DirichletLNonvanishingRightOfHalf` (M3 **EQUIVALENT, proved**).

## Planned route (from reading the source of `0df444a`, without compiling)

I read `DirichletContinuation.lean`, `ZMod.lean` and `ZetaAsymp.lean` from `0df444a`, for about 10 minutes. The trivial character is even, so for s ≠ 0
`LFunction χ s = completedLFunction χ s / Gammaℝ s` and `completedLFunction = completedLFunction₀ − N^(−s)·χ(0)/s − N^(−s)·(Σ_j χ j)/(1 − s)`. At s = 1 the last term is `x/0 = 0`. So, with `A(s) = (completedLFunction₀ s − N^(−s)·χ(0)/s)/Gammaℝ s` (continuous at 1):

- `L_N(1) = A_N(1)` (the junk value) and `L_N(s) = A_N(s) + N^(−s)·c_N/((s − 1)·Gammaℝ s)` for s ∉ {0, 1}, with `c_N = Σ_j χ(j)`.
- The same with N = 1 gives ζ(s) = A_1(s) + 1/((s − 1)·Gammaℝ s) and A_1(1) = ζ(1) = (γ − log 4π)/2 (`riemannZeta_one`).
- `LFunctionTrivChar_eq_mul_riemannZeta`: L_N(s) = P(s)·ζ(s) for s ≠ 1, with P(s) = ∏_{p|N}(1 − p^(−s)).
- The two residues (`ZMod.LFunction_residue_one` and `LFunctionTrivChar_residue_one`) give c_N/N = P(1).
- With Q(s) = P(s) − N^(−s)·c_N (Q(1) = 0): A_N(s) = P(s)·A_1(s) + Q(s)/((s − 1)·Gammaℝ s) → P(1)·ζ(1) + Q′(1), and by continuity that limit is L_N(1).
- Formula: L_N(1) = P(1)·(γ − log 4π)/2 + Σ_{p|N} (∏_{q|N, q≠p}(1 − 1/q))·(log p)/p + P(1)·log N, a real number. It is the same as in TC018, written another way.
- Positivity for N ≥ 2, with p = the smallest prime of N and E = ∏_{q≠p}(1 − 1/q) > 0: the value is ≥ E·[(1 − 1/p)·(γ − log 4π)/2 + log p]. If p = 2, γ > 0 and π < 4 are enough; if p ≥ 3, γ > 1/2 (`Real.one_half_lt_eulerMascheroniConstant`), log x ≤ x − 1 and π < 3.15 are enough.

## Prediction

| Id | What | Prediction | Confidence |
|---|---|---|---|
| M3d | `∀ N [NeZero N], LFunction (1 : DirichletCharacter ℂ N) 1 ≠ 0` in Lean | **Proved** | 75 % of closing it within the budget; 97 % that it is true |
| M3 | `M3 ↔ original` | **EQUIVALENT, proved** (follows from M3d, `m3_iff` and `m3c_modulo_uno`) | the same as M3d |
| F | The formula above as a Lean theorem, for every N | Proved | 70 % |

If for some N the value were 0, M3 would be false and the verdict would change to KILLED; it is published as is.

## Rules

- **Budget: 3 hours of work** from 21:03 (start of the session). If it does not close, the attempt is published and M3d stays UNDECIDED with what was learned.
- Proof in `lean-alpoge/TC018/M3N.lean`, module `TC018.M3N`, which only imports Mathlib and what TC018 already published (`Statements`, `TC018.Mutantes.M3`, `TC018.Puentes`, `QAGuard.Alpoge`). No TC018 file is changed.
- Each theorem that counts passes `#guard_alpoge` and its `#print axioms`, compiled from the source of that file with `lake env lean`, gives exactly `[propext, Classical.choice, Quot.sound]`. No `sorry`, no `native_decide` and no `decide` on large things; the summary searches the source for those texts.
- Exit 0 is not "proved": the `#print axioms` is what counts.
- Registered run on the Mac mini with `tools/evidencia.py`, id `TC018-m3`, log sealed with `experiments/B0/sellar.py` and recording with asciinema; evidence in `evidence/TC018-m3/`. The run deletes `.lake/build` **in its copy** and recompiles. Another agent is using the Mac mini: `LEAN_NUM_THREADS=4` and free RAM is checked before compiling.
- Smoke trials before the registered run, outside the repo, are declared. If something runs wrong, it is repeated with another id (`TC018-m3-b`).

## What this does NOT show

- Nothing about Alpöge's proof or about RH or GRH: it measures the statement.
- That the junk value is not 0 is a fact about Mathlib's conventions (division by 0 = 0), not about the L-function.
- The axioms of Mathlib declarations are read from the official cache (TC022a).

## Seen before registering (declared)

- All of TC018: results, the numeric formula in `premisa_flint.py` (N ≤ 30, smallest value 0.2047 at N = 2).
- The statements and signatures of `LFunction_eq_completed_div_gammaFactor`, `ZMod.completedLFunction_eq`, `differentiable_completedLFunction₀`, `LFunctionTrivChar_eq_mul_riemannZeta`, `LFunctionTrivChar_residue_one`, `ZMod.LFunction_residue_one`, `riemannZeta_one`, `hasDerivAt_Gammaℝ_one`, `HasDerivAt.finsetProd` and the bounds on γ in `0df444a`.
