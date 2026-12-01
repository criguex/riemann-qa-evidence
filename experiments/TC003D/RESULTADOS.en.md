Spanish original: [RESULTADOS.md](RESULTADOS.md). Translated with AI assistance; if they differ, the Spanish original prevails.

# Test TC003D · Results

Pre-registration: [prereg/TC003D-motor-hasta-el-cero-un-millon.md](../../prereg/TC003D-motor-hasta-el-cero-un-millon.md), commit `257496d`, made before the new code and before opening `zeros6`. Code: commit `ba08098`, before running. Run on 2026-11-25 in a Linux x86_64 cloud container (Ubuntu 24.04.5, 4 vCPU shared with other agents, `nice -n 10`, two processes). An AI assistant (Claude) ran it at Cristian Guerra's request. Each step went through `tools/evidencia.py`; the evidence is in `evidence/TC003D/` and the six receipts say `cambios_sin_commit: false`. The zero lists (over 5 MB) are in `experiments/TC003D/salidas/`, ignored in git, with their SHA-256 in the receipts.

## The engine

| What | Value |
|---|---|
| Source | [src/main.rs](src/main.rs), SHA-256 `a23053c63b10663a1abde0bfc11000898c99715cce8302ee229e314fe3df84d7`. Copy of `experiments/TC003B/src/main.rs` (`13287606…`, untouched) with the three registered changes: 400-term table, zeros in [t₀, t₁) and mutants M6 and M7. The full diff is in `evidence/TC003D/TC003D-build.out` |
| Build | rustc 1.97.0 (2d8144b78 2026-07-07), cargo 1.97.0, `--release --locked`, no crates |
| Binary | `tc003d-motor`, SHA-256 `b15581fb0adcce531ea0963c77d055d89ba719fab75de335e38f9e50a3cb6511`. It depends on the machine (DEF-13) |
| Table | `zeros6.gz`, copied from the zeros worktree to `experiments/TC003D/datos/` (ignored); SHA-256 `6acacb4707c429bf368f32823a8eef0e0737b6318d3e144c78975a4986d155da`, same as expected |
| Oracle | python-flint 0.9.0 (FLINT 3.6.0), 128 bits: N(t) at the 102 block boundaries, Z in H0 and the 199 zeros of S (`evidence/TC003D/oraculo.json`, 5.3 s). N(1000) = 649 and N(600,270) = 1,000,000 |

## Declarations

- **Smoke tests before the registered runs, on unregistered values** (scratchpad scripts, no receipt; they are not results):
  - Z at t = 600,500.5, 650,123.375, 700,000.25 and 900,000.125 against FLINT: differences ≤ 3.7·10⁻¹⁵. With M7 at those points: 2.1·10⁻¹⁰ to 1.4·10⁻⁹. With M6, at t = 50.5 and 60.25 the error goes from 2.5·10⁻⁷ and 1.5·10⁻⁷ to 7.9·10⁻⁷ and 1.3·10⁻⁶.
  - Zeros in [600,300, 601,300): 1823 of 1823, within ≤ 1.17·10⁻¹⁰ of FLINT, in 0.79 s.
  - A harness ran `correr_d.py` on that same stretch with the real `zeros6` (B1 and B2 disabled so as not to see registered values). The controls responded. The baseline stayed within ≤ 2.885·10⁻⁹ of the table. M6 gave the same as the baseline. M7 **passed** the table there (worst 3.379·10⁻⁹) and failed H0. All this was after the pre-registration (`257496d`): the predictions were already fixed.
- **Format of `zeros6`:** before writing the reader only its first two lines were looked at (9 decimals, right-aligned).
- **Our own error while drafting the pre-registration:** the assistant first wrote, from memory, a made-up SHA-256 for TC003B's zero list. It replaced it with the receipt's (`f096a1dd…`) before committing the pre-registration.
- **No deviations from the procedure.** No run took more than 3 min.

## Regression (`evidence/TC003D/regresion.json`)

| | Registered criterion | Observed | Verdict |
|---|---|---|---|
| P · same engine | text identical to TC003B's 99,351 lines in [1000, 74,921) | 99,351 of 99,351 lines equal. The compressed list has the same SHA-256 as TC003B's (`f096a1dd…`) | Holds |

## Hypotheses (range [1000, 600,270); `evidence/TC003D/real.json`)

| | Registered prediction | Observed | Verdict |
|---|---|---|---|
| H0 · value of Z | 100 points with \|Z_motor − Z_FLINT\| ≤ Gabcke's bound + 10⁻¹² + radius | 100 of 100; largest difference 3.2·10⁻¹²; the worst point uses 0.57 of the bound | Holds |
| H1 · count by blocks | the 101 blocks agree with FLINT; total 999,351 | 101 of 101; 999,351 zeros | Holds |
| H2 · zeros6 | all within ≤ 5·10⁻⁹ | 0 failures of 999,351; worst 3.061·10⁻⁹ (zero 991,045) | Holds |
| H3 · live FLINT (S, 199 indices) | all within ≤ 10⁻⁹ + radius | 0 failures; worst 1.14·10⁻¹⁰ (zero 999,924) | Holds |
| B1 · TC003B's P1 | medians e_K/e_{K−1} ≤ 0.5 | same values as TC003B's pilot | Holds |
| B2 · TC003B's P2 | e₄ ≤ Gabcke's bound at 80 points | 80 of 80; 0.70 of the bound, as in TC003B | Holds |

The engine took 152 s of wall time (two processes; 4 min 59 s of CPU) for the 999,351 zeros, with 37.9 million evaluations of Z. There were 3422 refined Gram blocks (up to 128 substeps), no incomplete block and no extra sign change.

## Controls

| | What was broken | Should happen | Observed | Verdict |
|---|---|---|---|---|
| C1 | one zero shifted by 10⁻⁷ (zero 886,267, seed 20261125) | H2 fails only there | fails only at zero 886,267 | Responds |
| C2 | list without the first zero | H2 fails in > 99 % | 999,350 of 999,350 | Responds |
| C3 | H2 with tolerance 10⁻¹² | fails > 50 % | 997,013 of 999,351 | Responds |
| C4 | list without C1's zero | H1 fails only in its block | only [534,000, 540,000) fails: 10,843 against 10,844 | Responds |
| C5 | `zeros6` against FLINT on S | ≤ 4·10⁻⁹ + radius | worst 2.47·10⁻⁹ | Responds |
| C6 | engine self-test | passes | passes in all three processes | Responds |
| C7 | SHA-256 of `zeros6.gz` | same as expected | same | Responds |

All seven controls responded: the run is valid.

## Mutants (WAR)

Verdict guards: G1 = count by blocks (H1) and G2 = `zeros6` (H2). Each mutant ran the full range (`evidence/TC003D/M6.json`, `M7.json`).

| Mutant | Registered prediction | G1 | G2 | Other guards | Verdict |
|---|---|---|---|---|---|
| Baseline | PASS | 101 of 101 blocks | 0 failures | all pass | **PASS** |
| M6 · miswritten C₄ constant | **SURVIVED**: G1 and G2 pass; B1 passes; B2 fails at ≥ 1 point; H0 fails at t = 3000 and not above 15,000; H3 passes | passes | **fails at 2 zeros**: 693 (diff. 6.83·10⁻⁹) and 694 (7.31·10⁻⁹), both at t ≈ 1055 | B1 passes (medians e₄/e₃ 0.439 and 0.316, against 0.5); B2 fails at 79 of 80 points (up to 115 times the bound); H0 fails at t = 3000, 9000 and 21,000; H3 passes | **KILLED**. **The prediction failed** |
| M7 · phase in f64 | **KILLED by G2** (low confidence), at a few zeros with t > 10⁵ and small \|Z′\|; G1 passes; H0 fails higher up; B1 and B2 pass | passes | **fails at 2 zeros**: 711,138 (t ≈ 439,935, \|Z′\| = 0.119, diff. 9.4·10⁻⁹) and 999,405 (t ≈ 599,943, \|Z′\| = 0.121, diff. 5.3·10⁻⁹) | H0 fails at 98 of 100 points (from t = 15,000; Z with error up to 1.9·10⁻⁹); H3 passes (worst 6.3·10⁻¹⁰); B1 and B2 pass | **KILLED**, as predicted |

WAR score: 2 of 2 mutants killed. Predictions: M7's held; **M6's failed**. G1, B1, B2 (in direction) and H3 came out as predicted; G2 did not, and H0 also failed at t = 21,000.

Shift of each mutant relative to the baseline, at the failing zeros (all three lists have a receipt): M6, +6.614·10⁻⁹ (zero 693) and −7.056·10⁻⁹ (zero 694); M7, −9.080·10⁻⁹ (zero 711,138) and +4.191·10⁻⁹ (zero 999,405). In the baseline those four zeros were within ≤ 1.14·10⁻⁹ of the table.

## Unpredicted observations

- **The hand calculation for M6 fell short by about 30 times.** At zero 694, the shift of 7.06·10⁻⁹ with |Z′| = 0.886 gives ΔZ ≈ 6.3·10⁻⁹ at t ≈ 1055. The pre-registration's calculation gave ~2·10⁻¹⁰ at t = 1000. Interpretation, unverified: the calculation used the value of the Ψ⁽¹²⁾ term at p = ½, but at t ≈ 1055, p = √(t/2π) − N ≈ 0.96, near the edge, where that high derivative is much larger. The same would explain why B2 fails at 79 points and not at «at least one».
- **G2 killed M6 only because of the two lowest zeros of the range** (t ≈ 1055). With a slightly larger t₀, G2 probably would not have seen it (inference, not measured). B1 does not see it either, although it came close to its threshold (0.439 against 0.5).
- **TC003B would also have caught it** (inference, not measured): its H3 and H4 compared all zeros from t = 1000 with FLINT at 10⁻⁹, and M6 shifts the zeros at t ≈ 1055 by about 7 times that.
- **Double-double is needed for this tolerance.** With the phase in f64, Z has an error of up to 1.9·10⁻⁹ higher up. Two zeros with |Z′| ≈ 0.12 cross the tolerance. The median difference with the table barely changes: 3.20·10⁻¹⁰ in M7 against 3.18·10⁻¹⁰ in the baseline. Without those small-slope zeros, M7 would have survived, as happened in the harness on [600,300, 601,300).
- **The assumption |Z′(γ)| ≥ 0.1 held with little margin.** The smallest slope was 0.110 (zero 839,026, t ≈ 511,464.90), and M7's two failures are at 0.119 and 0.121.
- **The baseline's worst case against `zeros6` (3.061·10⁻⁹, zero 991,045) is, in all likelihood, a table error.** The engine is within ≤ 1.14·10⁻¹⁰ of FLINT on S. But at that zero there is no FLINT value to confirm it.
- **The regression is bit-for-bit identical.** The new binary produced, on the same machine, the same compressed list as TC003B (SHA-256 `f096a1dd…`).

## What this shows and what it does NOT show

- **Shows:** our own engine, without FLINT, Arb, MPFR or mpmath, finds the 999,351 zeros between t = 1000 and zero 10⁶. They agree block by block with FLINT's exact count and each is within ≤ 5·10⁻⁹ of `zeros6` (worst 3.061·10⁻⁹) and within ≤ 1.14·10⁻¹⁰ of FLINT at 199 zeros. The guards kill the two new mutants, but M6 only because of two zeros at the lower edge, and against the prediction. Without double-double (M7), two small-slope zeros fall out of tolerance.
- **Does NOT show:** anything about the truth of the Riemann hypothesis: locating zeros up to a height is evidence, not proof. The engine is not rigorous (f64 and double-double without intervals; its bound assumes |Z′| ≥ 0.1, and that assumption only just held). That there are no zeros off the line is said by FLINT's count. Zeros with t < 1000 are not covered. It is not an independent reproduction by another person: an AI assistant wrote and ran it.

## Pending

- Compare the engine's 999,351 zeros with FLINT's when the FLINT agent finishes the million; in particular zero 991,045.
- Confirm at the primary source the formulas for C₁…C₄, θ and Gabcke's constant (still pending since TC003B).
- A guard on the value of Z near t₀ is needed for errors like M6's; with the table alone, detecting it depends on where the range starts.
