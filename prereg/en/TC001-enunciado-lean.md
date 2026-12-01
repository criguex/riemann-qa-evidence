Translation of [prereg/TC001-enunciado-lean.md](../TC001-enunciado-lean.md), registered on 2026-11-25. Translated with AI assistance after registration; the Spanish original is the registered document and prevails.

# TC001 · The statement in Lean: the plan's version and Clay's are equivalent to Mathlib's; the mutated ones are not

Registered on 2026-11-25, before writing the Lean files and the FLINT script, and before compiling or computing anything below.

AI use: this pre-registration, the Lean proofs and the script are written by an AI assistant (Claude, cloud session) at the request of Cristian Guerra. The predictions are the assistant's; that is why they are put to the test.

## What is tested (external plan v1.0, US-01, with the review's correction)

- **AC-01-POS** asks that "the theorem `RiemannHypothesis`" compile without `sorry`. DEF-01: in Mathlib it is a **definition**; a theorem with that type would be a proof of the hypothesis, which is still open. The correction is implemented: prove that the plan's formulation is **equivalent** (↔) to Mathlib's, with only the standard axioms, and audit that the hypothesis never appears as an axiom or as a theorem.
- **AC-01-NEG** asks that the verifier "prove the negation" of the mutated versions. DEF-04: with the line moved, this cannot be done without a non-trivial zero, and Mathlib does not have Hardy's theorem. Correction: prove in Lean that that version implies ζ has no zeros on the critical line, and close with a sign change of Z certified by FLINT, declaring the trust boundary.

## Fixed inputs

| What | Value |
|---|---|
| Plan | `plan-externo/v1.0/riemann_hypothesis_test_suite.md`, SHA-256 `77622e2c1ce9badedcc7b67b183ab86e01942443eff4e68e8efef61e822c395c` |
| Review | `plan-externo/v1.0/REVISION.md`, SHA-256 `665e6f2a708be8f14d10d09f91f6e538051e9c6454830579859746a81213d3eb` (DEF-01, DEF-04) |
| Lean | 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`; `lean` binary SHA-256 `db7f559d05795e7af52e42bc966c90240a39dcb9712161c54c97afa546e20c00`; Lake 5.0.0-src+611c117 |
| Mathlib | `v4.36.0` = `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`; `lean/lake-manifest.json` SHA-256 `81882b8abed4ab180f6e39ad26beaf6c308776de496dbbb4a0bd2aa1b1ac3d11`; `lean/lean-toolchain` `582a63f8…b774a`; `lean/lakefile.toml` `f204e89d…8c42` |
| Mathlib sources used | `NumberTheory/LSeries/RiemannZeta.lean` `b20642cb97508fc0be50896e2922bf1b780c74c966525cc1b079d1a1dc030fef` (`RiemannHypothesis`, `riemannZeta_neg_two_mul_nat_add_one`, `riemannZeta_def_of_ne_zero`); `NumberTheory/Harmonic/ZetaAsymp.lean` `60283c0c455c0de7fdcb14ea01a3891af469f4d5a75d0fe6ea0394753161f8df` (`riemannZeta_one_ne_zero`); `NumberTheory/LSeries/HardyZ.lean` `ff24cca8f03c5a8e0a1523a08d788a31dbe194b833736dc5c760a239d74c5152` (`hardyZ`, `hardyZ_eq_zero_iff`, `continuous_hardyZ`); `Analysis/SpecialFunctions/Gamma/Deligne.lean` `21a45a48226a3fb83c0cc07b9446d6e08a15067d1d285a971cac1c9f05b22e19` (`Gammaℝ`) |
| Clay text | sentence 5 of Bombieri's PDF ("The nontrivial zeros of ζ(s) have real part equal to ½"), transcribed in `docs/INVENTARIO.md` §1. The PDF (SHA-256 `1454b2909f99271726ffb68b056aef45b7d3e6893a66282cad596339d69bafa9`) is not in the repo: the transcription is used |
| FLINT | python-flint 0.9.0 (FLINT 3.6.0), Python 3.13.18 (`/home/user/venv-rh/bin/python`); precision 128 bits |
| Sign-change points | a = 14, b = 15 (exact in binary) |
| Table | Odlyzko `zeros1.gz` (`evidence/A/zeros1.gz`, SHA-256 `0d17d50f8b2a8bd128219ea03c8bce55d7d947ec8f27d7f56f30973c2e91bad0`), only to locate the zeros near a and b (K6) |

## Files (names from the plan's traceability matrix)

- `lean/RH/Defs/ZetaCriticalLine.lean` (REQ-RH-001), imported from `lean/RH.lean`. A Lean file without the word `module` (it imports Mathlib modules without adopting the module system; this is declared).
- `experiments/TC001/certificado_hardyz.py`: the numeric closing step with FLINT.
- The axiom audit uses the TC011-lean guard (`experiments/TC011-lean/guardian.py`); its validity is measured there with mutants. If TC011-lean comes out INVALID, the TC001 audit (H7) does too.

## Hypotheses

| | What | Prediction | Verdict rule |
|---|---|---|---|
| H1 | `def RHPlan : Prop`, the literal formula of AC-01-POS: `∀ s : ℂ, riemannZeta s = 0 ∧ (∀ n : ℕ, s ≠ -2 * (n + 1)) ∧ s ≠ 1 → s.re = 1/2`. `theorem rhPlan_iff : RHPlan ↔ RiemannHypothesis` | Proved | Compiles (code 0, no errors) and its axioms ⊆ {propext, Classical.choice, Quot.sound} |
| H2 | `def RHClay : Prop`, Bombieri's sentence 5 without the `s ≠ 1` clause: `∀ s, riemannZeta s = 0 → (¬∃ n : ℕ, s = -2 * (n + 1)) → s.re = 1/2`. `theorem rhClay_iff : RHClay ↔ RiemannHypothesis` (the clause is redundant because of `riemannZeta_one_ne_zero`; it is "test B" of phase 1, inventory §6) | Proved | Same as H1 |
| H3 | AC-01-NEG (a), without excluding the trivial zeros: `theorem sin_excluir_triviales_es_falso : ¬ (∀ s : ℂ, riemannZeta s = 0 → s ≠ 1 → s.re = 1/2)`, with ζ(−2) = 0 | Proved: the mutated statement is false | Same as H1 |
| H4 | AC-01-NEG (b), moved line: `def RHRecta (c : ℝ) : Prop`, Mathlib's with `s.re = c`. (i) `c ≠ 1/2 → RHRecta c → ∀ t : ℝ, hardyZ t ≠ 0`, and the same with `riemannZeta (1/2 + t * I) ≠ 0`; (ii) `∀ a b : ℝ, a ≤ b → hardyZ a * hardyZ b < 0 → ∀ c : ℝ, c ≠ 1/2 → ¬ RHRecta c` (intermediate value with `continuous_hardyZ` and `hardyZ_eq_zero_iff`) | Both proved | Same as H1 |
| H5 | Bridge for the expression: `hardyZ t = (riemannZeta (1/2 + t * I) * Gammaℝ (1/2 + t * I)).re / ‖Gammaℝ (1/2 + t * I)‖`, proved in Lean from Mathlib's definition (which uses Λ; Λ = ζ·Γℝ by `riemannZeta_def_of_ne_zero`) | Proved | Same as H1 |
| H6 | Numeric closing step, outside Lean: FLINT evaluates with balls the expression of H5 at a = 14 and b = 15, with Γℝ(s) = exp(log π · (−s/2)) · Γ(s/2) (Mathlib's definition of `Gammaℝ` and of `cpow` for a nonzero base) | Z(14) < 0 and Z(15) > 0; both balls exclude 0, the product's ball lies entirely below 0, and the radii are < 10⁻²⁰ | "Certified" if the upper bound of the ball of Z(14)·Z(15) is < 0. If a ball contains 0 at 128 bits, it is repeated once at 256 bits, without changing a or b. If it is still undecided: INDETERMINADO (undetermined) |
| H7 | Audit: no declaration in the file depends on an axiom outside {propext, Classical.choice, Quot.sound}, and none has type `RiemannHypothesis`, `RHPlan` or `RHClay` (the hypothesis only appears as a premise or inside a ↔) | Holds | Decided by the TC011-lean guard on the file (PASS) |

If H4 (ii) and H6 come out, what is published is a conditional: "if FLINT is right about the sign of Z(14) and Z(15), no line c ≠ ½ satisfies `RHRecta c`". The numeric premise is checked by FLINT, **not by the Lean kernel** (trust boundary). It is not added as an axiom: it stays as a hypothesis of a theorem.

## Controls (if one does not respond, the part it controls is INVALID)

| | What | Must respond like this | Controls |
|---|---|---|---|
| K1 | `RHRecta (1/2) ↔ RiemannHypothesis` in Lean | Proved: the movable line, set to ½, is Mathlib's. Otherwise H4 would be about another statement | H4 |
| K2 | Certifier on the pair (γ₁, 15), with γ₁ the FLINT ball of the first zero | The ball of Z(γ₁) contains 0: the certifier says INDETERMINADO, never "certified" | H6 |
| K3 | Certifier on the pair (15, 16), with no zero in between | Says "no sign change" (product > 0) | H6 |
| K4 | Independent formula, Z(t) = Re(e^{iθ(t)} ζ(½ + it)) with θ(t) = Im log Γ(¼ + it/2) − (t/2) log π (the one from test C), at 14 and 15 | Its balls overlap with those of Mathlib's expression | H6 (transcription) |
| K5 | \|Z(t)\| against \|ζ(½ + it)\| (Mathlib's `abs_hardyZ`), at 14 and 15 | The balls overlap | H6 (transcription) |
| K6 | Location of the zeros: γ₁ from FLINT and from `zeros1` | Both fall in (14, 15), and no other `zeros1` zero falls in [14, 16] | H6 (choice of a, b) and K3 |

## Mutants of the statement (prediction)

| Mutant | What changes | Prediction | What catches it |
|---|---|---|---|
| E1 | Remove "non-trivial" | KILLED: its negation is proved (H3) | Lean |
| E2 | Line at c ≠ ½ | Conditionally KILLED: Lean proves ¬`RHRecta c` given a sign change of Z (H4), and FLINT certifies the change (H6) | Lean + FLINT (trust boundary) |
| E3 | Remove `s ≠ 1` (Clay's sentence) | SURVIVED, equivalent mutant: it does not change the statement because the junk value ζ(1) is not 0 (H2) | — |
| E4 | ½ → ⅓ in `RHPlan` | KILLED: `rhPlan_iff` stops compiling. It is mutant M4 of TC011-lean. Rejection = it changed, not that it is false | compiler |

## What is done with the result

- It is published as is. If a Lean proof does not come out within the session time (~3 h), it is marked BLOQUEADO (BLOCKED) with what was missing; it is never covered up with `sorry` or with an axiom.
- If H6 stays INDETERMINADO or a FLINT control does not respond, H4 (ii) is published only as a conditional, without the numeric closing step.
- The tolerances, the points a and b and the precision are not changed after seeing data.
- None of this says anything about the truth of the Riemann hypothesis: H1, H2 and K1 are equivalences between statements; H3 and H4 refute mutated statements.

## Evidence kept

`evidence/TC001/`: receipts from `tools/evidencia.py` (prereg, commit, inputs with hash, environment, exit code, duration) for: `lake build RH.Defs.ZetaCriticalLine` (full output, with the file's `#print axioms`); the TC011-lean guard on the file (JSON); the FLINT certificate (JSON with the balls as text).

## Seen before registering

- I read the Mathlib sources in the table. `hardyZ t = (completedRiemannZeta (1/2 + t*I)).re / ‖Gammaℝ (1/2 + t*I)‖`; `Gammaℝ s = π ^ (-s / 2) * Gamma (s / 2)`; `riemannZeta_one_ne_zero` is in `Harmonic/ZetaAsymp.lean` (not in `Nonvanishing.lean`, as the inventory says).
- I read `Lean/Util/CollectAxioms.lean`, `Lean/Elab/Print.lean` and `LeanChecker.lean` in the toolchain (see the TC011-lean pre-registration).
- I did not compile any file of this test or evaluate Z with FLINT. I know from `docs/INVENTARIO.md` that the first zero in `zeros1` is 14.134725142. That the second is near 21.02 is from memory: K6 checks it against the table.
