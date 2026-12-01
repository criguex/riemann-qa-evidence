Translation of [prereg/TC023-alpoge-es-la-zeta.md](../TC023-alpoge-es-la-zeta.md), registered on 2026-11-25. Translated with AI assistance after registration; the Spanish original is the registered document and prevails.

# Test TC023 · Alpöge's proof: is Mathlib's `riemannZeta` the real zeta?

Registered on 2026-11-25, before writing the Lean proofs, before writing `experiments/TC023/` and before compiling anything with Mathlib `0df444a`.
The readable version is in [`features/alpoge/07-es-la-zeta.feature`](../../features/alpoge/07-es-la-zeta.feature).

AI use: written and run by an AI assistant (Claude Code, Opus 5.5, as a subagent on Cristian's MacBook) at the request of Cristian Guerra. **It is not an independent reproduction.**

## What is checked

Attack surface 2 of `docs/CONTEXTO-ALPOGE.md`: if `riemannZeta` or `DirichletCharacter.LFunction` in Mathlib `0df444a` were not the classical functions, Alpöge's proof would prove something else. It is checked from two sides:

1. **In Lean (Mathlib `0df444a`, standard axioms only):** the identities that pin down the function. If it agrees with the series Σ n^(−s) on Re s > 1 and is differentiable on ℂ ∖ {1}, then it is **the only** analytic continuation: that is what makes "the zeta" mean something.
2. **With numbers (FLINT and Odlyzko's table):** the values Lean gives in closed form, the truncated series and the first zeros.

Same `lean-alpoge/` project as TC018 (toolchain v4.33.1, Mathlib `0df444a`, official cache), same machine (Mac mini), same independence guard and the same axiom rule. FLINT runs in a venv with python-flint. Odlyzko's `zeros1` table is taken from `evidence/A/zeros1.gz`, which is already in the repo with its SHA-256 in `evidence/A/zeros1.gz.sha256`. It is not downloaded from the network.

## Hypotheses in Lean

| Id | What is proved | Prediction |
|---|---|---|
| L1 | Modulus 1 is ζ: `∀ (χ : DirichletCharacter ℂ 1) s, LFunction χ s = riemannZeta s` | PASS |
| L2 | L(χ, 1) ≠ 0 if χ ≠ 1, for every N | PASS |
| L3 | Re s > 1 → ζ(s) = Σ' n, 1/(n + 1)^s, and L(χ, s) is the L-series of χ | PASS |
| L4 | Euler product of ζ for Re s > 1 | PASS |
| L5 | **Uniqueness:** every f differentiable on ℂ ∖ {1} that agrees with Σ n^(−s) on Re s > 1 equals `riemannZeta` on ℂ ∖ {1}. Development limit: 90 minutes | PASS |
| L6 | Closed values: ζ(2) = π²/6, ζ(4) = π⁴/90, ζ(0) = −½, ζ(−1) = −1/12, ζ(−2) = 0, pole at 1 with residue 1, and the junk value ζ(1) = (γ − log 4π)/2 | PASS |
| L7 | Trivial character modulo N: L(1_N, s) = ∏_{p \| N}(1 − p^(−s))·ζ(s) for s ≠ 1 | PASS |

## Numeric hypotheses (FLINT at 128 bits)

| Id | What | Prediction | Rule |
|---|---|---|---|
| F1 | FLINT's ball for ζ(2), ζ(4), ζ(0), ζ(−1), ζ(−2) contains the closed value from L6 (or overlaps its ball) | PASS on all 5 | Ball overlap |
| F2 | Truncated series: \|ζ(s) − Σ_{n ≤ M} n^(−s)\| ≤ M^(1−σ)/(σ − 1) with M = 10⁴, at s = 2, 3, 1.5 + 10i and 3 + 4i | PASS on all 4 | Tail bound by the integral |
| F3 | First 100 zeros of `zeros1` against `acb.zeta_zeros(1, 100)` | Maximum difference < 10⁻⁹ | The table has 9 decimals |
| F4 | Dirichlet L in FLINT: the modulus-1 character gives ζ at s = 2 and at s = ½ + 14i; L(1_N, 2) = ζ(2)·∏(1 − p⁻²) for N = 6 and N = 10; L(χ, 1) ≠ 0 (0 outside the ball) for every χ ≠ 1 of modulus ≤ 30; L(χ₄, 1) = π/4 | PASS | Ball overlap; "≠ 0" if the ball does not contain 0 |

## Mutants (test the tester)

| Id | What is planted | Prediction |
|---|---|---|
| MZ1 | In Lean, `riemannZeta 2 = π^2 / 8` | KILLED: Lean proves its negation |
| MZ2 | In Lean, L5 **without** the differentiability hypothesis | KILLED: Lean proves its negation with `Function.update riemannZeta 0 5` (it agrees with the series on Re s > 1, not with ζ at 0) |
| MZ3 | In the F1 comparator, the closed value of ζ(2) changed to π²/8 | KILLED: the comparator gives DISTINTO (DIFFERENT) |
| MZ4 | In the F3 comparator, zero 50 of the table shifted by 10⁻⁶ | KILLED |
| MZ5 | The same zero shifted by 10⁻¹⁰ | **SURVIVED** (below the table's resolution). It shows the comparator's limit |

Controls: the independence guard (TC018's) on each theorem of L1–L7 and MZ1–MZ2, and `#print axioms` with only `propext`, `Classical.choice` and `Quot.sound`.

## Rules

- L1–L7: PASS if the theorem compiles, passes the guard and its `#print axioms` is the standard one. If a Mathlib name does not exist in `0df444a`, the equivalent is looked for and this is declared. If there is no way within 90 minutes, that item stays UNDECIDED in Lean.
- F1–F4: PASS if the rule in the table holds. A number that does not comply is published as is.
- If something is run wrong, it is repeated with another id and this is declared. The predictions are not adjusted after seeing results.

## What this does NOT show

- Nothing about the truth of RH or about Alpöge's proof. It only says whether the ζ the statement talks about is the classical one.
- It does not prove in Lean that FLINT computes the same function as Mathlib. L5 says there is a single function with those properties; that FLINT's `acb.zeta` is that function is a fact about the FLINT library that is not checked here. F1 to F4 contrast it at points, they do not prove it.
- The axioms of Mathlib declarations come from the official cache (that is TC022).
- Odlyzko's table is only compared on its first 100 zeros; the full million was already compared in TC003 and TC003C against FLINT.

## Seen before registering (declared)

- With Mathlib v4.36.0 (TC001 and TC002), ζ(0), ζ(−1), ζ(−2), the junk ζ(1), the residue and the absence of zeros on Re s ≥ 1 were already proved. Those proofs have been read and will be reused.
- FLINT already gave Odlyzko's zeros (TC003, TC003C) and Z(14), Z(15) (TC001).
- I have **not** read the source code of Mathlib `0df444a` or compiled anything with that version. The lemma names I am going to look for (`LFunction_modOne_eq`, `LFunction_apply_one_ne_zero`, `zeta_eq_tsum_one_div_nat_add_one_cpow`, `riemannZeta_eulerProduct`, `riemannZeta_two`, `riemannZeta_four`, `LFunctionTrivChar_eq_mul_riemannZeta`) are from memory.
