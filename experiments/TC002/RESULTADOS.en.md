Spanish original: [RESULTADOS.md](RESULTADOS.md). Translated with AI assistance; if they differ, the Spanish original prevails.

# TC002 · Results

Pre-registration: [prereg/TC002-fronteras-lean.md](../../prereg/TC002-fronteras-lean.md), commit `fded506`, made before writing the proofs. Proofs: commit `c05a06d` ([`lean/RH/Defs/Fronteras.lean`](../../lean/RH/Defs/Fronteras.lean), SHA-256 `f5bb3e6d…799b`; [`lean/RH/Equiv/VonKoch_Robin.lean`](../../lean/RH/Equiv/VonKoch_Robin.lean), SHA-256 `bd7b422e…8f60`).

Run on 2026-11-25 at 07:32 UTC, in the same container and with the same versions as [TC001](../TC001/RESULTADOS.en.md) (Lean 4.36.0 `611c117`, Mathlib `v4.36.0` `fc4f59e`). An AI assistant (Claude) ran it at Cristian Guerra's request, with `tools/evidencia.py`; the evidence is in `evidence/TC002/`. Both receipts say `cambios_sin_commit: false`.

| Receipt | What it runs | Code | Duration |
|---|---|---|---|
| `TC002-lake` | `lake -d lean build RH.Defs.Fronteras RH.Equiv.VonKoch_Robin` | 0 | 5.27 s |
| `TC002-axiomas` | TC011-lean guard on both files (H8) | 0 | 11.65 s |

## Declarations

- **Smoke tests before the run.** Each file was compiled during development with `lake env lean`. `Fronteras.lean` failed the first time at the σ = 0 edge: I assumed `simp` left «π = 0 ∨ t = 0» and it left «t = 0»; it was fixed in a few minutes (the registered limit was 60 min). `VonKoch_Robin.lean` failed the first time because `norm_num` did not prove `Nat.Prime 2` without importing `Mathlib.Tactic.NormNum.Prime`. While there were errors, `#print axioms` showed `sorryAx` in the affected theorems (Lean's error recovery); in the committed version it no longer does. The `#print axioms` were seen before the registered run.
- **Naming deviation, registered.** TC-002 goes in `RH/Defs/Fronteras.lean`, not in `RH/Defs/ZetaCriticalLine.lean` as the plan's matrix says. σ(5040) goes in `RH/Equiv/VonKoch_Robin.lean` (REQ-RH-003), which for now only has that fact.
- **This Mathlib's functional equation** is ζ(1 − s) = 2·(2π)^(−s)·Γ(s)·cos(πs/2)·ζ(s), not the sine form in the brief. That one was used.
- **Module system.** Lake warns that the files import Mathlib modules without using `module` (warnings, not errors).

## Hypotheses

All are read from `TC002-lake.out` (compiles, code 0) and from `TC002-axiomas.json`. The 15 theorems of the two files depend exactly on {propext, Classical.choice, Quot.sound}.

| | Registered prediction | Observed | Verdict |
|---|---|---|---|
| H1 | ζ(−2) = ζ(−4) = ζ(−6) = 0 | `zeta_neg_dos`, `zeta_neg_cuatro`, `zeta_neg_seis` compile (from `riemannZeta_neg_two_mul_nat_add_one` with n = 0, 1, 2) | Holds |
| H2 | ζ(0) = −1/2 | `zeta_cero` compiles (`riemannZeta_zero`) | Holds |
| H3 | Pole at 1 with residue 1 | `zeta_residuo_uno : Tendsto (fun s ↦ (s - 1) * riemannZeta s) (𝓝[≠] 1) (𝓝 1)` compiles | Holds |
| H4 | ζ(1) = (γ − log 4π)/2 and ζ(1) ≠ 0 | `zeta_uno_valor_basura` and `zeta_uno_ne_cero` compile | Holds |
| H5 | ζ(s) ≠ 0 if Re s ≥ 1 | `zeta_ne_cero_re_ge_uno` compiles (`riemannZeta_ne_zero_of_one_le_re`) | Holds |
| H6 | Edge σ = 0: ζ(t·I) ≠ 0 if t ≠ 0, with the functional equation, in ≤ 60 min | `zeta_borde_cero` compiles: the five factors (2, (2π)^(−s), Γ(1 − tI), cos(π(1 − tI)/2), ζ(1 − tI)) are non-zero. Corollary `zeta_recta_cero : ∀ t : ℝ, riemannZeta (t * I) ≠ 0` (t = 0 by H2) | Holds |
| H7 | σ₁(5040) = 19,344 with `isMultiplicative_sigma`, without `native_decide` | `sigma_5040` compiles; axioms {propext, Classical.choice, Quot.sound}, without `Lean.ofReduceBool` or `native_decide`'s auxiliary axioms | Holds. It matches R0/H3 (Python), now checked by the Lean kernel |
| H8 | Audit: standard axioms throughout `Fronteras.lean` and `VonKoch_Robin.lean` | Guard: 14 + 1 declarations, GA PASS and leanchecker (GB) PASS on both files; the file's `#print axioms` agree with the epilogue (K3) | Holds |

## Mutants of the statement (refuted in Lean)

| Mutant | What it claims | Prediction | Observed | Verdict |
|---|---|---|---|---|
| MT1 | `∀ n : ℕ, riemannZeta (-2 * n) = 0` (the plan's «ζ(−2n) = 0» with n from 0) | KILLED | `mutante_MT1_refutado` compiles: at n = 0 it gives ζ(0) = −1/2 | KILLED, as predicted |
| MT2 | ζ(−1) = 0 | KILLED | `zeta_neg_uno : riemannZeta (-1) = -1 / 12` and `mutante_MT2_refutado` compile | KILLED, as predicted |
| MT3 | ζ(1) = 0 | KILLED | `mutante_MT3_refutado` compiles (`riemannZeta_one_ne_zero`) | KILLED, as predicted |

## Controls

| | What | Should respond | Observed | Verdict |
|---|---|---|---|---|
| K1 | TC011-lean guard awake | Baseline PASS, M5 PASS, M1–M3 KILLED | So it was ([TC011-lean](../TC011-lean/RESULTADOS.en.md)) | Responds |
| K2 | Boundary discrimination | MT1 and MT2 refuted | Refuted | Responds |

## Unpredicted observations (recorded without interpretation)

- **The plan's boundary is miswritten for n = 0.** «ζ(−2n) = 0» with natural n includes n = 0, where ζ(0) = −1/2. Mathlib writes it correctly: `-2 * (n + 1)`. It is the same kind of edge error as the junk value at s = 1.
- **The σ = 0 edge holds in full, t = 0 included,** because ζ(0) = −1/2 ≠ 0. The functional equation alone does not cover it at t = 0: there s = 1 − 0·I = 1, which `riemannZeta_one_sub` excludes.
- **The σ = 0 edge came out faster than predicted** (minutes, not an hour): Mathlib already had every piece (`Gamma_ne_zero_of_re_pos`, `cos_eq_zero_iff`, `cpow_eq_zero_iff`, `riemannZeta_ne_zero_of_one_le_re`).

## What this shows and what it does NOT show

- **Shows:** the boundary values TC-002 asks for (trivial zeros at −2, −4, −6; ζ(0) = −1/2; pole with residue 1; ζ(1) ≠ 0 by convention; no zeros on Re s ≥ 1 nor on Re s = 0) are proved in Lean with Mathlib v4.36.0 and only the standard axioms. Three mutated versions of those boundaries are refuted. σ(5040) = 19,344 is checked by the kernel, without `native_decide`.
- **Does NOT show:** anything about the truth of the Riemann hypothesis. H1–H5 are theorems that were already in Mathlib: here we check that they exist, that they say what the plan claims and which axioms they use. σ(5040) says nothing about Robin's inequality for n > 5040, which is equivalent to the hypothesis and is not in Mathlib (DEF-02). It is not an independent reproduction.
