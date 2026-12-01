Translation of [prereg/TC002-fronteras-lean.md](../TC002-fronteras-lean.md), registered on 2026-11-25. Translated with AI assistance after registration; the Spanish original is the registered document and prevails.

# TC002 · Boundary values of ζ in Lean

Registered on 2026-11-25, before writing the Lean files and before compiling anything below.

AI use: this pre-registration and the Lean proofs are written by an AI assistant (Claude, cloud session) at the request of Cristian Guerra.

## What is tested

TC-002 of external plan v1.0: "Evaluate ζ(s) at pole s = 1, trivial zeros s = −2, −4, −6, and critical strip edges σ = 0, σ = 1. Pole handled via analytic continuation; ζ(−2n) = 0 proven; non-vanishing on σ = 1 proven." The review (`plan-externo/v1.0/REVISION.md`) leaves it "as is", with a note: the σ = 0 edge has to be proved with the functional equation.

## Fixed inputs

| What | Value |
|---|---|
| Lean, Mathlib, plan, review | The same as in `prereg/TC001-enunciado-lean.md` (Lean 4.36.0 `611c117`, Mathlib `v4.36.0` = `fc4f59e`, `lake-manifest.json` `81882b8a…3d11`) |
| Mathlib sources used | `NumberTheory/LSeries/RiemannZeta.lean` `b20642cb…030fef` (`riemannZeta_neg_two_mul_nat_add_one`, `riemannZeta_zero`, `riemannZeta_residue_one`, `riemannZeta_one_sub`); `NumberTheory/Harmonic/ZetaAsymp.lean` `60283c0c…f8df` (`riemannZeta_one`, `riemannZeta_one_ne_zero`); `NumberTheory/LSeries/Nonvanishing.lean` `66b7ee2e318a271508deb0aa5dcbea2193ead4795480e5f6bea738cab2572d34` (`riemannZeta_ne_zero_of_one_le_re`); `NumberTheory/LSeries/HurwitzZetaValues.lean` `9b2ce7945e05da1058e1591280a487bec576af4595111bb994c821afa84364d0` (`riemannZeta_neg_nat_eq_bernoulli`); `NumberTheory/ArithmeticFunction/Misc.lean` `2c0163cb0efc2a962674cea3e9812e44a7ce9da974e4b1c03dbee9e497d71277` (`isMultiplicative_sigma`, `sigma_one_apply_prime_pow`) |

## Files

- `lean/RH/Defs/Fronteras.lean`, imported from `lean/RH.lean`. **Declared deviation:** the plan's matrix puts TC-001 and TC-002 in `RH/Defs/ZetaCriticalLine.lean` (REQ-RH-001). They are split into two files in the same folder so that each test has its own evidence and so that the TC011-lean mutants (copies of the TC001 file) stay small.
- Extra: `lean/RH/Equiv/VonKoch_Robin.lean` (the matrix's name for REQ-RH-003), only with σ(5040).
- The axiom audit uses the TC011-lean guard; if TC011-lean comes out INVALID, H8 does too.

## Hypotheses (each one is a theorem in Lean)

Common verdict rule: holds if it compiles (code 0, no errors) and its axioms ⊆ {propext, Classical.choice, Quot.sound}.

| | What | Prediction |
|---|---|---|
| H1 | Trivial zeros: ζ(−2) = 0, ζ(−4) = 0, ζ(−6) = 0 | Proved |
| H2 | ζ(0) = −1/2 | Proved |
| H3 | Pole at s = 1 with residue 1: `Tendsto (fun s ↦ (s - 1) * riemannZeta s) (𝓝[≠] 1) (𝓝 1)` | Proved |
| H4 | Junk value at s = 1: ζ(1) = (γ − log 4π)/2 and ζ(1) ≠ 0 | Proved |
| H5 | Edge σ = 1 (and every Re s ≥ 1): `∀ s : ℂ, 1 ≤ s.re → riemannZeta s ≠ 0` | Proved |
| H6 | Edge σ = 0: `∀ t : ℝ, t ≠ 0 → riemannZeta (t * I) ≠ 0`, with `riemannZeta_one_sub` at s = 1 − t·I. In this Mathlib version the equation is ζ(1 − s) = 2·(2π)^(−s)·Γ(s)·cos(πs/2)·ζ(s), not the sine form in the request: each factor is nonzero (Γ(1 − tI) because Re = 1 > 0; cos(π(1 − tI)/2) because t ≠ 0; (2π)^(−s) because the base is not 0; ζ(1 − tI) by H5). Corollary: `∀ t : ℝ, riemannZeta (t * I) ≠ 0` (t = 0 follows from H2) | Proved within ≤ 60 min of work. Otherwise BLOQUEADO (BLOCKED) with what was missing |
| H7 | Extra, formal part of TC-007 (on request): σ₁(5040) = 19,344, splitting 5040 = 2⁴·3²·5·7 with `isMultiplicative_sigma`, without `native_decide`. R0/H3 already measured it with Python; here the Lean kernel checks it | Proved, and `Lean.ofReduceBool` is not among its axioms |
| H8 | Audit: no declaration in `Fronteras.lean` or in `VonKoch_Robin.lean` depends on an axiom outside {propext, Classical.choice, Quot.sound} | Holds (TC011-lean guard: PASS) |

## Mutants of the statement (must end up refuted in Lean)

| Mutant | What it claims | Prediction |
|---|---|---|
| MT1 | The plan's "ζ(−2n) = 0", read with n ∈ ℕ starting at 0: `∀ n : ℕ, riemannZeta (-2 * n) = 0` | KILLED: its negation is proved, because n = 0 gives ζ(0) = −1/2. It is a badly written boundary in the plan: it only holds for n ≥ 1 |
| MT2 | A negative odd number as a trivial zero: ζ(−1) = 0 | KILLED: ζ(−1) = −1/12 ≠ 0 is proved (with `riemannZeta_neg_nat_eq_bernoulli` and B₂ = 1/6) |
| MT3 | The junk value were 0: ζ(1) = 0 | KILLED: it is H4 |

## Controls

- **K1 · guard.** The audit (H8) only counts if the TC011-lean guard responds: baseline PASS, M5 PASS and M1–M3 KILLED. Otherwise H8 is INVALID.
- **K2 · discrimination.** MT1 and MT2 must end up refuted: they show that these theorems do not hold for any boundary point whatsoever. If either could not be refuted, the trivial-zeros part (H1) is reported without that contrast.

## What is done with the result

- It is published as is. Whatever does not come out within the session time stays BLOQUEADO with the reason; never `sorry` or new axioms.
- H1–H5 restate theorems that are already in Mathlib: what is measured is that they exist, that they say what the plan claims and that their axioms are the standard ones. H6, H7 and MT1–MT2 are new, short proofs.
- None of this says anything about the truth of the Riemann hypothesis.

## Evidence kept

`evidence/TC002/`: receipt of `lake build RH.Defs.Fronteras RH.Equiv.VonKoch_Robin` (full output with the `#print axioms`) and of the TC011-lean guard on those files (JSON).

## Seen before registering

- I read the exact statements in the sources in the table. `riemannZeta_one_sub` has the cosine form above; `riemannZeta_ne_zero_of_one_le_re` is in `Nonvanishing.lean` (it is used in `ZetaZeros.lean`); `riemannZeta_one_ne_zero` and `riemannZeta_one` are in `Harmonic/ZetaAsymp.lean`; `ArithmeticFunction.sigma` is not marked `noncomputable`.
- I did not compile any file of this test.
