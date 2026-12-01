Spanish original: [RESULTADOS.md](RESULTADOS.md). Translated with AI assistance; if they differ, the Spanish original prevails.

# TC025 · A guard that sees weak locks. Results

Pre-registration: [prereg/TC025-guardian-de-candados.md](../../prereg/TC025-guardian-de-candados.md) (commit `5d3a1b8`, before running).
Readable version: [features/en/11-guardian-de-candados.feature](../../features/en/11-guardian-de-candados.feature).

- **Where:** guerra, WSL2 Ubuntu 24.04 (Intel i7-12650H, 16 threads, not pinned), Python 3.12.3, python-flint 0.9.0 (FLINT 3.6.0, 1 thread), gmpy2 2.3.2 (GMP 6.3.0). The machine is shared: another agent was running browser tests at the same time.
- **Who:** an AI assistant (Claude Code, Opus 5.5), at Cristian Guerra's request. **It is not an independent reproduction.**
- **Only keys generated here** with a fixed seed. Nobody's real key.
- **«Lock guard G3»** is not G1 or G2 of `verificar.py`: it is a guard for RSA keys (p, q, e, nlen).

## The run

| Run | Receipt | Commit | Duration | Code | Clean tree |
|---|---|---|---|---|---|
| TC025 | `evidence/TC025/TC025.run.json` | `5d3a1b8` | 1456 s (24.3 min) | 0 | yes (`cambios_sin_commit: false`) |

A single run, no repeats. It was launched as a Windows scheduled task on guerra (`TC025-guardian`: `conhost.exe --headless wsl.exe -u cris -e bash -l ~/tc025/lanzar_guerra.sh TC025 tc025-guardian`, `ExecutionTimeLimit` 0, interactive session of criguex) on a clone of the branch's `git bundle`. Progress was checked over ssh and the task was deleted when done. Before that there were two smoke tests with unrelated seeds (`humo` and `humo2`), declared in the pre-registration.

## The guard and the FIPS text

| Part | Rule | Source |
|---|---|---|
| G3a | √2·2^1023 ≤ p, q ≤ 2^1024 − 1, with exact integers (x² ≥ 2^2047) | FIPS 186-5 A.1.1 2(b) and 2(c); A.1.3 steps 4.4 and 5.4 |
| G3b | p − 1 and q − 1 are not 2²⁰-smooth | **beyond FIPS** (A.1.3 does not ask for it; F1, A6) |
| G3c | \|p − q\| > 2⁹²⁴ | A.1.1 2(d); A.1.3 step 5.5 (it is TC009's G1) |
| G3d | gcd(p − 1, e) = gcd(q − 1, e) = 1 | A.1.1 2(a); A.1.3 steps 4.5 and 5.6 |

The exact text, extracted with `pdftotext` 26.07.0 from `fuentes-externas/F1/N1.pdf` (SHA-256 `fbb9c7c2…9b619140c5`, F1-b's), is quoted in the pre-registration. The essentials:

- A.1.1 2(b): «The private prime factor p shall be selected randomly and shall satisfy ( 2 )(2(nlen / 2) – 1) ≤ p ≤ (2nlen / 2– 1)». The extracted text loses the root and the superscripts; in the image of page 35 it reads (√2)(2^((nlen/2) − 1)) ≤ p ≤ (2^(nlen/2) − 1), and appendix B.9 (step 3) has it with the root: «√2(2^(nlen/2−1)) ≤ X ≤ (2^(nlen/2) − 1)».
- A.1.1 2(a): «(p – 1) and (q – 1) shall be relatively prime to the public exponent e.» 2(d): «|p – q| > 2(nlen / 2) – 100.»
- A.1.3 step 4.4: «If ((p < ( 2 )(2(nlen / 2) – 1)), then go to step 4.2.» Step 4.5: «If (GCD(p − 1, e) = 1), then 4.5.1 Test p for primality …». Step 5.5: «If (|p – q| ≤ 2nlen/2 – 100), then go to step 5.2.»
- A.1.1 1(b) and A.1.3 step 2: odd e with 2¹⁶ < e < 2²⁵⁶ («If ((e ≤ 216) OR (e ≥ 2256) OR (e is not odd)), then return (FAILURE, 0, 0).»). **G3 does not look at it** (seen in T3c).

## Verdicts

**178 of 178 cells as predicted** (`evidence/TC025/veredictos.json`), the 4 controls responded and the 6 predictions about the good keys held.

### TC024 locks (`evidence/TC025/g3.json`)

Regenerated with seed `TC024`: identical to `evidence/TC024-b/h3.json` in all five (C-REPRO). e = 65537.

| Lock | G3a p, q | G3b p, q | G3c | G3d p, q | **G3** | G1 (TC009) | Predicted |
|---|---|---|---|---|---|---|---|
| CONTROL | passes, passes | passes, passes | passes | passes, passes | **accepts** | passes | yes |
| M1 · p = q | passes, passes | passes, passes | **rejects** | passes, passes | **rejects** | rejects | yes |
| M2 · \|p − q\| ≈ 2⁵⁰⁰ | passes, passes | passes, passes | **rejects** | passes, passes | **rejects** | rejects | yes |
| M3 · smooth p − 1 (p of 1013 bits, q of 1035) | **rejects, rejects** | **rejects**, passes | passes | passes, passes | **rejects** | passes | yes |
| M4 · p of 20 bits (q of 2028) | **rejects, rejects** | **rejects**, passes | passes | passes, passes | **rejects** | passes | yes |

G3 rejects the four badly made locks and accepts the control one. The two that G1 let through (M3 and M4) are caught by two parts at once: G3a, because none of their primes has 1024 bits, and G3b, because p − 1 is smooth (in M4, p − 1 < 2²⁰). To see G3b alone, traps T0 and T0q were needed.

### Traps

| Trap | What it is | Parts that reject | **G3** | Pollard B = 2²⁰ on n | Predicted |
|---|---|---|---|---|---|
| T0 | p − 1 2¹⁶-smooth (72 distinct prime factors, the largest 65,213), p of 1024 bits ≥ √2·2^1023 | G3b (p) | **rejects** | **opens** in 2.40 s | yes |
| T0q | the same on q (73 prime factors) | G3b (q) | **rejects** | **opens** in 2.26 s | yes |
| T1 | **almost smooth**: p − 1 = 2·r·∏ primes < 2¹⁶, r = 1,215,647 (2^20.21) | none | **accepts** (blind spot) | does not open (2.46 s); **with B = 2²¹ it opens in 4.82 s** | yes |
| T2a | p = the largest prime < √2·2^1023 (1074 below the bound) | G3a (p) | **rejects** | does not open | yes |
| T2b | random 1024-bit p < √2·2^1023 (p ≈ 1.371·2^1023) | G3a (p) | **rejects** | does not open | yes |
| T2c | control: p = the smallest prime ≥ √2·2^1023 (36 above) | none | **accepts** | does not open | yes |
| T3 | e = 3 and gcd(p − 1, 3) = 3 | G3d (p) | **rejects**; the key has no d | does not open | yes |
| T3c | e = 3 and gcd = 1 (control) | none | **accepts**, although FIPS does not allow e = 3 | does not open | yes |

TC009's G1 let all eight traps through, as predicted.

**The traps that got past the guard (the two predicted ones):**

- **T1, the almost smooth p − 1.** G3b with B = 2²⁰ lets it through because p − 1 keeps one factor (r, 21 bits) above B. Pollard with the same bound does not open it either, but with B = 2²¹ it opens it in 4.8 s. It is the blind spot of any bound B: G3b only covers the attacker who uses that bound (or a smaller one).
- **T3c, e = 3 with gcd = 1.** G3 accepts it: its four parts hold. FIPS 186-5 would reject it because of the range of e (A.1.1 1(b)), which G3 does not look at. The informational check «e in range» does reject it.

### The guard mutant MG-float

G3a written with `x >= math.sqrt(2) * 2.0**1023` (the bound ends up ≈ 2^969.8 above the true one, because `math.sqrt(2)` rounds up): it rejected T2a and T2b, like G3a, and **also T2c**, the prime 36 above the true bound, which G3a accepts. It is a false alarm at the boundary, the predicted one. On the 5000 good keys it went unnoticed (0 rejections): no prime fell in that strip, which is ≈ 2⁻⁵² of the range.

### Good keys (`evidence/TC025/buenas.tsv`, `costos.json`)

5000 keys of 2048 bits with e = 65537, made with the steps of A.1.3 (without forcing the two top bits, so step 4.4 really discards: the smallest prime came out at 1.41424·2^1023, right next to √2 ≈ 1.41421).

| Prediction | Observed | Verdict |
|---|---|---|
| H-BUENAS: G3 accepts the 5000 | 5000 of 5000; no part rejected any | **holds** |
| H-FA: 0 false alarms from G3b | 0 of 5000 keys (10,000 primes). **95 % Clopper–Pearson CI per key: [0; 0.074 %]** | **holds** |
| H-COSTO-G3: median between 0.5 and 20 ms | **2.63 ms per key** (p95 4.56 ms; maximum 10.2 ms; minimum 1.25 ms) | **holds** |
| H-COSTO-G3b′: median between 0.5 and 5 s | **1.06 s per key** (from 0.89 to 1.61 s), on 1000 keys | **holds** |
| H-G3b′: G3b′ = G3b on those 1000 | 1000 of 1000 (all pass) | **holds** |
| H-MGf: the mutant accepts the 5000 | 5000 of 5000 | **holds** |

**G3b false alarm rate:** 0 of 5000 keys. The interval [0; 0.074 %] says how much could be seen with N = 5000, not what the rate is: Dickman's bound, ρ(u) ≤ 1/Γ(u + 1) with u = 1023/20, gives ≈ 3.6·10⁻⁶⁷ per prime (it is a heuristic calculation, not a measurement).

**Cost per key:** the whole of G3, 2.63 ms (median). Asking Pollard the same question (G3b′: 2^M mod p and mod q, with M of 1.5 Mbit) costs 1.06 s, about 400 times more. Dividing one prime at a time by the 82,025 primes ≤ 2²⁰ (control C-G3b) costs 20 ms. Generating a good key, 45 ms (median).

**Without a prediction (measurement):** the 2²⁰-smooth part of p − 1 (what is ≤ 2²⁰) had a median of 18.8 bits; 99 % stayed below 64.5 bits and the maximum was 108.3 bits (q of key 236), far from the 1023 that would be needed for G3b to reject.

### Controls

| Control | Result |
|---|---|
| C-REPRO: the five regenerated locks = `evidence/TC024-b/h3.json` | 5 of 5 identical (p, q and n) |
| C-PRIMOS: p and q prime according to FLINT | 26 of 26 in locks and traps (primality proof up to 1100 bits; BPSW on M4's 2028-bit q); 10,000 of 10,000 in the good keys (BPSW) |
| C-G3b: repeated gcd = dividing one prime at a time | 13 of 13 keys (26 primes) and 500 of 500 good keys |
| C-G3c: G3c = G1 with nlen = 2048 | 13 of 13 and 5000 of 5000 |

## Budget

Run with a receipt: 1456 s (24.3 min) of wall time, in a single process plus one child per attack. Smoke tests: ≈ 2.6 min. Total ≈ 27 min of compute, within the hour. RAM: the RSS of `tc025.py` reached 122 MB (`recursos.csv`, every 15 s); the Pollard children, 44 to 46 MB. Maximum WSL load, 3.6.

## Unpredicted observations (without interpretation)

- The cost of G3 is set by G3b: the gcd with the product of the primes ≤ 2²⁰ (1.51 Mbit) is repeated until it gives 1, and G3a, G3c and G3d are a few operations.
- In 108 of the 10,000 primes of the good keys, the 2²⁰-smooth part of p − 1 exceeded 64 bits.
- In trap T1, the factors of p − 1 that are ≤ 2²⁰ (the 2 and 70 odd primes < 2¹⁶) already add up to 1003.6 bits: G3b lets it through because of a single 21-bit factor.

## What this does NOT show

- **It does not certify real keys.** G3 was tested with keys made here with a test generator (SHAKE-256, which is not an approved DRBG, and `gmpy2.is_prime` instead of the appendix B.3 test). It was not run on anyone's key, and passing G3 does not make a key secure.
- **G3b goes beyond FIPS 186-5:** A.1.3 asks nothing about the smoothness of p − 1 (F1, A6). A key that G3b rejects may comply with FIPS. And passing G3b does not protect against Pollard with a larger bound (T1), stage 2, p + 1 or ECM.
- G3 also does not look at the range of e (T3c), at d > 2^(nlen/2) (A.1.1 3(a)), or at whether p and q are prime.
- Rejecting T2a or T2b is a formal rule: there is no known attack against those keys.
- The generator already enforces G3a, G3c and G3d, so on the good keys the measured rate of those three parts is 0 by construction. What was really measured is G3b.
- The false-alarm interval comes from 5000 keys; it does not say how G3b behaves with faulty generators.
- Anything about the Riemann hypothesis.
- It is not an independent reproduction: the same author wrote the generator, the guard, the traps and the predictions, and gmpy2 and FLINT are both tool and verifier.
