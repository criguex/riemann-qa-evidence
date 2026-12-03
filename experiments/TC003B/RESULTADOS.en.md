Spanish original: [RESULTADOS.md](RESULTADOS.md). Translated with AI assistance; if they differ, the Spanish original prevails.

# Test TC003B · Results

Pre-registration: [prereg/TC003B-motor-riemann-siegel.md](../../prereg/TC003B-motor-riemann-siegel.md), commit `22853f8`, made before writing the engine. Code: commit `2b245cd`, before running. Run on 2026-11-25 in a Linux x86_64 cloud container (Ubuntu 24.04.5, 4 shared vCPU, `nice -n 10`, one thread). An AI assistant (Claude) ran it at Cristian Guerra's request. Each run went through `tools/evidencia.py`; the evidence is in `evidence/TC003B/` and the nine receipts say `cambios_sin_commit: false`.

## The engine

| What | Value |
|---|---|
| Language | Rust, standard library only, no crates (`Cargo.lock` with no dependencies). It does not use FLINT, Arb, MPFR or mpmath |
| Source | [src/main.rs](src/main.rs), SHA-256 `13287606d6180f3eadd083d84c79b701b7af169a51d0b94e985b8db0ada902ae` |
| Build | rustc 1.97.0 (2d8144b78 2026-07-07), cargo 1.97.0, LLVM 22.1.6, `--release --locked`, without `target-cpu=native` (`evidence/TC003B/TC003B-build.*`) |
| Binary | `tc003b-motor`, SHA-256 `9e4714bf858e3e3de081d7d61aff3726746a68a19bbe212491041357198d5916`. It depends on the machine and the compiler (DEF-13): what is reproducible is the source code and the outputs, not this hash |
| Method | Z(t) by Riemann–Siegel with C₀…C₄; Ψ by its Taylor series around p = ½ (Cauchy integral, 256 points, 100 coefficients); asymptotic θ(t) with exact Bernoulli numbers; phase θ − t ln n in double-double; search by Gram blocks (4 to 1024 substeps) and bisection |
| Oracle | python-flint 0.9.0 (FLINT 3.6.0), 128 bits, Python 3.13.18: only N(t), Z(t) and reference zeros (`evidence/TC003B/oraculo.json`, 5.3 s) |

## Declarations

- **Unconfirmed sources.** No primary source (Wikipedia, arXiv, AMS, Göttingen) could be opened from the session. The formulas for C₁ to C₄ and for θ are from memory; Gabcke's bound (0.017·t^{−11/4}) comes from abstracts of two papers that cite it. Before registering, the assistant corrected the C₄ constant (from 5096079360 to 24·96⁴ = 2038431744) by checking by hand against another remembered table. All this is in the pre-registration and the pilot puts it to the test.
- **Smoke tests before the registered runs, on unregistered values** (scratchpad scripts, no receipt; they are not results):
  - Z at t = 75,000.25, 80,000.125, 100,000.5, 75,123.375 and 90,001.0625 against FLINT: differences ≤ 2.6·10⁻¹⁵. With mutant M1 at those points: 5·10⁻⁶ to 9·10⁻⁶.
  - Zeros in [75,000, 75,400]: 598 of 598, within ≤ 1.5·10⁻¹¹ of FLINT, in 0.14 s.
  - A harness that ran `correr.py` over [75,000, 75,600] with a fake table made with FLINT: the controls responded and the five mutants already died there; M2, M3, M4 and M5 also by count, M1 not. The predictions had been fixed before (commit `22853f8`).
- **A minor difference from the pre-registration.** In H0 and P2 the bound used is 0.017·t^{−11/4} + 10⁻¹² **plus the radius of the FLINT ball**. The maximum radius was 4.4·10⁻³²: it changes no verdict.
- **No other deviations.** No run took more than 30 s; the range did not have to be reduced.

## Pilot (outside the registered range; `evidence/TC003B/piloto.json`)

| | Registered criterion | Observed | Verdict |
|---|---|---|---|
| P1 · each term helps, t ∈ [100, 200) (10 points) | median e_K/e_{K−1} ≤ 0.5 | e₁/e₀ = 0.114; e₂/e₁ = 0.0096; e₃/e₂ = 0.205; e₄/e₃ = 0.063 | Holds |
| P1 · each term helps, t ∈ [200, 1000) (80 points) | median e_K/e_{K−1} ≤ 0.5 | e₁/e₀ = 0.059; e₂/e₁ = 0.0051; e₃/e₂ = 0.137; e₄/e₃ = 0.025 | Holds |
| P2 · Gabcke's bound, t ∈ [200, 1000) | e₄ ≤ 0.017·t^{−11/4} + 10⁻¹² | 80 of 80; the largest e₄ is 0.70 of the bound | Holds |
| P3 · zeros in [200, 1000) | 570 = N(1000) − N(200) = 649 − 79, and each within ≤ 10⁻⁷ of the B2 file | 570; worst difference 2.89·10⁻⁹ | Holds |

Median error of Z in [200, 1000) by the terms used: 2.4·10⁻⁴ (C₀ only), 1.4·10⁻⁵, 6.4·10⁻⁸, 7.5·10⁻⁹ and 1.6·10⁻¹⁰ (C₀…C₄).

**Correction to the pre-registration (our own error).** The pre-registration said that P1 would catch a miswritten coefficient «like 5096079360 in C₄». Reviewed after running, with a hand calculation that **was not measured**: that constant changes C₄ by 4 % near p = ½, so e₄/e₃ would stay well below 0.5. P1 only catches badly miswritten coefficients. What bounds an error like that is P2 (and H0): by the same calculation, at t ≈ 500 that error would exceed Gabcke's bound. Measuring it requires a new mutant with its own pre-registration.

## Hypotheses (range [1000, 74,921]; `evidence/TC003B/real.json`)

| | Registered prediction | Observed | Verdict |
|---|---|---|---|
| H0 · value of Z | 296 points with \|Z_motor − Z_FLINT\| ≤ 0.017·t^{−11/4} + 10⁻¹² | 296 of 296; largest difference 3.6·10⁻¹¹; the worst point uses 0.68 of the bound | Holds |
| H1 · count | 99,351 zeros = N(74,921) − N(1000) = 100,000 − 649 | 99,351 | Holds |
| H2 · Odlyzko table | all within ≤ 4·10⁻⁹ | 0 failures of 99,351; worst 2.994·10⁻⁹ (zero 42,358) | Holds |
| H3 · live FLINT (S, 301 indices) | all within ≤ 10⁻⁹ + radius | 0 failures of 301; worst 6.43·10⁻¹¹ (zero 694) | Holds |
| H4 · archived FLINT (B2), all | all within ≤ 10⁻⁹ + radius | 0 failures of 99,351; worst 6.43·10⁻¹¹ (zero 694) | Holds |

The engine took 14.1 s for the 99,351 zeros: 4,083,919 evaluations of Z, 88,312 Gram blocks, 296 refined blocks (up to 32 substeps), no incomplete block and no extra sign change.

## Controls

| | What was broken | Should happen | Observed | Verdict |
|---|---|---|---|---|
| C1 | one zero shifted by 10⁻⁷ (j = 1247, zero 1896, seed 20261125) | H2 and H4 fail only there | H2 and H4 fail only at that index | Responds |
| C2 | list without the first zero | H2 fails in > 99 % | 99,350 of 99,350 | Responds |
| C3 | H2 with tolerance 10⁻¹² | fails > 50 % | 99,112 of 99,351 | Responds |
| C4 | list missing one zero | H1 fails | 99,350 ≠ 99,351 | Responds |
| C5 | B2 file against live FLINT 3.6.0, on S | they agree within the radii | worst difference 7.2·10⁻¹⁵, within the radii | Responds |
| C6 | engine self-test | passes | π: high part equal to `f64::consts::PI`, low part within 4.9·10⁻³² of sin(PI); ln 6 − ln 2 − ln 3 = 0; Ψ series against the direct formula: 1.9·10⁻¹⁵; θ coefficients: 1/48, 7/5760, 31/80640, 127/430080, 511/1216512 | Responds |

All six controls responded: the run is valid (exit code 0).

## Mutants (WAR)

Guards from the brief: G1 = count (H1) and G2 = table (H2). Each mutant ran the full registered range (`evidence/TC003B/M1.json` … `M5.json`).

| Mutant | Prediction | G1 count | G2 table (failing) | H0 / H3 / H4 | Verdict |
|---|---|---|---|---|---|
| Baseline | PASS | 99,351 | 0 | pass | **PASS** |
| M1 · without C₁ | KILLED by G2; G1 does not see it | 99,351: passes | 99,213 of 99,351; median shift 1.7·10⁻⁶, maximum 4.6·10⁻⁴ | all three fail | **KILLED** by G2, as predicted; survives the count, as predicted |
| M2 · without correction | KILLED by G2; G1 likely | 98,529 (822 fewer): fails | 98,529 of 98,529 | fail | **KILLED** by G1 and G2 |
| M3 · θ with flipped sign | KILLED by G1 and G2 | 138,480 (39,129 more): fails | 138,480 of 138,480 | fail | **KILLED** by G1 and G2 |
| M4 · f32 in the main sum | KILLED by G2; G1 likely | 99,385 (34 more): fails | 99,385 of 99,385 | fail | **KILLED** by G1 and G2 |
| M5 · sum up to N − 1 | KILLED by G1 and G2 | 95,875 (3476 fewer): fails | 95,875 of 95,875 | fail | **KILLED** by G1 and G2 |

6 of 6 results match what was registered. WAR score: 5 of 5 mutants killed, none survives. The only one that dodges a guard is M1, which passes the count: it is a **blind spot of the count**, predicted, which the table covers.

In M2 to M5 the comparison with the table is by index, so after the first missing or extra zero everything is misaligned: that is why their maximum differences range from units to thousands. The real shift of each zero shows in the first one of the range: 0.029 in M2, 1.2 in M3, 1.1·10⁻⁵ in M4 and 0.075 in M5.

## Unpredicted observations (without interpretation, except where stated)

- **The engine is much more precise than the tolerance.** Against FLINT, over the 99,351 zeros: median 2.5·10⁻¹², 99th percentile 1.4·10⁻¹¹, maximum 6.4·10⁻¹¹ (zero 694, t ≈ 1055.0) and none above 10⁻¹⁰. The registered tolerance (10⁻⁹) ended up 15 times above the worst case.
- **The worst case of H2 belongs to the table, not to the engine.** At zero 42,358, Odlyzko gives 34913.194702637, FLINT 34913.1947026340069 and the engine 34913.194702634006. Almost all of H2's margin (4·10⁻⁹) is used up by the table's own error, which B2 had already measured at 2.99311·10⁻⁹.
- **Gabcke's bound is tight at t ≈ 200–1055.** The real error of Z reached 0.70 of the bound in the pilot and 0.68 in H0. The bound, seen in secondary sources, held, but with less than a factor of 2 of margin.
- **M1 passes the table at 138 zeros (0.14 %)** and stays within ≤ 10⁻⁹ of FLINT at 46. Unverified: these are possibly zeros where C₁(p) ≈ 0 (C₁ is odd around p = ½). A guard that looked at few zeros might not see this mutant; H3 (301 of 301 fail) did see it.
- **The engine's internal check also saw M2, M3, M4 and M5**, even though it was not registered as a guard: incomplete Gram blocks in M2 (411) and M5 (1738), and extra sign changes in M3 (39,128) and M4 (34). With M1, that check saw nothing (0 and 0).
- **The assumption |Z′(γ)| ≥ 0.1 held over the whole range:** the smallest estimated slope was 0.148 (zero 95,248, t ≈ 71,732.90). At the Lehmer pair 6709–6710 the slopes are 0.415 and −0.427, and the engine gives 7005.062866174921 and 7005.100564672647, within less than 10⁻¹² of R0's FLINT values.

## What this shows and what it does NOT show

- **Shows:** an engine written from scratch in Rust, without FLINT, Arb, MPFR or mpmath, finds the 99,351 zeros of Z(t) between t = 1000 and 74,921, exactly the same number FLINT gives, and each one matches Odlyzko's table within ≤ 4·10⁻⁹ and FLINT within ≤ 6.4·10⁻¹¹. With that, test A's agreement no longer depends on a single implementation (DEF-08). The count and table guards kill the five mutants; the count alone does not see the missing C₁.
- **Does NOT show:** anything about the truth of the Riemann hypothesis. Locating zeros up to a height is evidence, not proof. The engine is not rigorous: it uses f64 and double-double without intervals, and its error bound depends on a constant seen only in secondary sources and on the assumption |Z′| ≥ 0.1. That there are no zeros off the line in this stretch is said by FLINT's count, not by the engine. Zeros with t < 1000 are not covered. It is not an independent reproduction by another person: an AI assistant wrote and ran it, and FLINT remained the referee of the count.

## Pending

- Confirm at the primary source the formulas for C₁…C₄, θ and Gabcke's constant (Gabcke's 1979 thesis; Arias de Reyna, Math. Comp. 80 (2011) 995–1009) when there is access.
- The full TC-003 (one million zeros against `zeros6`) was not run: `zeros6` is not in the repo and the engine's time at those heights is unmeasured.
