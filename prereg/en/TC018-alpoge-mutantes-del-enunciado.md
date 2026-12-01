Translation of [prereg/TC018-alpoge-mutantes-del-enunciado.md](../TC018-alpoge-mutantes-del-enunciado.md), registered on 2026-11-25. Translated with AI assistance after registration; the Spanish original is the registered document and prevails.

# Test TC018 · Alpöge's proof: mutants of the statement

Registered on 2026-11-25, before writing the Lean proofs, before writing `experiments/TC018/` and before compiling anything with Mathlib `0df444a`.
The readable version is in [`features/alpoge/06-mutantes-del-enunciado.feature`](../../features/alpoge/06-mutantes-del-enunciado.feature).

AI use: written and run by an AI assistant (Claude Code, Opus 5.5, as a subagent on Cristian's MacBook) at the request of Cristian Guerra. The predictions come from the assistant's reasoning and from the brief. **It is not an independent reproduction.**

## What is checked

Alpöge's `src/Statements.lean` defines the four statements that `Main` proves. If a statement says less than it seems to, the proof proves less than is announced. Here **one symbol** of a statement is changed and the question is whether the change matters: a mutant that Lean refutes (KILLED) shows that the original symbol is doing work; an equivalent one (EQUIVALENT) shows that that symbol is redundant.

The oracle is **semantic**: `Main` is not compiled (that is the full-build phase), but bridge theorems that only import Mathlib and the original `Statements.lean`. Killing a mutant here means "Lean proves the mutant is false", not "Alpöge's proof stops compiling with the mutant".

## Fixed inputs

- `Statements.lean`, `Main.lean`, `lean-toolchain`, `lakefile.toml` and `lake-manifest.json` from the war tree, which comes from the `.tar.gz` `9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc`. Copy in `experiments/TC018/entradas-alpoge/` (commit `f8ef4c6`). Their SHA-256 match `manifests/files.sha256` of `tamnd/riemann-lean` at `54f24d40`; the run script computes them again.
- Lean project `lean-alpoge/`: `lean-toolchain` copied byte for byte (`leanprover/lean4:v4.33.1`), Mathlib `0df444a360eaa60ab8c11dca51a86af692955474` and the same `leanOptions` as Alpöge's `lakefile.toml`. `Statements.lean` is copied byte for byte.
- Official Mathlib cache (`lake exe cache get`). If it does not exist for `0df444a`, the blockage is declared and Mathlib is **not** compiled from source on the Mac mini without asking.
- Machine: Cristian's Mac mini (M2 Pro, 10 cores, 16 GB, macOS 26.2). Each run is wrapped in `tools/evidencia.py`, with a sealed log (`experiments/B0/sellar.py`) and an `asciinema` recording.
- FLINT (python-flint in a venv on the Mac mini) only for the numeric premise of M1 and M5.

## Verdicts

| Verdict | When |
|---|---|
| KILLED | Lean proves `¬ mutante` (¬ mutant) with only the standard axioms and without depending on Alpöge's proof |
| Conditional KILLED | Lean proves `premisa → ¬ mutante` (premise → ¬ mutant), the premise is numeric and FLINT certifies it with 128-bit balls. The premise stays as a hypothesis in Lean, not as an axiom |
| EQUIVALENT | Lean proves `mutante ↔ original` (mutant ↔ original) |
| UNDECIDED in Lean | Neither one nor the other within 90 minutes of development per mutant. It is published with what was proved (a reduction, a particular case) and with the mathematical argument written out, marked as not machine-checked |
| BLOCKED | The infrastructure does not allow running (cache, network, API missing in `0df444a`) |

Rules:
- **Mandatory guard.** Each bridge theorem passes an independence guard derived from `#guard_independent` (`scientific-qa-evidence/experiments/mathlib-controls/lean/QAControls/Guard.lean`, copied unchanged). Since `Main` is not imported here, the names `rhOfAll`, `allChi`, `claimAll` and `critAll` do not exist and the original guard cannot resolve them. The adapted version (a) looks for those four names as the **last component** of any constant in the theorem's closure, and (b) requires every constant in the closure to come from a module of `Init`, `Std`, `Lean`, `Mathlib`, `Batteries`, `Aesop`, `Qq`, `ProofWidgets`, `Plausible`, `ImportGraph`, `LeanSearchClient`, `Statements`, `QAGuard`, `TC018` or `TC023`. The guard is tested with a decoy (control C2).
- **Exit 0 is not "proved".** Each bridge theorem is judged by its `#print axioms`: only `propext`, `Classical.choice` and `Quot.sound`. If `sorryAx`, `Lean.ofReduceBool` or another appears, the theorem does not count.
- **Rejecting is not refuting.** A mutant that "does not compile" against something is not refuted; here only a proved refutation counts.
- The mutants are generated with a script from the original `Statements.lean`: the original text plus a `namespace` and **one** change. The script keeps the diff of each one.
- If something is run wrong, it is repeated with another id (`TC018-b`, …) and this is declared. The predictions are not adjusted after seeing results.

## Controls

| Id | What | Prediction |
|---|---|---|
| C0 | The original `Statements.lean` compiles with v4.33.1 and Mathlib `0df444a` (exit 0) and its SHA-256 match tamnd's manifest | PASS |
| C1 | `example : RiemannZetaZerosOnLine = RiemannHypothesis := rfl` (the brief's control) | Compiles: PASS |
| C2 | The guard detects a decoy: a theorem that depends on a constant named `critAll` and another that depends on a constant with that name in another namespace. Captured with `#guard_msgs` | The guard fails on both: PASS |
| C3 | The versions resolved in our `lake-manifest.json` match those in Alpöge's manifest for the 9 packages | They match: PASS |
| K-EQ | Neutral mutant: `1 / 2` → `2⁻¹` in `RiemannZetaZerosOnLine` | EQUIVALENT (the oracle does not kill everything) |

## Mutants and predictions

| Id | Statement | Change | Prediction | Witness or route |
|---|---|---|---|---|
| M1 | `RiemannZetaZerosOnLine` | `s.re = 1 / 2` → `s.re = 1 / 3` | **Conditional KILLED** | If `hardyZ a · hardyZ b < 0`, the intermediate value gives a zero `½ + it`, non-trivial and ≠ 1, with real part ½ ≠ ⅓. FLINT certifies Z(14) < 0 < Z(15). In addition, without a premise: `M1 ∧ original → ζ no tiene ceros no triviales` (M1 ∧ original → ζ has no non-trivial zeros). If `0df444a` does not have `hardyZ`, Z is defined with Λ and this is declared |
| M2 | `RiemannZetaZerosOnLine` | Remove `(¬∃ n : ℕ, s = -2 * ((n : ℂ) + 1)) →` | **KILLED** | ζ(−2) = 0 and Re(−2) ≠ ½ (it is E1 of TC001, now with Alpöge's definition and Mathlib `0df444a`) |
| M3 | `DirichletLNonvanishingRightOfHalf` | Remove `(χ ≠ 1 ∨ s ≠ 1) →` | **Mathematically EQUIVALENT; UNDECIDED in Lean** (see below) | The only difference is the point χ = 1, s = 1. M3 ↔ original reduces to `∀ N [NeZero N], LFunction (1 : DirichletCharacter ℂ N) 1 ≠ 0`, a junk value |
| M4 | `DirichletLZerosOnLine` | `0 < s.re` → `0 ≤ s.re` | **KILLED** | N = 2, χ = 1 (trivial, not primitive), s = 0: L(χ, s) = (1 − 2^(−s))·ζ(s) and the Euler factor vanishes at s = 0. Real part 0 ≠ ½ |
| M5 (added) | `DirichletLNonvanishingRightOfHalf` | `1 / 2 < s.re` → `1 / 2 ≤ s.re` | **Conditional KILLED** | N = 1: L = ζ, and a zero on the critical line (same FLINT premise as M1) contradicts the "≠ 0" |

### M3 in detail (registered prediction)

- **M3a.** Lean proves `M3 → original` (M3 has one hypothesis fewer). Prediction: PASS.
- **M3b.** Lean proves `original → (∀ N [NeZero N], LFunction (1 : DirichletCharacter ℂ N) 1 ≠ 0) → M3`, that is, that everything depends on that junk value. Prediction: PASS.
- **M3c.** Case N = 1: `LFunction 1 1 = ζ(1) ≠ 0` in Lean. Prediction: PASS.
- **M3d.** General case (N ≥ 2) in Lean, with a 90-minute limit. Prediction: **not achieved** (UNDECIDED in Lean). My argument, from memory and without having read the definition in `0df444a`: Mathlib defines L(χ, s) = N^(−s)·Σ_j χ(j)·ζ_H(j/N, s), and at s = 1 the even Hurwitz part takes the value left by `1/(1 − s) = 1/0 = 0`. If that is so, the junk value would be (φ(N)/N)·[(γ − log 4π)/2 + log N + Σ_{p | N} log p/(p − 1)], which does not vanish: it is negative for N = 1 and positive for N ≥ 2. That argument **is not checked by a machine**: it is published marked as such.
- If M3d works out, it is a failed prediction (in the good sense) and is published as such. If some N gives `LFunction 1 1 = 0`, M3 is **false** and the verdict changes to KILLED; that is also published as is.

## What this does NOT show

- Nothing about whether Alpöge's proof is correct or about the truth of RH or GRH. The mutants measure **the statement**, not the proof.
- It does not say that `Main` rejects the mutants: `Main` is not compiled here.
- The axioms of Mathlib declarations are read from the official cache, not from a build from source (that is TC022).
- M1 and M5 depend on FLINT for the sign of Z; the Lean kernel does not check that computation.
- It does not cover `PrimitiveDirichletLZerosOnLine` with `0 ≤ s.re`: the witness would need a non-trivial primitive even character (conductor ≥ 5) built by hand in Lean. It is left out.

## Seen before registering (declared)

- The text of Alpöge's `Statements.lean` and `Main.lean` (read from war; the hashes match tamnd).
- TC001: E1 (remove "non-trivial") was already KILLED, E2 (moved line) conditionally KILLED with FLINT and E3 (remove `s ≠ 1`) EQUIVALENT, all with Mathlib v4.36.0. The proofs in `lean/RH/Defs/ZetaCriticalLine.lean` and `Fronteras.lean` have already been read and will be reused.
- I have **not** read the source code of Mathlib `0df444a` or compiled anything with that version. The formula for the junk value in M3d comes from memory.
- The brief gives the predictions for M1 to M4 (with a question mark on M3 and M4); the ones above are mine.
