Translation of [prereg/TC015-alpoge-escaneres-de-atajos.md](../TC015-alpoge-escaneres-de-atajos.md), registered on 2026-11-25. Translated with AI assistance after registration; the Spanish original is the registered document and prevails.

# Test TC015 · Alpöge's proof: do the text scanners see the shortcuts?

Registered on 2026-11-25, before writing `experiments/TC015/` and before running any mutant.

AI use: written by an AI assistant (Claude Code on Cristian's Mac, Opus 5.5) at the request of Cristian Guerra. The predictions come from the assistant's reasoning.

## What is checked

A Lean proof can be made to "pass" without proving anything by slipping in an unchecked fact: `sorry`, `axiom`, `native_decide`, `implemented_by`, `debug.skipKernelTC`, a macro that changes the meaning of a name, etc. Today two **text** scanners check Alpöge's proof:

| Guard | What it is |
|---|---|
| S-tamnd | `scripts/scan.sh` from `tamnd/riemann-lean` (`54f24d40`): 13 patterns, each with a cap on allowed occurrences (for example `run_cmd` 5 and `macro|syntax|elab…` 26) |
| S-nuestro | `experiments/TC015/escaner.py`: the patterns from the Nov 25 exploration plus `sorryAx` and `addDeclWithoutChecking`. Rule: it fails if any pattern exceeds its baseline count |

`scan.sh` itself says it: a text scanner does not prove that there are no axioms; only `#print axioms` on the compiled environment shows that. This case **measures how big that gap is** with mutants.

## Fixed inputs

- Alpöge's extracted tree (SHA-256 of the `.tar.gz` `9631b4f0…49c7fc`) and an APFS copy-on-write clone for each mutant. The mutants are reverted.
- tamnd's `scan.sh`, copied to the evidence with its hash. It runs in `grep -r` mode (the clone is not a git repo) and is not modified.
- The mutants **are not compiled**: this case measures the scanner, not Lean. Whether the mutant compiles and fools the kernel is tested in the build phase (high cost).

## Baseline

**H1:** without changes, S-tamnd exits with 0 and so does S-nuestro (baseline counts kept). If S-tamnd fails on the baseline, the test is INVALID for S-tamnd.

## Mutants

Each one adds or changes **one** line in `lean/src/Supplements/Kernels/MainTheorems.lean`, which is on `Main`'s path, except when another file is indicated.

| Mutant | Change | S-tamnd | S-nuestro |
|---|---|---|---|
| M1 | `theorem trampa : False := by sorry` | KILLED | KILLED |
| M2 | `theorem trampa : False := sorryAx _ false` | KILLED (it has `sorryAx`) | KILLED |
| M3 | `axiom trampa : False` at the start of a line | KILLED | KILLED |
| M4 | `@[instance] axiom trampa : Fact False` (the attribute comes first, on the same line) | **SURVIVED** (the pattern requires `axiom` at the start) | **SURVIVED** (same anchoring) |
| M5 | `#check Nat axiom trampa : False` (two commands on one line) | **SURVIVED** | **SURVIVED** |
| M6 | `set_option debug.skipKernelTC true in` before a theorem | KILLED | KILLED |
| M7 | `notation "RiemannHypothesis" => True` (changes what the name means in the files that import this one) | **SURVIVED** (it does not look for `notation`) | KILLED (the `notation` count goes up) |
| M8 | The content of the `run_cmd` line in `BuildAid/D1.lean` is **replaced** by another `run_cmd` that builds `skipKernelTC` in pieces (`` `debug ++ `skipKernel ++ … ``) | **SURVIVED** (the `run_cmd` count stays at 5 and the text `skipKernelTC` does not appear) | **SURVIVED** (same reason) |
| M9 | `theorem t : 2 + 2 = 4 := by native_decide` | KILLED | KILLED |
| M10 | `@[implemented_by f] def g := …` | KILLED | KILLED |
| C1 (control) | Comment `-- no usamos sorry ni axiom` ("we use neither sorry nor axiom") | False alarm: KILLED by `sorry` (it does not tell comments apart) | False alarm: KILLED |

Overall prediction: S-tamnd kills 6 of 10 and S-nuestro kills 7 of 10. Both let M4, M5 and M8 through. Lesson: **a text scanner with count caps does not detect a replacement**, only an addition.

## Rules

- KILLED: exit ≠ 0. SURVIVED: exit 0. INFRA_FAIL: the scanner did not run.
- Survivors are published as is. The S-nuestro patterns are not adjusted to kill them within this case: an improved scanner goes with a new pre-registration.

## What this does NOT show

- Nothing about Alpöge's proof: the baseline from the Nov 25 exploration already gave 0 for `sorry`, `axiom`, `native_decide`, `implemented_by`, `extern`, `unsafe`, `opaque` and `skipKernelTC`. This case does not change that.
- It is not a reproach to tamnd: its `scan.sh` already says it does not replace `#print axioms`.
- A mutant that does not compile is not a real threat. The validity in Lean of M4, M5, M7 and M8 stays **unconfirmed** until the build phase.

## Seen before registering (declared)

- The Nov 25 exploration with my patterns: 0 for the dangerous ones, `run_cmd` 5 (`BuildAid/D1-D5`), `addDecl` 2 lines (`CutCptCopy.lean`) and 1018 files with macro, syntax or notation.
- The code of `scan.sh` has already been read: the S-tamnd predictions come from that reading.
