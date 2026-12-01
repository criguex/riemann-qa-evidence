Spanish original: [RESULTADOS.md](RESULTADOS.md). Translated with AI assistance; if they differ, the Spanish original prevails.

# TC009 · Results

> **Note of 2026-11-25 (F1):** the from-memory figures and sources of this test were later confirmed at the original source, except those still noted as pending. See [F1](../F1/RESULTADOS.en.md).

Pre-registrations: [prereg/TC009-densidad-primos-y-monitores.md](../../prereg/TC009-densidad-primos-y-monitores.md), commit `4a82802` (before writing the script), and [prereg/TC009-d2-modelo-sin-rejilla-chica.md](../../prereg/TC009-d2-modelo-sin-rejilla-chica.md), commit `0e96c55` (after seeing `TC009-d`, before writing d2).
Run on 2026-11-25 in a Linux x86_64 container (4 shared vCPU, `nice -n 10`), Python 3.13.18 (`-I`), gmpy2 2.2.1, python-flint 0.9.0 (FLINT 3.6.0), numpy 2.5.5, sympy 1.14.0. An AI assistant (Claude) ran it at Cristian Guerra's request. Each run went through `tools/evidencia.py` with a clean tree (`cambios_sin_commit` = false in all five); evidence in `evidence/TC009/` (`<id>.run.json`, `.out`, `.err`, `.json`).

**Label:** part (d) is a **MODEL**; the real primes do not change. RSA's security does not depend on RH. The project claims nothing about the truth of the Riemann hypothesis.

## Declarations

- **Unregistered smoke tests:** timings of 1024-bit BPSW (0.34 ms per candidate, 3000 candidates) and 2048-bit BPSW (2.0 ms, 1000 candidates) and of `fmpz.is_probable_prime`, with an unrelated seed (`smoke`). They only served to set N. No count was looked at.
- **Deviation (version):** the installed mpmath is 1.3.0, not 1.4.1 as the brief said; it was not used in any computation.
- **Sources unconfirmed in this session:** FIPS 186-5 appendix A.1.3 (the condition |p − q| > 2^(nlen/2 − 100)), Schoenfeld 1976 (bound |ψ − x| < √x ln²x/(8π), x ≥ 73.2), Pollard 1974 and Cramér: oeis.org, nvlpubs.nist.gov, csrc.nist.gov, arxiv.org and ams.org give HTTP 403 from the proxy. They are cited by URL in the pre-registration.
- **Part (d) of the first pre-registration, INVALID for M6:** control C-d2 did not respond (see below). It was repeated as TC009-d2 with a new pre-registration that declares what was seen. H5, H6 and H7 of `TC009-d` do not depend on that control and stand.
- **Not implemented from FIPS:** only |p − q| is measured; p, q ≥ √2·2^(nlen/2 − 1) and gcd(p − 1, e) = 1 are not applied.
- **Typo:** the d2 pre-registration has a grammatical slip in Spanish («a estos alturas», should be «a estas alturas»); it is not edited because it is committed.

## (a) Real density, hypotheses

Source of each figure: `evidence/TC009/TC009-a.json` (receipt `TC009-a.run.json`, 165 s). SHAKE-256 generator in counter mode; 1024 bits: seed `TC009/a/1024/v1`, N = 100,000; 2048 bits: `TC009/a/2048/v1`, N = 50,000.

| Hypothesis | Registered prediction | Observed | Verdict |
|---|---|---|---|
| H1 · 1024 bits | \|z\| < 3 (E ≈ 282, σ ≈ 17) | K = 317; E = 281.90; σ = 16.77; z = +2.09 (density 0.317 % against 0.282 %) | ✓ holds (at 2.1σ: a single sample, not repeated) |
| H2 · 2048 bits | \|z\| < 3 (E ≈ 70, σ ≈ 8.4) | K = 74; E = 70.46; σ = 8.39; z = +0.42 | ✓ holds |
| H3 · BPSW = FLINT and 25-round MR | 0 discrepancies, 0 failures | 0 and 0 in the 150,000 candidates | ✓ holds |
| H4 · no duplicates | 0 | 0 in both | ✓ holds |

## (b) `CRYPTO_PRIME_BIAS_ALERT` monitor and generator mutants

Source: `evidence/TC009/TC009-b.json` (26 s). N = 20,000 candidates of 1024 bits, seed `TC009/b/base/v1`. Fixed threshold |z| > 3; detector: any duplicate.

| | Prediction | Observed | Verdict |
|---|---|---|---|
| C-b1 · baseline, B = 1 | no alert | K = 70; E = 56.4; z = +1.82; 0 duplicates | ✓ PASS |
| M1 · multiples of 3 | K = 0, z ≈ −7.5, alert | K = 0; z = −7.52; alert | ✓ **KILLED** by the z monitor (C-b2: monitor awake) |
| M2 · sieved to B = 1000, naive monitor (B = 1) | alert (false alarm) | K = 345; E = 56.4; z = +38.49; alert | ✓ **false alarm**, as predicted: it is not a generator failure |
| M2 · adjusted monitor (B = 1000) | no alert | E = 348.2; z = −0.17; no alert | ✓ OK |
| M2 · adjustment B = 1000 on the unsieved baseline | alert | E = 348.2; K = 70; z = −15.04; alert | ✓ the adjustment must match the generator |
| M3 · 500 distinct × 40 | duplicate detector alerts; no firm prediction for z | 19,500 duplicates: alert. z: K = 200; z = +19.15; alert | ✓ **KILLED** by the detector (z alerted too; it was not guaranteed) |

F(1000) = E/56.4 = 348.2/56.4 ≈ 6.17 (the pre-registration said ≈ 6.1 by Mertens).

## (c) Weak keys

Source: `evidence/TC009/TC009-c.json` (65 s). Pool: 317 primes of 1024 bits from (a) (`primos_1024.txt`), 158 random keys of nlen = 2048. Guard G1: |p − q| > 2⁹²⁴. Fermat: budget of 2²⁰ iterations. Pollard p − 1, stage 1: B = 2²⁰, base 2.

| Control | Prediction | Observed | Verdict |
|---|---|---|---|
| C-c1 · random keys pass G1 | 141 of 141 (the pre-registration expected ≈ 141; it came out 158 because there were 317 primes) | 158 of 158; smallest log₂\|p − q\| = 1011.84 | ✓ |
| C-c2 · Fermat | 10007·10009 in 1 iteration; 1009·99991 with 10 iterations, not | (10007, 10009, iteration 1); `null` | ✓ |
| C-c3 · Pollard | 2311·1019 with B = 11 → 2311; 1019·1031 → 1 | 2311; 1 | ✓ |
| C-c4 · 20 random keys | Fermat 0 of 20; Pollard 0 of 20 | 0 of 20 and 0 of 20 (5.7 s and 45 s in total) | ✓ |

| Mutant | Prediction | Observed | Verdict |
|---|---|---|---|
| M4 · \|p − q\| ≈ 2⁶⁴ (20 keys) | G1 rejects; Fermat recovers in ≤ 10 iterations | G1 rejects 20 of 20; Fermat recovers 20 of 20, at most 1 iteration | ✓ **KILLED** by G1 |
| M4-boundary k = 500 | G1 rejects; Fermat recovers | rejects; recovers (1 iteration) | ✓ KILLED by G1 |
| k = 520 | G1 rejects; Fermat recovers (≈ 2¹³ iterations) | rejects; recovers in 9,664 iterations (2^13.2) | ✓ KILLED by G1 |
| k = 530, 540, 560 | G1 rejects; Fermat does **not** recover | rejects all three; Fermat recovers none in 2²⁰ iterations (≈ 2^34, 2^53.5 and 2^94 needed) | ✓ KILLED by G1 (the cheap attack does not break them: G1 is stricter than the attack) |
| M5 · smooth p − 1 (5 keys; p from 1002 to 1015 bits; 54-55 primes ≤ 2²⁰ in p − 1) | G1 does **not** catch it; Pollard factors 5 of 5 | G1 lets 5 of 5 through; Pollard with B = 2²⁰ factors 5 of 5 (g = p; ≈ 2.2 s each); 2,041 attempts to find the 5 primes p | **SURVIVED** against G1; **KILLED** by G2 (Pollard) |

**Classification of M5:** a blind spot of G1 **by design**. G1 is a condition on the distance |p − q| and only covers Fermat's attack; it does not look at the structure of p − 1. That FIPS 186-5 does not require a smoothness condition for «random» probable primes is what is remembered, **unconfirmed** (the document could not be opened). What is measured: a random key does not fall with the same budget (C-c4) and one built on purpose falls in ≈ 2 s. The real risk of M5 is not a sound generator (negligible probability of a 2²⁰-smooth p − 1 at 1024 bits), but a faulty or malicious generator.

## (d) Counterfactual MODEL with the explicit formula (the real primes do not change)

### TC009-d (first pre-registration)

Source: `evidence/TC009/TC009-d.json` (18 s). π(10⁶) = 78,498 by sieve and by `sympy.primepi` (C-d1 ✓).

| Hypothesis | Prediction | Observed | Verdict |
|---|---|---|---|
| H5 · convergence | E_K strictly decreasing; E₁₀₀₀₀₀ ≤ E₁₀/10 | E₁₀ = 0.1395; E₁₀₀ = 0.0808; E₁₀₀₀ = 0.0336; E₁₀₀₀₀ = 0.01265; E₁₀₀₀₀₀ = 0.003954 (E₁₀/E₁₀₀₀₀₀ ≈ 35) | ✓ holds |
| H6 · true ψ inside the envelope (74 ≤ n < 10⁶ and x = 73.2) | 0 violations | 0; maximum ratio 0.918 at n = 96 (right end); at x = 73.2: 0.302 | ✓ holds |
| H7 · sound model (10²…10¹², 4000 points) | max R < 1 | max R = 0.769 at x = 100.58; 0 alerts | ✓ holds |
| M6 · fake pair β = 0.75 | alert; max R ≥ 3; first alert x in [10⁶, 10¹⁰] | alert (1056 of 4000 points); max R = 4.51 at x ≈ 8.3·10¹¹; **first alert x = 100.0** | alert and max R ✓; **first x ✗ (failed prediction)** |
| C-d2 · pair on the line (β = 0.5) | max R < 1 | **alert at 1 point: R = 1.0006 at x = 100.58** | ✗ **the control did not respond: M6 INVALID as registered** |

Diagnosis (post hoc): at x ≈ 100 the envelope leaves little slack (the sound model already reaches R = 0.77); any extra term crosses R = 1 there. The alert at x ≈ 100 does not tell β = 0.75 from β = 0.5.

### TC009-d2 (new pre-registration, grid 10⁴…10¹²; declared as a post hoc change)

Source: `evidence/TC009/TC009-d2.json` (14 s).

| | Prediction | Observed | Verdict |
|---|---|---|---|
| H7b · sound model | max R < 1 | max R = 0.151 at x = 1.18·10⁴; 0 alerts | ✓ |
| C-d2b · pair on the line | max R < 1 | max R = 0.218; 0 alerts | ✓ the control responds |
| M6b · fake pair β = 0.75 | alert; max R ≥ 3; first x in [10⁷, 10¹⁰] | alert (1306 points); max R = 4.51 at x ≈ 8.3·10¹¹; first alert x = 7.23·10⁷ | ✓ **KILLED** |
| β = 0.55 | no alert (ratio at 10¹² ≈ 0.02) | max R = 0.227; no alert (ratio 0.0178) | ✓ |
| β = 0.6 | no alert (≈ 0.07) | max R = 0.256; no alert (ratio 0.0663) | ✓ |
| β = 0.75 | alert | alert (already above) | ✓ |
| β = 0.9 | alert, before β = 0.75 | alert from x = 10⁴ (start of the grid); max R = 276 | ✓ |

## Unpredicted observations (without interpretation)

- The 1024-bit density ended up at +2.1σ (317 primes against 282 expected). It passes the registered rule; it is a single sample.
- Fermat is much cheaper than assumed in the pre-registration: 2²⁰ iterations per key took ≈ 0.3 s (C-c4: 5.7 s for 20 keys). The fixed budget stayed at 2²⁰ and was not changed.
- Between the limit of the cheap attack (|p − q| ≈ 2^523) and guard G1 (2⁹²⁴) there are ≈ 400 bits of margin in which G1 rejects keys that Fermat with that budget does not break.
- M3: with 500 distinct seeds, K = 200 = 5 distinct primes × 40 copies, and the z monitor alerted (z = +19). The lottery came out «alert»; it was not guaranteed (probability ≈ 0.65 according to the pre-registration).
- M2 with the naive monitor gives z = +38.5: without knowing the generator's sieve bound, the proportion monitor is useless for real generators.
- A single fake pair with β = 0.75 and γ′ = 14.13 does not leave Schoenfeld's envelope until x ≈ 7·10⁷; with β ≤ 0.6 it does not leave it anywhere on the grid up to 10¹² (ratio 0.07 at most).
- The envelope's slack factor over the true ψ is smallest near x = 96 (ratio 0.918).

## What this shows and what it does NOT show

- **Shows:** (1) the density of 1024- and 2048-bit primes generated with SHAKE-256 matches the prime number theorem's within 3σ in these samples; (2) a z proportion monitor detects a generator with gross bias (multiples of 3, low entropy) and gives a false alarm with sieved generators unless it is told the sieve bound; (3) the condition |p − q| > 2⁹²⁴ catches keys with close primes (Fermat) but not those with smooth p − 1, which Pollard p − 1 with B = 2²⁰ factors in ≈ 2 s; (4) in the explicit-formula model, with 10⁵ zeros, ψ_K converges toward ψ and a fake pair with β = 0.75 leaves Schoenfeld's envelope from x ≈ 7·10⁷.
- **Does NOT show:** anything about the truth of the Riemann hypothesis. Part (d) is a model: the real primes do not change and there is nothing to inject into them. RSA's security does not depend on RH. It does not say that real keys are well generated: the test generator (SHAKE-256 with a fixed seed) is not a key generator. G1 and G2 are minimal guards, not a FIPS validation. It is not an independent reproduction: gmpy2 and FLINT are both tool and guard, and the envelope and FIPS 186-5 are unconfirmed in this session.

> **Note of 2026-11-25 (TC025):** G1's blind spot with smooth p − 1 (M5) is covered by G3b of the lock guard G3 in [TC025](../TC025/RESULTADOS.en.md), with a bound B = 2²⁰ that goes beyond FIPS 186-5; G3 also applies √2·2^(nlen/2 − 1) ≤ p, q and gcd(p − 1, e) = 1, which were not implemented here.
