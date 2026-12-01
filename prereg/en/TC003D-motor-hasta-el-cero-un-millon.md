Translation of [prereg/TC003D-motor-hasta-el-cero-un-millon.md](../TC003D-motor-hasta-el-cero-un-millon.md), registered on 2026-11-25. Translated with AI assistance after registration; the Spanish original is the registered document and prevails.

# Test TC003D · Our own Riemann–Siegel engine up to zero 10⁶, against Odlyzko's zeros6

Registered on 2026-11-25, before writing the new code and before opening the contents of `zeros6.gz` or computing any value for this test.

AI use: this pre-registration, the code and the runs are done by an AI assistant (Claude) at the request of Cristian Guerra.

## What changes from TC003B

TC003B validated our own engine (Rust, std only, no FLINT/Arb/MPFR/mpmath) on [1000, 74,921] against `zeros1`. TC003D takes the **same engine** up to zero 10⁶ and compares it with `zeros6` (first 2,001,052 zeros, ±4·10⁻⁹ according to Odlyzko, inventory §3.2).

No file used by the TC003B receipts is modified. The TC003D engine is a new copy, `experiments/TC003D/src/main.rs`, of `experiments/TC003B/src/main.rs` (SHA-256 `13287606d6180f3eadd083d84c79b701b7af169a51d0b94e985b8db0ada902ae`) with only these changes:

1. The table of ln n and n^{−1/2} goes from 200 to 400 terms: TC003B only reached t ≈ 2.5·10⁵; at t = 600,270, N = ⌊√(t/2π)⌋ = 309.
2. The zeros are kept in the half-open interval [t₀, t₁), so the range can be split into stretches without duplicating a zero.
3. Two new mutants behind a flag (below, M6 and M7). Without a flag, the computation is the same.

The rest (formula, C₀…C₄, θ, double-double, search by Gram blocks, bisection, self-test) does not change; the sources and what is unconfirmed are those of TC003B. The diff against TC003B is published in the results.

## Range, blocks and table (fixed here)

- **Range:** [1000, 600,270). t₀ = 1000 for the same reason as in TC003B (Gabcke's bound ≤ 9.6·10⁻¹¹ in Z). T = 600,270 lies above zero 10⁶ (γ₁₀₆ = 600,269.677012…, test R0); if zero 1,000,001 falls before 600,270 it is included too (unknown: it is more than 0.32 from zero 10⁶ with high probability; the mean gap there is 0.548).
- **Count blocks:** boundaries 1000, 6000, 12,000, …, 600,000 (every 6000) and 600,270: 101 blocks [b_k, b_{k+1}). FLINT computes exact N(t) only at those 102 boundaries (oracle).
- **Run:** the engine runs in two parallel processes (`nice -n 10`), [1000, 378,000) and [378,000, 600,270); the boundary 378,000 splits the cost in halves (the cost grows like t^{3/2}).
- **Table:** `zeros6.gz` copied from `/home/user/wt/ceros/evidence/TC003/zeros6.gz` to `experiments/TC003D/datos/` (ignored in git). Expected SHA-256 `6acacb4707c429bf368f32823a8eef0e0737b6318d3e144c78975a4986d155da` (C7). If it does not match, the test stops.

## Fixed inputs

| Input | Version or SHA-256 |
|---|---|
| `zeros6.gz` (Odlyzko) | `6acacb4707c429bf368f32823a8eef0e0737b6318d3e144c78975a4986d155da` |
| TC003B zero list, `evidence/TC003B/real.ceros.gz` (for the regression) | `f096a1ddd69a13030b592259e82eb51dbc95918efdbcc376060dfcc8eee7a143` (the same as in `evidence/TC003B/TC003B-real.run.json`) |
| TC003B oracle, `evidence/TC003B/oraculo.json` (FLINT Z at t = 100, 110, …, 990) | `77fd3d430e6ab73aa9f8047ee1a9ad29a467b3c4b4b258ece95cbbcf2a5d519d` |
| Rust | rustc 1.97.0 (2d8144b78 2026-07-07), cargo 1.97.0, no crates |
| Oracle | Python 3.13.18, python-flint 0.9.0 (FLINT 3.6.0), 128 bits |
| New code (engine, oracle, comparator) | written after this pre-registration; its SHA-256 and the binary's stay in the receipts |

## Regression (before the registered runs)

**P · same engine.** The new binary, run on [1000, 74,921), must reproduce **identical text** (γ and slope) in the 99,351 lines of `evidence/TC003B/real.ceros.gz`. If there are differences but all are ≤ 10⁻¹⁰, it continues and this is declared; if any exceeds 10⁻¹⁰ or the count changes, it stops: the new binary is not the validated engine.

## Hypotheses (range [1000, 600,270))

| | Prediction | Verdict rule |
|---|---|---|
| **H0** · value of Z | At t = 6000k − 3000, k = 1…100 (3000, 9000, …, 597,000), \|Z_engine − Z_FLINT\| ≤ 0.017·t^{−11/4} + 10⁻¹² + radius | All 100 points comply |
| **H1** · count per block | In each of the 101 blocks, engine zeros = N(b_{k+1}) − N(b_k) from FLINT | All 101 match. Expected total 999,351 if N(600,270) = 10⁶ |
| **H2** · zeros6 | For each engine zero j, \|γ̂_j − γ_zeros6(n₀ + j)\| ≤ **5·10⁻⁹**, with n₀ = table zeros below 1000 | All comply |
| **H3** · live FLINT | On S = {10⁴·k : k = 1…100} ∪ {999,901…1,000,000} (199 indices), \|γ̂ − γ_FLINT\| ≤ 10⁻⁹ + radius | All comply |

**H2 tolerance:** 5·10⁻⁹ = 4·10⁻⁹ (precision `zeros6` declares) + 10⁻⁹ (engine bound). The engine bound is TC003B's: Gabcke truncation ≤ 9.6·10⁻¹¹ in Z for t ≥ 1000, divided by |Z′(γ)| ≥ 0.1 (assumption; on [1000, 74,921] the smallest slope was 0.148), plus the f64 resolution in the bisection, ≤ 1.2·10⁻¹⁰ for t < 2²⁰. Above 74,921 the truncation is ≤ 7·10⁻¹⁶ in Z and the rounding of the sum (≈ 300 terms) is estimated at ~10⁻¹⁴: the bound is still 10⁻⁹. TC003B measured at most 6.4·10⁻¹¹.

**Arithmetic:** the H2 comparisons are done with **scaled integers** (units of 10⁻¹²: the engine prints 12 decimals; the table is read as text). H0 and H3 in `decimal.Decimal` (40 digits). Nothing in float (lesson of test B).

## Low-height guards (those of TC003B, repeated with the new binary in each run)

With the FLINT Z values already in `evidence/TC003B/oraculo.json` (t = 100, 110, …, 990):

- **B1** = P1 of TC003B: median of e_K/e_{K−1} ≤ 0.5 for K = 1…4, on [100, 200) and on [200, 1000).
- **B2** = P2 of TC003B: e₄ ≤ 0.017·t^{−11/4} + 10⁻¹² + radius at the 80 points with t ≥ 200.

In the baseline they must give the same as in TC003B (they pass).

## Controls (if one does not respond, the part it controls is INVALID)

| | What is broken | Must happen |
|---|---|---|
| **C1** | an engine zero shifted by 10⁻⁷ (seed 20261125) | H2 fails only at that index |
| **C2** | list without the first zero | H2 fails for more than 99 % |
| **C3** | H2 with tolerance 10⁻¹² | H2 fails for more than half |
| **C4** | list without the zero from C1 | H1 fails only in the block that contains it |
| **C5** | — | `zeros6` is within 4·10⁻⁹ + radius of FLINT at the 199 indices of S (premise of the H2 tolerance). Otherwise H2 is invalid |
| **C6** | — | the engine self-test passes |
| **C7** | — | SHA-256 of `zeros6.gz` equal to the expected one |

## Mutants (one per run, the whole range)

Verdict guards, as in TC003B: **G1** = H1 (count per block) and **G2** = H2 (`zeros6`). KILLED if G1 or G2 fails. H0, H3, B1 and B2 are also reported.

| | What is broken | Prediction |
|---|---|---|
| **M6** · miswritten C₄ constant (pending from TC003B) | In C₄, Ψ⁽¹²⁾/(5096079360π⁸) instead of Ψ⁽¹²⁾/(2038431744π⁸): that term ends up at 40 % | **SURVIVED.** Hand calculation: it changes C₄ by ~1.8·10⁻⁵ near p = ½ (4 %); in Z, ΔZ ≈ ΔC₄·(t/2π)^{−9/4} ≈ 2·10⁻¹⁰ at t = 1000 and < 10⁻¹⁵ above 75,000. It shifts the zeros by ≲ 1.4·10⁻⁹ (with \|Z′\| ≥ 0.148), far below the gap (G1 passes) and below the 5·10⁻⁹ tolerance (G2 passes). H3 passes (S starts at t ≈ 9900). **B1 passes** (it does not see it, as TC003B corrected). **B2 fails** at at least one point (ΔZ ≈ 9.5·10⁻¹⁰ at t = 500 against a bound of 6.4·10⁻¹⁰; medium confidence). **H0 fails** at t = 3000 (ΔZ ≈ 1.7·10⁻¹¹ against 5.7·10⁻¹²; low confidence, it depends on p at that point) and not above t = 15,000. It would be a blind spot of count and table: only a guard on the value of Z at low height sees it |
| **M7** · phase in f64 | θ − t ln n is computed in f64 (θ and ln n rounded to f64) and reduced modulo 2π in f64, without double-double | **KILLED by G2 (low confidence).** At t ≈ 6·10⁵, θ ≈ 3.1·10⁶ and its ulp is 4.7·10⁻¹⁰: an error of ~2·10⁻¹⁰ rad per term, ~10⁻⁹ in Z. The zeros shift by ~10⁻¹⁰–10⁻⁹, and more where \|Z′\| is small; G2 would fail on few zeros (< 1 %), all with t > 10⁵. G1 passes. H0 fails at the high points. B1 and B2 pass (lower down the phase is small). It measures whether double-double was necessary, as TC003B claimed without testing it |

## What is done with the result

- Everything is published as is in `experiments/TC003D/RESULTADOS.md`. The tolerances, blocks and predictions are not changed after seeing data; if the design turns out wrong, the test is declared INVALID and repeated with a new pre-registration.
- If a run goes over 20 min, it is stopped and declared.

## Evidence kept

`evidence/TC003D/`: receipt from `tools/evidencia.py` per step (compilation, oracle, regression, real run, M6, M7) and one JSON per run with each verdict, the counts per block and the first failures. The zero lists (~10⁶ lines, more than 5 MB) stay in `experiments/TC003D/salidas/`, ignored in git, with their SHA-256 in the receipt.

## Seen before registering (declared)

- All of TC003B: pre-registration, code, runs and results (`experiments/TC003B/RESULTADOS.md`), including the values of its oracle and its pilot, and the correction that this mutant M6 proposed.
- What the coordinator reported: the FLINT agent found 0 failures in 314,000 zeros of `zeros6`, with maximum difference 3.0336·10⁻⁹. That figure was not measured by this assistant.
- R0: γ₁₀₆ = 600,269.6770124449555 and N(600,269.677) = 999,999.
- The listing of `/home/user/wt/ceros/evidence/TC003/` (names and sizes; `zeros6.gz` is 14,369,780 bytes). Its contents were not opened.
- Hand calculations, without the engine: θ(600,270) ≈ 3.14·10⁶ and its ulp 4.66·10⁻¹⁰; N = 309 and Gram interval length 0.548 at t = 600,270; ulp(600,270) = 1.16·10⁻¹⁰; (t/2π)^{−9/4} and Gabcke's bound at t = 200, 300, 500, 1000, 3000, 9000, 15,000 and 74,921; the relative change of the Ψ⁽¹²⁾ term of C₄ in M6 (−60 %) and its value at p = ½ estimated with the remembered Pugh coefficients (no source).

## What this does NOT show

Nothing about the truth of the Riemann hypothesis: locating zeros up to a height is evidence, not proof. The engine is not rigorous (f64 and double-double without intervals). That there are no zeros off the line is said by FLINT's count, not by the engine. It is not an independent reproduction by another person.
