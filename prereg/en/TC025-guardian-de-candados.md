Translation of [prereg/TC025-guardian-de-candados.md](../TC025-guardian-de-candados.md), registered on 2026-11-25. Translated with AI assistance after registration; the Spanish original is the registered document and prevails.

# TC025 · A guard that sees weak locks ("lock G3")

Registered on 2026-11-25, before the run with a receipt. The script (`experiments/TC025/tc025.py`), the one that runs it (`correr.sh`) and the war launcher (`lanzar_guerra.sh`) are committed together with this pre-registration and are not changed after running.
The readable version is in [`features/11-guardian-de-candados.feature`](../../features/11-guardian-de-candados.feature).

AI use: written and run by an AI assistant (Claude Code, Opus 5.5) at the request of Cristian Guerra. **It is not an independent reproduction.**

Translator's note on names: «guerra» in the Spanish original is the machine called "war" in other pre-registrations; this translation writes "war" in the prose and keeps `guerra` unchanged in file names and commands. Quotations from FIPS 186-5 are copied exactly as they were extracted, including the extraction glitches.

## Why

- **TC009** tested guard **G1** (|p − q| > 2^(nlen/2 − 100), FIPS 186-5 A.1.3, confirmed in F1). Its mutant M5 (smooth p − 1) survived G1: a blind spot by design.
- **TC024-b** measured that G1 lets through two badly made 2048-bit locks: **M3** (smooth p − 1), which Pollard p − 1 opens in 4.4 s, and **M4** (a hidden 20-bit prime), which ρ opens in 3.3 ms (`evidence/TC024-b/h3.json`; FINDINGS, station 6).

Here a guard that looks at more things is designed, and traps are set for it too.

**Name:** «G3 de candados» ("lock G3"). It is not G1 or G2 of `verificar.py` (those are guards for receipts and lists). Nor is it G2 of TC009 (Pollard as a guard).

## The FIPS 186-5 text that is used

Source: `fuentes-externas/F1/N1.pdf` (FIPS 186-5, NIST, 2023), SHA-256 `fbb9c7c2ba442f03c57b63b43c888311903c9d0f29f89b06efdebd9b619140c5` (the same as in F1-b). Text extracted with `pdftotext` 26.07.0 (Poppler) on the MacBook, before this pre-registration. **The extracted text loses the root sign and the superscripts**; the √ sign was checked in the page image (pdftoppm, printed page 35 = page 44 of the PDF) and in appendix B.9, where the text does keep it.

- **A.1.1, criterion 2 (p. 35):**
  - «(a) (p – 1) and (q – 1) shall be relatively prime to the public exponent e.»
  - «(b) The private prime factor p shall be selected randomly and shall satisfy ( 2 )(2(nlen / 2) – 1) ≤ p ≤ (2nlen / 2– 1), where nlen is the appropriate length for the desired security_strength.» In the image: (√2)(2^((nlen/2) − 1)) ≤ p ≤ (2^(nlen/2) − 1).
  - «(c)» the same for q.
  - «(d) |p – q| > 2(nlen / 2) – 100.» In the image: |p − q| > 2^((nlen/2) − 100).
- **A.1.1, criterion 1(b) (p. 35):** «The exponent e shall be an odd positive integer such that: 216 < e < 2256.» (2^16 < e < 2^256).
- **A.1.1, case A (p. 33):** «Using methods 1 and 2, p and q with lengths equal to one half the length of the modulus are generated.»
- **A.1.3 (pp. 37–38):**
  - Step 2: «If ((e ≤ 216) OR (e ≥ 2256) OR (e is not odd)), then return (FAILURE, 0, 0).»
  - Step 4.2: «Obtain a string p of (nlen/2) bits from a DRBG that supports the security_strength.» 4.2.1: «(Optional) The two most significant bits in p may be set arbitrarily.»
  - Step 4.4: «If ((p < ( 2 )(2(nlen / 2) – 1)), then go to step 4.2.»
  - Step 4.5: «If (GCD(p − 1, e) = 1), then 4.5.1 Test p for primality as specified in Appendix B.3 …»
  - Step 5.4 (q): the same as 4.4. Step 5.5: «If (|p – q| ≤ 2nlen/2 – 100), then go to step 5.2.» Step 5.6: «If (GCD(q−1, e) = 1) then …»
- **B.9, step 3 (where the text keeps the root):** «Generate a random number X … such that √2(2^(nlen/2−1)) ≤ X ≤ (2^(nlen/2) − 1).»
- **On the smoothness of p − 1:** F1 (claim A6, confirmed) read that A.1.3 only asks for `GCD(p − 1, e) = 1`; the condition «(p–1) has a prime factor p1» belongs to case B of A.1.1 («Primes with Conditions», A.1.4 to A.1.6), which is another method, not mandatory. Table A.1 asks in that case B for auxiliary factors of more than 140 bits for 2048 ≤ nlen ≤ 3071.

## The guard

G3 receives p, q, e and nlen (here always nlen = 2048, the declared size, not the size of n). It accepts the key only if all four parts pass:

| Part | What it looks at | Where it comes from |
|---|---|---|
| **G3a** | √2·2^(nlen/2 − 1) ≤ x ≤ 2^(nlen/2) − 1, for x = p and for x = q. In exact integers: x² ≥ 2^(nlen − 1) and x ≤ 2^(nlen/2) − 1 (no floating point) | FIPS 186-5 A.1.1 2(b) and 2(c); A.1.3 steps 4.4 and 5.4 |
| **G3b** | p − 1 and q − 1 are **not B-smooth**: each keeps a prime factor > B after removing all primes ≤ B. **B = 2²⁰**, fixed here. Computed with repeated gcd against ∏ primes ≤ 2²⁰ (82,025 primes) | **Beyond FIPS**: A.1.3 does not ask for it (F1, A6) |
| **G3c** | \|p − q\| > 2^(nlen/2 − 100) | A.1.1 2(d); A.1.3 step 5.5. It is G1 of TC009 |
| **G3d** | gcd(p − 1, e) = 1 and gcd(q − 1, e) = 1 | A.1.1 2(a); A.1.3 steps 4.5 and 5.6 |

**Why B = 2²⁰:** it is the bound of the Pollard p − 1 attack of TC009 (its G2) and of TC024. G3b rejects exactly what that attack, with that bound, could open through the smoothness of p − 1 (and a bit more: also smooth p − 1 with a prime power greater than B). **Its blind spot is, by construction, a p − 1 with a single factor slightly larger than B**: it is predicted below (T1).

**What G3 does not look at (on purpose, and it is said):** that p and q are prime; the range of e (A.1.1 1(b), step 2 of A.1.3); that d > 2^(nlen/2) (A.1.1 3(a)); p + 1 (Williams' p + 1 attack); the quality of the DRBG. G3 is for keys we generate: it does not certify anyone's keys.

### Variants and controls of the guard

- **G3b′ (Pollard):** the same question asked the way the attacker asks it: it rejects if 2^M ≡ 1 (mod p) or (mod q), with M = ∏ r^⌊log_r B⌋ for r prime ≤ B = 2²⁰ (the M of `a_pm1` from TC024). Only to measure its cost and compare.
- **C-G3b:** the repeated gcd gives the same cofactor as dividing one prime at a time (on the 13 locks and traps and on the first 500 good keys).
- **C-G3c:** G3c gives the same as `g1` from TC024 with nlen = 2048.
- **MG-float, a mutant of the guard:** G3a with the bound in floating point, `x >= math.sqrt(2) * 2.0**1023`. `math.sqrt(2)` rounds up (≈ 1.4142135623730951 > √2): the bound ends up ≈ 2^969.8 above the true one. It is the same kind of error that brought down TC024-b (F18).
- **Informative (not part of G3):** "e in range" (2^16 < e < 2^256, e odd) and "d exists" (e invertible modulo lcm(p − 1, q − 1)).

## Fixed inputs

- **Generator:** TC024's `Flujo` (SHAKE-256 in counter mode), with seed `TC025/<parte>/v1`. **It is not an approved DRBG** and the primality test is `gmpy2.is_prime(·, 30)`, not the one in appendix B.3: the generator imitates the steps of A.1.3; it is not a FIPS generator.
- **Good keys:** N = **5000** keys with nlen = 2048 and e = 65537, seed `TC025/buena/<i>/v1`, i = 0…4999, with steps 4.2 to 4.7 and 5.2 to 5.8 of A.1.3 (without the optional 4.2.1: the two high bits are not forced, so step 4.4 really discards). The generator's bound is computed separately from G3a's (⌈√2·2^1023⌉ = isqrt(2^2047) + 1), so each one controls the other. Each prime is also tested with FLINT's BPSW. **By construction, the generator already satisfies G3a, G3c and G3d**: on the good keys what is really measured is G3b (which the generator does not impose) and the cost.
- **TC024 locks:** CONTROL, M1, M2, M3 and M4, regenerated with `tc024.candados("TC024")` (the same seed) and compared with `evidence/TC024-b/h3.json` (control C-REPRO). For G3 they are given e = 65537 (TC024 did not fix e).
- **Traps** (each with its own seed; the other prime comes from the A.1.3 generator):

| Id | What it is |
|---|---|
| T0 | p − 1 = 2·∏ distinct odd primes < 2¹⁶ (2¹⁶-smooth), with p of 1024 bits and p ≥ √2·2^1023 (unlike M3, which was 1013 bits) |
| T0q | the same on q (does G3b look at both primes?) |
| T1 | **almost smooth**: p − 1 = 2·r·∏ primes < 2¹⁶, with r prime between 2²⁰ and 1.5·2²⁰ (a single factor slightly above B); p of the correct size |
| T2a | p = the largest prime smaller than √2·2^1023 (with gcd(p − 1, e) = 1): it has 1024 bits and is just below the bound |
| T2b | p of 1024 bits at random, smaller than √2·2^1023 |
| T2c | boundary control: p = the smallest prime greater than or equal to √2·2^1023 |
| T3 | e = 3 and p ≡ 1 (mod 3), that is gcd(p − 1, 3) = 3; q with gcd(q − 1, 3) = 1 |
| T3c | control: e = 3 with gcd(p − 1, 3) = gcd(q − 1, 3) = 1 |

- **Attacks on the n of the traps** (with TC024's harness: a child with a cap of 120 s and 1 GB): Pollard p − 1 stage 1, base 2, B = 2²⁰ (`a_pm1` from TC024) on the 8 traps, and with B = 2²¹ on T1.
- **Machine:** war, WSL2 Ubuntu 24.04 (user `cris`), TC024's venv (`~/tc024/venv`: Python 3.12.3, python-flint 0.9.0 with FLINT 3.6.0, gmpy2 2.3.2). Shared machine: another agent is doing browser tests at the same time.
- **Receipt:** `tools/evidencia.py --id TC025` on a clean clone passed with `git bundle`; the log sealed with `experiments/B0/sellar.py`. It is launched as a **Windows scheduled task** (`Register-ScheduledTask`, `conhost.exe --headless wsl.exe … lanzar_guerra.sh`, `ExecutionTimeLimit` 0) so as not to depend on ssh from the Mac. If the run goes wrong, it is repeated with another id (`TC025-b`), with its own pre-registration, and this is declared. Files of a receipt are never moved.
- **Budget:** 1 hour of compute and less than 1.5 GB of RAM. Estimated from the smoke test: ≈ 25 min and ≈ 100 MB (plus one attack child at a time, capped at 1 GB).

## Seen before this pre-registration

- From TC024 (in its RESULTADOS): the sizes of p and q of the five locks (M3: 1013 and 1035 bits; M4: 20 and 2028 bits; the others, 1024 and 1024), G1 on each one, and that M3 and M4 open with p − 1. That is why the G3a predictions on M3 and M4 are not a bet: the sizes were already known. **G3 was not computed on the TC024 locks** (neither gcd(p − 1, 65537) nor the cofactor).
- Two smoke tests on war with unrelated seeds (`humo` and `humo2`; locks regenerated with those seeds, not with `TC024`), with the final script except for the default values of N and the two cost thresholds (corrected after the first; the second ran with the final file, SHA-256 `2990d155…`):
  - the 178 prediction cells for locks and traps came out as predicted here, in both;
  - G3: 1 to 4 ms per key; G3b′: 0.9 to 1.6 s per key; generating a good key: 0.05 to 0.08 s; naive division: ≈ 16 ms per key; Pollard B = 2²⁰ on n: ≈ 2.3 s; B = 2²¹ on T1: 4.6 to 4.7 s; RSS ≈ 100 MB;
  - on 6 + 4 good keys, 0 rejections; the smooth part of p − 1 (what is ≤ B) had a median of 17 bits and a maximum of 50 bits (12 primes);
  - **T2a and T2c do not depend on the seed**: I have already seen them (T2a is 1074 below the bound; T2c, 36 above) and seen what G3 and MG-float say about them.
  - With that, N = 5000 and N′ = 1000 (G3b′) and the cost thresholds were fixed.

## Predictions

### P1 · TC024 locks and traps (each cell)

"passes" = P, "rejects" = R. G3 = the verdict of the whole guard. G1 = TC009's (with nlen = bits of n).

| Key | G3a p | G3a q | G3b p | G3b q | G3c | G3d p | G3d q | **G3** | G1 | G3b′ | MG-float | e in range | d exists |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CONTROL | P | P | P | P | P | P | P | **accepts** | P | P | P | P | yes |
| M1 p = q | P | P | P | P | R | P | P | **rejects** | R | P | P | P | yes |
| M2 \|p − q\| ≈ 2⁵⁰⁰ | P | P | P | P | R | P | P | **rejects** | R | P | P | P | yes |
| M3 smooth p − 1 | R | R | R | P | P | P | P | **rejects** | P | R | R | P | yes |
| M4 20-bit prime | R | R | R | P | P | P | P | **rejects** | P | R | R | P | yes |
| T0 | P | P | R | P | P | P | P | **rejects** | P | R | P | P | yes |
| T0q | P | P | P | R | P | P | P | **rejects** | P | R | P | P | yes |
| T1 almost smooth | P | P | P | P | P | P | P | **accepts** (blind spot) | P | P | P | P | yes |
| T2a | R | P | P | P | P | P | P | **rejects** | P | P | R | P | yes |
| T2b | R | P | P | P | P | P | P | **rejects** | P | P | R | P | yes |
| T2c | P | P | P | P | P | P | P | **accepts** | P | P | **R (false alarm of the mutant)** | P | yes |
| T3 e = 3 | P | P | P | P | P | R | P | **rejects** | P | P | P | R | **no** |
| T3c e = 3 | P | P | P | P | P | P | P | **accepts** (gap: G3 does not look at the range of e) | P | P | P | R | yes |

Notes: on CONTROL, M1, M2 and M4 the G3d prediction carries a risk of ≈ 1/65,536 per prime (that 65,537 divides p − 1 by chance); on M3, T0, T0q and T1 it is safe (the factors of p − 1 are < 2¹⁶ or r > 2²⁰). On M1, "d exists" is computed with lcm(p − 1, p − 1); it is not a valid RSA key.

**Attacks on n** (opens = returns a verified factor; the time, within the interval):

| Trap | Pollard B = 2²⁰ | Pollard B = 2²¹ |
|---|---|---|
| T0, T0q | **opens**, 0.1 to 60 s | — |
| T1 | **no** | **opens**, 0.1 to 120 s |
| T2a, T2b, T2c, T3, T3c | no | — |

Why T1 with B = 2²⁰ does not open: it would need r not to divide the order of 2 modulo p, with probability ≈ 1/r ≈ 2⁻²⁰.

P1 rule: each cell holds if what is observed is what was predicted. All are counted and those that do not hold are published.

### P2 · The good keys

| Id | Prediction |
|---|---|
| H-BUENAS | G3 accepts all 5000 |
| H-FA | **0 false alarms from G3b** in 5000 keys (10,000 primes). The 95 % Clopper–Pearson interval is published: with 0 of 5000 it is [0; 0.074 %]. That interval says how much we could see with N = 5000, not what the rate is: Dickman's heuristic gives, for a 1023-bit p − 1, ρ(1023/20) ≤ 1/Γ(52.15) ≈ 4·10⁻⁶⁷ per prime (a calculation, not a measurement) |
| H-COSTO-G3 | median cost of the whole G3 (all four parts) between 0.5 and 20 ms per key. The p95 and the maximum are also published |
| H-COSTO-G3b′ | median of G3b′ (Pollard on p and q) between 0.5 and 5 s per key, on the first 1000 |
| H-G3b′ | G3b′ and G3b give the same on those 1000 (all pass) |
| H-MGf | the MG-float mutant accepts all 5000 (for a random prime to fall between √2·2^1023 and the rounded bound has probability ≈ 2⁻⁵²) |
| No prediction | the smooth part of p − 1 (median and maximum, in bits); the cost of generating a key |

### Controls (if one fails, what it controls does not count)

| Control | Prediction |
|---|---|
| C-REPRO | the five regenerated locks are identical to `evidence/TC024-b/h3.json` (p, q and n) |
| C-PRIMOS | p and q of locks and traps are prime according to FLINT (proof up to 1100 bits; BPSW above); on the good keys, FLINT's BPSW |
| C-G3b | repeated gcd = naive division on all those checked |
| C-G3c | G3c = G1 (nlen = 2048) on all |

The verdicts are computed by `tc025.py` itself (`veredictos.json`), with these predictions copied into the code (`PRED`, `PRED_EXTRA` and the thresholds in `pred_buenas`). Differences from the predictions are results: the script exits with 0 anyway.

## Evidence it leaves

`evidence/TC025/`: `TC025.run.json` (receipt), `TC025.log.tsv` (sealed log), `TC025.out`, `TC025.err`, `entorno.txt`, `recursos.csv`, `g3.json` (locks and traps with p, q, n, each part of G3, variants and attacks), `buenas.tsv` (one row per good key, with p and q in hexadecimal), `costos.json` and `veredictos.json`.

## What this does NOT show

- **It does not certify real keys.** G3 is tested with keys made here with a test generator; it was not run on anyone's key, and passing G3 does not make a key secure.
- **G3b goes beyond FIPS 186-5:** A.1.3 asks nothing about the smoothness of p − 1. A key that G3b rejects may comply with FIPS. And the other way around: passing G3b does not protect against a Pollard with a larger bound, or stage 2, or p + 1, or ECM.
- G3a and G3d are form conditions: rejecting T2 does not mean there is a known attack against that key.
- Nothing about the Riemann hypothesis.
- It is not an independent reproduction: the same author wrote the generator, the guard, the traps and the predictions, and gmpy2 and FLINT are both tool and checker.
