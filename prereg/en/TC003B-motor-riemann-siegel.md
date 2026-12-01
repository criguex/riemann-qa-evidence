Translation of [prereg/TC003B-motor-riemann-siegel.md](../TC003B-motor-riemann-siegel.md), registered on 2026-11-25. Translated with AI assistance after registration; the Spanish original is the registered document and prevails.

# Test TC003B · Our own Riemann–Siegel engine in Rust, against FLINT and Odlyzko's table

Registered on 2026-11-25, before writing the engine and the scripts, and before computing any value with them.

AI use: this pre-registration, the engine, the scripts and the runs are done by an AI assistant (Claude) at the request of Cristian Guerra.

## Why this test exists

It is the second engine of TC-003 and answers DEF-08 of the [external plan review](../../plan-externo/v1.0/REVISION.md): the plan proposed "Rust + Arb" and "C++ + FLINT" as independent agents, but Arb is inside FLINT 3. In this repo FLINT is already both tool and guard (test C). Here an engine is written that **does not use FLINT, Arb, MPFR or mpmath**: Rust with only the standard library, no crates. FLINT remains only as an external oracle.

## The engine (what will be written)

`experiments/TC003B/` (Rust, `cargo build --release`, no dependencies, no `target-cpu=native`).

- **Z(t) by Riemann–Siegel:** Z(t) = 2 Σ_{n≤N} n^{−1/2} cos(θ(t) − t ln n) + (−1)^{N−1} (t/2π)^{−1/4} Σ_{k=0}^{4} C_k(p) (t/2π)^{−k/2}, with N = ⌊√(t/2π)⌋ and p = √(t/2π) − N.
- **Coefficients:** Ψ(p) = cos(2π(p² − p − 1/16)) / cos(2πp); C₀ = Ψ; C₁ = −Ψ⁽³⁾/(96π²); C₂ = Ψ⁽²⁾/(64π²) + Ψ⁽⁶⁾/(18432π⁴); C₃ = −Ψ⁽¹⁾/(64π²) − Ψ⁽⁵⁾/(3840π⁴) − Ψ⁽⁹⁾/(5308416π⁶); C₄ = Ψ/(128π²) + 19Ψ⁽⁴⁾/(24576π⁴) + 11Ψ⁽⁸⁾/(5898240π⁶) + Ψ⁽¹²⁾/(2038431744π⁸).
- **How they are evaluated:** Ψ is entire (the zeros of cos 2πp, p = ¼ + k/2, also cancel the numerator). The engine computes its Taylor series around p = ½ with Cauchy's integral formula (256 points on the circle of radius 1, 100 coefficients) and differentiates term by term. That way it does not divide by cos 2πp near p = ¼ and ¾.
- **θ(t):** asymptotic expansion θ(t) = (t/2) ln(t/2π) − t/2 − π/8 + Σ_{k=1}^{5} (1 − 2^{1−2k}) |B_{2k}| / (4k(2k−1) t^{2k−1}), with the Bernoulli numbers computed in the program as exact fractions (1/48, 7/5760, …). The first omitted term (k = 6) is less than 10⁻³⁰ for t ≥ 100.
- **Precision:** the phase θ(t) − t ln n is computed in double-double (≈ 32 digits) and reduced modulo 2π; the cosine and the sum, in f64. Reason: in pure f64, at t ≈ 7.5·10⁴ the phase is ≈ 3.1·10⁵ and its ulp is 5.8·10⁻¹¹, that is ~10⁻¹⁰ rad of error per term, of the order of the tolerance below. π (Machin's formula), ln 2 and ln n (atanh series) are computed in double-double inside the program, not copied.
- **Zero search:** Gram points g_n (θ(g_n) = nπ, by Newton). Blocks between "good" Gram points ((−1)ⁿ Z(g_n) > 0); 4 substeps per Gram interval; if a block of m intervals shows fewer than m sign changes (Rosser's rule, used only as a heuristic), the mesh is doubled up to 1024 substeps and, if that is not enough, the block is reported as incomplete. Each sign change is refined by bisection down to adjacent floats or width ≤ 2·10⁻¹². Output with 12 decimals.
- **Self-test at startup:** π in double-double against `f64::consts::PI` (high part equal; low part against sin(PI) to ≤ 10⁻³¹); ln 6 = ln 2 + ln 3 in double-double to ≤ 10⁻³⁰; the Ψ series against the direct formula at p = 0, 0.05, …, 1 (without the points within 0.05 of ¼ and ¾) to ≤ 10⁻¹³.

### Sources for the formulas and the error bound (what could and could not be confirmed)

- No primary source could be opened from this session: en.wikipedia.org and arxiv.org do not resolve, and ams.org, ediss.uni-goettingen.de and mit.edu do not respond (container network). There were only summaries from a web search engine (Nov 25, 2026).
- **C₀:** a summary of arXiv:2610.03728 writes C₀(p̂) = cos(A − B)/cos B with A = 2πp̂² − π/8 and B = 2πp̂: it is the same Ψ. Confirmed only by that summary.
- **C₁ to C₄:** formulas **from the assistant's memory** (standard form attributed to Gabcke 1979 and Edwards 1974). Two indirect checks, without the source: (a) a summary of arXiv:1811.01130 says that only derivatives of order ≡ 3m (mod 4) appear in C_m, and the ones above satisfy that; (b) a summary of arXiv:2503.09519 gives the denominators 2⁵·3²·π⁴ and 2⁴·π² for C₂, which match 18432π⁴ and 64π² if its variable is z = 2p. In addition, the assistant checked the formulas by hand against the Taylor coefficients it remembers from G. Pugh's thesis (1992), which it could not open either: C₁, C₂ and C₃ match to 6 digits; **C₄ did not match** the constant it first remembered (5096079360) and does match 2038431744 = 24·96⁴ (the 96^k·k! pattern of C₁, C₂ and C₃). 24·96⁴ is used. All of this stays **unconfirmed** at the source and is put to the test by the pilot (below).
- **Error bound:** |R₄(t)| < 0.017·t^{−11/4} for t ≥ 200 (error when using C₀…C₄), attributed to W. Gabcke, *Neue Herleitung und explizite Restabschätzung der Riemann-Siegel-Formel*, thesis, Göttingen, 1979 (https://ediss.uni-goettingen.de/handle/11858/00-1735-0000-0022-6013-8). Secondary source seen only in summaries: arXiv:2503.09519 (Kuznetsov) and arXiv:1607.00709 (Bober and Hiary). **Unconfirmed** in the primary source. It is 8.0·10⁻⁹ at t = 200 and 9.6·10⁻¹¹ at t = 1000.
- **θ(t):** expansion from memory (it comes from Stirling's series for ln Γ); not confirmed in a source opened in this session. H0 puts it to the test (Z against FLINT).

## Starting height and range (fixed here)

- **t₀ = 1000, T = 74,921.** T lies between zero 100,000 (74,920.83) and zero 100,001 (74,921.93) (test A).
- Why t₀ = 1000: Riemann–Siegel is asymptotic and loses precision lower down. Gabcke's bound only holds from t = 200, and at t = 1000 it is already down to 9.6·10⁻¹¹ in Z. If |Z′(γ)| ≥ 0.1 at the zero, the location error from truncation is ≤ 10⁻⁹. Between 200 and 1000 the bound in Z reaches 8·10⁻⁹: that stretch is left for the **pilot**, not for the hypotheses. The zeros with t < 1000 (the first 649) are not covered by this test; they are covered by A, against FLINT.

## Fixed inputs

| Input | Version or SHA-256 |
|---|---|
| Odlyzko's table `evidence/A/zeros1.gz` | `0d17d50f8b2a8bd128219ea03c8bce55d7d947ec8f27d7f56f30973c2e91bad0` |
| FLINT zeros archived in B2, `evidence/B2/flint_ceros.txt` (python-flint 0.6.0, 64 bits, Mac; receipt `evidence/B2/flint.run.json`) | `5562bb2aa73505afd4fac8613ff4c9b50d9827bac04734ae3a44c6b16a5a7a21` |
| Rust | rustc 1.97.0 (2d8144b78 2026-07-07), cargo 1.97.0, x86_64-unknown-linux-gnu; no crates |
| Oracle | Python 3.13.18, python-flint 0.9.0 (FLINT 3.6.0), 128 bits. Only for exact N(t), zeros and reference Z(t) |
| Engine and script code | written after this pre-registration; its SHA-256 and the binary's stay in each receipt |

The binary depends on the machine (DEF-13): what is reproducible is the source code and the outputs.

## Hypotheses (range [1000, 74,921])

| | Prediction | Verdict rule |
|---|---|---|
| **H0** · value of Z | At t = 1000 + 250j (j = 0…295; 296 points), \|Z_engine(t) − Z_FLINT(t)\| ≤ 0.017·t^{−11/4} + 10⁻¹² | Holds if all 296 points comply. Z_FLINT = Re(e^{iθ} ζ(½ + it)) with θ = Im ln Γ(¼ + it/2) − (t/2) ln π, in 128-bit balls. The 10⁻¹² covers the rounding of the sum in f64 |
| **H1** · count | Number of engine zeros in [1000, 74,921] = N(74,921) − N(1000), with exact N from FLINT | Exact equality |
| **H2** · table | For each engine zero j, \|γ̂_j − γ_Odlyzko(n₀ + j)\| ≤ 4·10⁻⁹, with n₀ = table zeros below 1000 | Holds if all comply. 4·10⁻⁹ = 3·10⁻⁹ (precision the table declares; maximum measured in B2: 2.99311·10⁻⁹) + 10⁻⁹ (engine) |
| **H3** · live FLINT | On the subset S = {650…749} ∪ {1000k : k = 1…100} ∪ {6709, 6710} ∪ {99,901…100,000} (301 indices), \|γ̂ − γ_FLINT\| ≤ 10⁻⁹ + radius | Holds if all comply |
| **H4** · archived FLINT | For every zero in the range, \|γ̂ − γ_B2\| ≤ 10⁻⁹ + radius, against `evidence/B2/flint_ceros.txt` | Holds if all comply |

All subtractions and comparisons of zeros are done in `decimal.Decimal` (40 digits), reading the numbers as text: the lesson of test B. The engine prints each zero with 12 decimals.

Why 10⁻⁹ for the engine: Gabcke's bound ≤ 9.6·10⁻¹¹ in Z (t ≥ 1000), divided by |Z′(γ)| ≥ 0.1, plus ≤ 1.5·10⁻¹¹ from the bisection. It is not a rigorous bound: it assumes |Z′(γ)| ≥ 0.1. The engine prints an estimate of Z′(γ) per zero so that assumption can be checked if a zero fails; the verdict does not change because of that.

## Pilot (range NOT registered for the hypotheses; it runs before everything else)

It validates the formulas from memory and Gabcke's bound where they are most demanding: low down.

| | What | Criterion |
|---|---|---|
| **P1** · each term helps | At t = 100, 110, …, 990 (90 points), error e_K = \|Z_K − Z_FLINT\| using C₀…C_K, K = 0…4 | Median of e_K / e_{K−1} ≤ 0.5 for K = 1…4, separately on [100, 200) and on [200, 1000). A miswritten coefficient (such as 5096079360 in C₄) does not reduce the error |
| **P2** · Gabcke's bound | The 80 points of P1 with t ≥ 200, with C₀…C₄ | e₄ ≤ 0.017·t^{−11/4} + 10⁻¹² at all of them |
| **P3** · low zeros | Engine zeros in [200, 1000) | Count = N(1000) − N(200) from FLINT, and each within 10⁻⁷ + radius of the B2 file |

If P1 or P3 fail because of a code error, it is fixed, declared, and the pilot is repeated before touching the registered range. If P2 fails (the real error exceeds Gabcke's bound), H0 is left without a basis: the test stops and a new pre-registration is written that declares what was seen.

## Controls (must respond; if one does not respond, the part it controls is INVALID)

| | What is broken | Must happen |
|---|---|---|
| **C1** · table comparator | Copy of the engine output with one zero (index chosen with seed 20261125) shifted by 10⁻⁷ | H2 and H4 fail at exactly that index and at no other |
| **C2** · offset | Copy without the first zero (indices shifted by one) | H2 fails for more than 99 % of the zeros |
| **C3** · tolerance | H2 with tolerance 10⁻¹² (below the table's 9-decimal rounding) | H2 fails for more than half of the zeros |
| **C4** · count | Copy without the zero from C1 | H1 fails (counts one less) |
| **C5** · reference | B2 file against live FLINT on S | They agree to ≤ B2 radius + live radius + 10⁻²⁰. Otherwise H4 is invalid |
| **C6** · engine self-test | — | The three startup checks pass. Otherwise everything is invalid |

## Engine mutants (one per run, the whole registered range)

Guards from the request: **G1** = H1 (count) and **G2** = H2 (table). A mutant dies (KILLED) if G1 or G2 fails; it survives (SURVIVED) if it passes both. H0, H3 and H4 are also reported, but they do not count for the verdict.

| | What is broken | G1 count | G2 table | Prediction |
|---|---|---|---|---|
| **M1** · no C₁ | The C₁ term is omitted | Passes | Fails | **KILLED by G2.** The C₁ term is of order 10⁻²·(t/2π)^{−3/4} (order of magnitude from memory): ~10⁻⁵ at the top, ~10⁻⁴ at t = 1000. It shifts the zeros far above 4·10⁻⁹, but much less than the gap between zeros: the count does not see it |
| **M2** · no correction | C₀…C₄ are omitted (remainder = 0) | Fails (medium confidence) | Fails | **KILLED by G2**, and probably by G1: the remainder is ~10⁻¹ and can erase or create pairs of close zeros |
| **M3** · θ with sign flipped | The phase uses −θ(t) inside Z(t) (cos(−θ − t ln n)); the Gram points do not change | Fails | Fails | **KILLED by G1 and G2**: it is another function |
| **M4** · f32 in the main sum | θ, t, ln n, the phase, the cosine and the sum in f32 | Fails (medium confidence) | Fails | **KILLED by G2**: at t ≈ 7.5·10⁴ the ulp of the phase in f32 is 0.03 rad. Probably also G1, through spurious signs near the zeros |
| **M5** · N = ⌊√(t/2π)⌋ − 1 | The main sum goes up to N − 1. p and the sign (−1)^{N−1} of the remainder keep the correct N (if they changed, p would leave [0, 1) and the Ψ series would be evaluated outside its validated range: that would be another mutation) | Fails | Fails | **KILLED by G1 and G2**: a term of size up to 2/√N ≈ 0.2–0.6 is missing |

Overall prediction: 5 of 5 KILLED. If a mutant survives, it is published and classified (real bug, blind spot or equivalent).

## What is done with the result

- Each hypothesis, control and mutant is published as is in `experiments/TC003B/RESULTADOS.md`, with indices, values and differences for whatever fails.
- The tolerances, the range and the predictions are not changed after seeing data. If the design turns out wrong, the test is declared INVALID and repeated with a new pre-registration that declares what was seen (as B → B2).
- If a run takes more than 20 min, it is stopped and declared; the range is not quietly shrunk.

## Evidence kept

`evidence/TC003B/`: receipt from `tools/evidencia.py` per run (compilation, oracle, pilot, real run, M1…M5), with prereg, commit, SHA-256 of inputs (code, binary, tables) and outputs, environment and exit code; `oraculo.json` (FLINT values); one JSON per run with each verdict; the engine's zero list, compressed. The rustc version and the binary's SHA-256 stay in the compilation receipt.

## Seen before registering (declared)

- Published results of A, B, B2, C and R0: N(74,921) = 100,000 and N(1000) = 649, so the prediction for H1 is 99,351; the maximum error of the table against FLINT is 2.99311·10⁻⁹ (B2); the Lehmer pair 6709–6710 is separated by 0.0377 (R0).
- The python-flint 0.9.0 documentation (when checking its API) shows zeros 1000 to 1009 with 10 digits and N(100) = 29.
- Web search summaries cited above (Nov 25, 2026).
- Calculations by hand or with simple arithmetic, without the engine: Gabcke's bound at t = 100, 200, 500, 1000, 7005 and 74,921; N = ⌊√(t/2π)⌋ at those heights; θ(74,921) ≈ 3.1·10⁵ and its ulp in f64 (5.8·10⁻¹¹) and in f32 (0.031); 24·96⁴ = 2038431744; length of the Gram interval at 1000 (1.24) and at 74,921 (0.67).
- Not a single line of the engine or of this test's scripts has been written or run.

## What this does NOT show

Nothing about the truth of the Riemann hypothesis: locating zeros of Z(t) on the critical line up to a height is evidence, not proof, and without the full Turing method this engine does not even certify that there are no zeros off the line. It is not a rigorous computation (f64 and double-double without intervals, error bound with an assumption about Z′). Nor is it an independent reproduction by another person: an AI assistant writes and runs it.
