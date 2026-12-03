Español: [PLAN.md](PLAN.md) (original). If this translation differs from the original, the original prevails.

# Plan

Each phase is registered before it runs (`prereg/`), leaves its evidence with commands, versions, hashes and exit codes (`evidence/`), and publishes what fails as it is.

## Phase 0 · Inventory (before writing code)

- The official text of the problem at the Clay Institute (official description of the hypothesis) and its version pinned with a hash.
- The definition of the hypothesis in Mathlib (`RiemannHypothesis`) and in other repositories of formal statements; the version and commit of each one.
- Published numerical verifications of the zeros (height reached, method, whether the code is available) and public tables of zeros. Each number is cited with its source; nothing is taken as true from memory.
- Candidate tools: mpmath, FLINT/Arb (intervals), PARI/GP, Lean 4 + Mathlib.
- Output: `docs/INVENTARIO.md`, with what can really be audited and what cannot.

## Phase 1 · Bridge for the statement (like K1 in scientific-qa-evidence)

- Transcribe Clay's text into Lean, clause by clause (`bridges/ClayLiteral.lean`).
- Prove in Lean that it is equivalent to Mathlib's `RiemannHypothesis`, using only the standard axioms.
- Controls: a mutated statement (changing 1/2 to another value, removing "non-trivial") must NOT be equivalent; a cheating proof (`sorry`, a new axiom) must be refused by the dependency guard.
- Ask for an independent human review of the transcription (a point-by-point review sheet).

## Phase 2 · Recompute zeros (reproducibility and differential tests)

- Registered hypothesis: the first N zeros computed with two independent tools match the published table within the tolerance fixed before running.
- Count zeros up to a height T with Turing's method and compare with the Riemann–von Mangoldt N(T).
- Compare tools with each other: a disagreement is a finding (about the tool, the table or ourselves); the tolerance is never adjusted to hide it.

## Phase 3 · Mutate the checker (WAR Paradigm)

- Faults planted in the counting code: a sign error in Z(t), a skipped Gram point, insufficient precision, a badly closed interval.
- A registered prediction for each fault: which control catches it?
- PASS / KILLED / SURVIVED report; the survivors are published and classified (a bug in the checker or a blind spot).

## Phase 4 · Report

- `CLAIMS.md`: each claim with its evidence and its limits.
- What is NOT claimed: anything about the truth of the hypothesis.
- Ask for an independent reproduction.

## Rules

- No number from memory: each number carries a source or a command.
- The use of AI (writing, code, execution) is declared in each phase.
- Our own mistakes are corrected in public and stay on record.
