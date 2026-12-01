Translation of [prereg/TC009-densidad-primos-y-monitores.md](../TC009-densidad-primos-y-monitores.md), registered on 2026-11-25. Translated with AI assistance after registration; the Spanish original is the registered document and prevails.

# TC009 · Local density of primes, bias monitors, weak keys and a counterfactual model

Registered on 2026-11-25, before writing the script and before computing anything registered here. It is the reformulated version of TC-009 of the external plan (defects DEF-06, DEF-07 and DEF-10 of [REVISION.md](../../plan-externo/v1.0/REVISION.md)). Done by an AI assistant (Claude) at the request of Cristian Guerra.

**Golden rule.** None of this proves or claims anything about the truth of the Riemann hypothesis (RH), which is still open. The real primes cannot be "perturbed": the distribution of the primes is what it is. The security of RSA does not depend on RH. Everything counterfactual (part d) is a **MODEL** and is labeled as such.

## Fixed inputs

- Python 3.13.18 with `/home/user/venv-rh/bin/python -I` (Linux x86_64). gmpy2 2.2.1 (`is_bpsw_prp`, `is_strong_prp`, `powmod`, `isqrt`, `is_square`, `next_prime`), python-flint 0.9.0 (FLINT 3.6.0; `fmpz.is_probable_prime`), numpy 2.5.5, sympy 1.14.0, mpmath 1.3.0 (not 1.4.1, the version the request stated; this is the one installed). Nothing is installed.
- Zero table: `evidence/A/zeros1.gz` (Odlyzko, 100,000 zeros), SHA-256 `0d17d50f8b2a8bd128219ea03c8bce55d7d947ec8f27d7f56f30973c2e91bad0` (verified before registering with `sha256sum`). If the hash does not match, part (d) stops.
- **Candidate generator G(seed, bits, i):** SHAKE-256 (FIPS 202; `hashlib.shake_256`) in counter mode. Input: `semilla (ASCII) || 0x00 || bits (4 bytes, big-endian) || i (8 bytes, big-endian)`. Output: `bits/8` bytes, read as a big-endian integer; the high bit and the low bit are forced to 1 (odd candidate of exactly `bits` bits). It is a test generator, not a key generator: it is not used for anything that must be secret.
- Seeds (ASCII): `TC009/a/1024/v1`, `TC009/a/2048/v1`, `TC009/b/base/v1` (baseline and mutants of part b), `TC009/mr/v1` (Miller–Rabin bases), `TC009/c/v1` (parts c).
- Sizes (fixed after an UNREGISTERED timing smoke test: 1024-bit BPSW ≈ 0.34 ms per candidate and 2048-bit ≈ 2.0 ms, on 3000 and 1000 candidates with another seed):
  - Part (a): N = 100,000 candidates of 1024 bits and N = 50,000 of 2048 bits.
  - Part (b): N = 20,000 candidates of 1024 bits (baseline and each mutant).
  - Part (c): RSA keys with nlen = 2048 (p and q of 1024 bits) built with primes found in (a).
- Range (d): Odlyzko zeros 1…100,000; x between 100 and 10¹²; true ψ by sieve (numpy) up to 10⁶.
- Cited sources (all **unconfirmed in this session**: oeis.org, csrc.nist.gov, nvlpubs.nist.gov, arxiv.org and ams.org give HTTP 403 from the container's proxy; they are cited by URL):
  - Prime number theorem and density 2/ln n among odd numbers: classical result; no theorem number is cited.
  - FIPS 186-5 (NIST, 2023), appendix A.1.3 (prime generation for RSA; condition |p − q| > 2^(nlen/2 − 100), inherited from FIPS 186-4 §B.3.3): https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.186-5.pdf. The exact section number and the text are **unconfirmed**.
  - Schoenfeld, "Sharper bounds for the Chebyshev functions θ(x) and ψ(x). II", Math. Comp. 30 (1976), 337–360: under RH, |ψ(x) − x| < √x · ln²x / (8π) for x ≥ 73.2. The theorem number is **unconfirmed** (believed to be Theorem 10). The bound on π(x) − li(x) of DEF-16 is something else (x ≥ 2657, √x ln x / 8π): it is not used here.
  - Von Mangoldt's explicit formula: ψ(x) = x − Σ_ρ x^ρ/ρ − ln 2π − ½ ln(1 − x⁻²).
  - Pollard (1974), "Theorems on factorization and primality testing", p − 1 factorization. Fermat: factorization by difference of squares (classical).

## Part (a) · real density of 1024-bit and 2048-bit primes

For each size: the candidates G(seed, bits, i), i = 0…N−1, are taken. For each candidate n_i, pᵢ = 2 / ln nᵢ (density of primes among odd numbers, from the prime number theorem; the li(x) correction is of order 1/ln x ≈ 0.14 %, negligible next to 3σ ≈ 6 %). Primes are counted with gmpy2's BPSW and each prime is confirmed with 25-round Miller–Rabin (bases a = 2 + (SHAKE-256(`TC009/mr/v1` || n || round) mod (n − 3))).

- **E** = Σ pᵢ; **V** = Σ pᵢ(1 − pᵢ) (Poisson binomial, different probabilities); **z** = (K − E)/√V with K = number of primes.
- **H1 (1024 bits, N = 100,000).** |z| < 3. E ≈ 282 and σ ≈ 17 are expected.
- **H2 (2048 bits, N = 50,000).** |z| < 3. E ≈ 70 and σ ≈ 8.4 are expected.
- **H3 (two implementations).** On all candidates of both sizes, `gmpy2.is_bpsw_prp` agrees with `flint.fmpz.is_probable_prime` (0 discrepancies) and every BPSW prime passes the 25 Miller–Rabin rounds (0 failures).
- **H4 (duplicates).** 0 repeated candidates in each set (collision of random 1023-bit integers: negligible probability).

The 3σ rule is not changed after seeing the data. The probability that a sound generator fails H1 or H2 by chance is ≈ 0.27 % each; if it happens it is published as is.

## Part (b) · `CRYPTO_PRIME_BIAS_ALERT` monitor and generator mutants

**Monitor.** Input: list of candidates, declared sieve bound B (default B = 1, no sieve) and the BPSW results. E(B) = F(B) · Σ 2/ln nᵢ with F(B) = Π_{3 ≤ p ≤ B, p prime} p/(p − 1) (F = 1 if B < 3); pᵢ = min(1, F(B) · 2/ln nᵢ); V = Σ pᵢ(1 − pᵢ); z = (K − E)/√V. **Alert if |z| > 3.** Duplicate detector: **alert if any candidate is repeated.** The thresholds (3 and "any duplicate") are fixed here.

- **C-b1 (baseline).** N = 20,000 candidates of 1024 bits from `TC009/b/base/v1`, B = 1: no alert from either monitor (PASS). E ≈ 56 and σ ≈ 7.5 are expected.
- **C-b2 (monitor awake).** If the monitor does not alert on M1 (everything a multiple of 3), the monitor is asleep and all of part (b) is INVALID.

| Mutant | What is broken | Prediction | What catches it |
|---|---|---|---|
| M1 | all candidates multiples of 3: c′ = c − (c mod 3), and if c′ is even, c′ + 3 | K = 0 (no multiple of 3 is prime); z ≈ −7.5; **KILLED** | z monitor |
| M2 | sieved candidates: c is discarded if gcd(c, Π odd primes ≤ 1000) ≠ 1, and is redrawn with the next counter until 20,000 are accepted | it is a **sound** generator that is not uniform. With B = 1 (naive monitor) → **alert (false alarm)**: K ≈ F(1000) · 56 ≈ 6 · 56 ≈ 350 (F(1000) ≈ e^γ ln 1000 / 2 ≈ 6.1 by Mertens, not computed) and z ≫ 3. With B = 1000 (adjusted monitor) → **no alert** (|z| < 3). With the monitor adjusted to B = 1000 on the baseline (unsieved) → alert (z ≪ −3): the adjustment must match the generator | z monitor with declared B |
| M3 | low entropy: candidate i uses counter i mod 500 (500 distinct candidates, 40 copies of each) | duplicate detector: **KILLED** (19,500 repeated). The z monitor **has no firm prediction**: K is 40 × (primes among 500 distinct), with probability ≈ 0.65 that |z| > 3 and ≈ 0.35 that not; a lottery is not a guard. Whatever comes out is published | duplicate detector |

Classification of M2 with the naive monitor: it is not a generator failure but a **false alarm of the monitor**; the finding is that the monitor needs to know which sieve the generator applies (B), and it cannot be used without that information.

## Part (c) · weak keys with real, cheap attacks

RSA keys with nlen = 2048: N = p·q with p, q primes of 1024 bits taken, two at a time and in order, from the list of BPSW primes found in (a) (≈ 141 "random" keys). The other FIPS conditions (p, q ≥ √2 · 2^(nlen/2 − 1), gcd(p − 1, e) = 1, etc.) are not implemented: only the two that are measured.

- **Guard G1 (FIPS 186-5, A.1.3, unconfirmed):** |p − q| > 2^(nlen/2 − 100) = 2⁹²⁴.
- **Fermat attack:** a = ⌈√N⌉; test whether a² − N is a perfect square with a, a + 1, …; budget of 2²⁰ = 1,048,576 iterations. It recovers p and q if (p − q)²/(8√N) ≲ 2²⁰, that is |p − q| ≲ 2^523.4 (hand calculation with N ≈ 2^2047: approximate).
- **Pollard p − 1 attack (stage 1):** base 2, M = Π_{r prime ≤ B} r^⌊log_r B⌋ with B = 2²⁰ = 1,048,576; a = 2^M mod N; g = gcd(a − 1, N); success if 1 < g < N. Fixed budget: B = 2²⁰, stage 1 only.

Controls of part (c) (must respond; if not, that part is INVALID):

- **C-c1 (the guard lets the good ones through).** The ≈ 141 random keys pass G1 (all of them). 141 of 141 are expected (the probability of |p − q| ≤ 2⁹²⁴ by chance is ≈ 2⁻⁹⁹ per key).
- **C-c2 (Fermat works and can fail).** N = 10007 · 10009: recovers 10007 and 10009 in 1 iteration. N = 1009 · 99991 with a budget of 10 iterations: does **not** recover it.
- **C-c3 (Pollard works and can fail).** N = 2311 · 1019 (2311 − 1 = 2·3·5·7·11, 1019 − 1 = 2·509) with B = 11: recovers 2311 (g = 2311). N = 1019 · 1031 with B = 11 (1019 − 1 = 2·509; 1031 − 1 = 2·5·103): does **not** factor it (g = 1).
- **C-c4 (random keys do not fall with the same budget).** For the first 20 random keys: Fermat with 2²⁰ iterations recovers none and Pollard with B = 2²⁰ factors none (0 of 20 in both). Only 20 keys are tested, for time reasons; this is declared.

| Mutant | What is broken | Prediction | What catches it |
|---|---|---|---|
| M4 | q = `next_prime`(p + 2⁶⁴) with p random from the list (|p − q| ≈ 2⁶⁴); 20 keys | G1 rejects them (|p − q| ≈ 2⁶⁴ ≤ 2⁹²⁴): **KILLED**; Fermat recovers p and q in ≤ 10 iterations in 20 of 20 keys | guard G1 |
| M4-boundary | the same with q = `next_prime`(p + 2^k), k ∈ {500, 520, 530, 540, 560}; 1 key per k | G1 rejects **all** of them (k < 924). Fermat with 2²⁰ iterations recovers k = 500 and 520 (iterations ≈ 2^(2k − 1027) ≈ 2^−27 and 2^13) and does **not** recover k = 530, 540 and 560 (≈ 2^33, 2^53, 2^93). Expected observation: G1 is much stricter than the cheap attack (a safety margin, not a fit) | G1 (strict by design) |
| M5 | very smooth p − 1: p − 1 = 2 · Π of distinct primes ≤ 2²⁰ chosen at random, with p prime of between 1000 and 1024 bits; q random from the list; 5 keys | G1 does **not** catch them (|p − q| is huge): **SURVIVED by G1**. Pollard with B = 2²⁰ factors 5 of 5. Expected classification: **blind spot by design**: G1 only covers the Fermat attack; testing the factorization of p − 1 is not part of G1 (the standard, as far as is remembered, does not require smoothness conditions for "random probable" primes: **unconfirmed**). The Pollard attack with a fixed budget is the second guard (G2) and kills it | G2 (Pollard, B = 2²⁰); not G1 |

M5: what happens with each guard separately is recorded; the mutant's verdict against guard G1 is SURVIVED by prediction.

## Part (d) · counterfactual MODEL with the explicit formula (the real primes do not change)

**Mandatory label: model; the real primes do not change.** The work is done with finite sums of the explicit formula, not with primes.

ψ_K(x) = x − Σ_{n=1..K} 2·Re(x^{ρₙ}/ρₙ) − ln 2π − ½·ln(1 − x⁻²), with ρₙ = ½ + iγₙ, γₙ from Odlyzko's table (n ≤ K). ψ(x) = Σ_{p^k ≤ x} ln p by sieve up to 10⁶ (numpy).

- **C-d1 (sieve).** π(10⁶) from the sieve = 78,498 and matches `sympy.primepi(10**6)`. Otherwise part (d) is INVALID.
- **H5 (convergence).** For K ∈ {10, 100, 1,000, 10,000, 100,000} and 1000 non-integer points x_j, log-spaced between 100 and 10⁶ (x_j = ⌊10^(2 + 4j/999)⌋ + 0.5): E_K = root mean square of ((ψ_K(x) − ψ(x))/√x). **Prediction:** E_K strictly decreasing in K, and E_100000 ≤ E_10 / 10.
- **H6 (envelope on the true ψ).** For every integer n with 74 ≤ n < 10⁶ (ψ is constant on [n, n + 1)) and at x = 73.2: |ψ − x| < √x · ln²x/(8π) at both ends of the interval (x = n and x → (n + 1)⁻). **Prediction:** 0 violations. The maximum ratio and where it occurs are reported. (The theorem is conditional on RH; here it is only checked on a finite range.)
- **H7 (envelope monitor on the sound model).** Grid of 4000 log-spaced points, x_j = 10^(2 + 10·j/3999) (from 100 to 10¹²). R(x) = |ψ_K(x) − x| / (√x · ln²x/(8π)) with K = 100,000. **Prediction:** max R < 1 (no alert).
- **Mutant M6 (model, false pair).** Four false zeros {0.75 ± iγ′, 0.25 ± iγ′} are added with γ′ = γ₁ (14.134725…, first value of the table), with the symmetry of the functional equation; Σ x^ρ/ρ of those four zeros is subtracted from the model, the same as for the real ones. **Prediction:** R > 1 at some grid point (**KILLED** by the envelope monitor); max R ≥ 3; the first alert x lies between 10⁶ and 10¹⁰. Reason: the pair's amplitude is ≈ 0.141·x^0.75 and the envelope is √x ln²x/(8π); the ratio exceeds 1 only when 3.55·x^0.25 > ln²x, that is x ≳ 7·10⁷ (hand calculation). This says that **with x ≤ 10⁷ the monitor cannot see this pair**: it is not a failure of the monitor, it is the scale of the effect.
- **C-d2 (monitor control, pair on the line).** The same pair is added but with β = 0.5 (four zeros: 0.5 ± iγ₁ twice, that is, the first zero counted twice). **Prediction:** max R < 1 (no alert). If it alerts, the monitor is confusing the magnitude with the position of the zero, and it is published as such.

DEF-10: Cramér's (ln p)² bound is not used; Cramér's heuristic is mentioned only as what it is (a conjecture). Under RH, Cramér proved O(√p ln p) for prime gaps (Wikipedia, "Cramér's conjecture", unconfirmed in this session).

## What is done with the result

- The results are published as is, with the figure and the file. The tolerances (3σ, |z| > 3, 2²⁰, B = 2²⁰, ratio 1) **are not changed** after seeing data.
- If a control does not respond, that part is INVALID and is repeated with a new pre-registration that declares what was already seen (as B → B2).
- Mutants that survive are published as is and classified as real bug or blind spot (with a source or "unconfirmed").
- This test only says how prime generators, monitors and finite sums behave on these ranges. It says nothing about the truth of RH, and it is not an independent reproduction (gmpy2 and FLINT are both tool and guard).

## Evidence kept

`evidence/TC009/`: for each run (`TC009-a`, `TC009-b`, `TC009-c`, `TC009-d`) the receipt from `tools/evidencia.py` (`.run.json`), `.out`, `.err` and the result JSON. Code in `experiments/TC009/` with its hash in the receipt.

## Seen before registering

- Timing smoke tests of BPSW (1024 and 2048 bits) and of FLINT `is_probable_prime`, with a seed unrelated to the registered ones, not kept. N and the sizes come from there.
- REVISION.md (DEF-06, DEF-07, DEF-10): 3.8·10¹⁵⁵ as the value of (1/8π)√x ln x at 2¹⁰²⁴, which is the reason for using the binomial interval.
- Nothing of parts (b), (c) and (d) has been computed. The "expected" figures come from hand formulas, not from runs.
