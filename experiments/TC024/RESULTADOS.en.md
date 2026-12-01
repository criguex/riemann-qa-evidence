Spanish original: [RESULTADOS.md](RESULTADOS.md). Translated with AI assistance; if they differ, the Spanish original prevails.

# TC024 · How hard is it to un-multiply? Results

Pre-registrations: [prereg/TC024-estres-de-candados.md](../../prereg/TC024-estres-de-candados.md) (commit `64459fd`, before running), [prereg/TC024-b-repeticion-h3-y-h4.md](../../prereg/TC024-b-repeticion-h3-y-h4.md) (`b88e698`, after seeing TC024) and [prereg/TC024-c-raiz-sin-redondeo.md](../../prereg/TC024-c-raiz-sin-redondeo.md) (`dd8ac36`, after seeing TC024-b).
Readable version: [features/en/10-candados-estres.feature](../../features/en/10-candados-estres.feature).

- **Where:** guerra, WSL2 Ubuntu 24.04 (Intel i7-12650H, 16 threads, P and E cores not pinned), Python 3.12.3, python-flint 0.9.0 (FLINT 3.6.0, 1 thread), gmpy2 2.3.2 (GMP 6.3.0), Node v22.23.5. The machine is shared.
- **Who:** an AI assistant (Claude Code, Opus 5.5), at Cristian Guerra's request. **It is not an independent reproduction.**
- **Only semiprimes generated here** with a fixed seed. Nobody's real key.

## The three runs (all with a receipt, clean tree)

| Run | Receipt | Commit | Duration | Code | What counts from it |
|---|---|---|---|---|---|
| TC024 | `evidence/TC024/TC024.run.json` | `64459fd` | 1786 s | **1** | H1, C-VER, H2 (and the H2 analysis) |
| TC024-b | `evidence/TC024-b/TC024-b.run.json` | `b88e698` | 871 s | 0 | H3 |
| TC024-c | `evidence/TC024-c/TC024-c.run.json` | `dd8ac36` | 90 s | 0 | H4 and the final verdicts (`evidence/TC024-c/veredictos.json`) |

Why there were three (my errors, in [FINDINGS F17 and F18](../../FINDINGS.md)):

1. **TC024 crashed in two places.** `h3()` did `factor, extra = r["res"]` and ρ returns three values: the H3 process crashed at M4 · ρ (second 767). And in H4, the U1 sweep of `pagina.mjs` applied `BigInt` to the whole text of the match and Node crashed (second 1780). H1, C-VER and H2 finished fine.
2. **TC024-b** repeated H3 (the five locks) with `h3_b.py` and H4 with `pagina_b.mjs` (one line changed in each). H3 came out complete. In H4, the R cases from 110 to 150 bits came out «false» because of another harness error: `correr()` passed the root through `JSON.parse` and rounded it to 53 bits.
3. **TC024-c** repeated H4 with `pagina_c.mjs` (one more line). It came out clean.

The scripts that already had a receipt were not touched; each fix is a new copy. The repeats are in `experiments/G2/corridas-repetidas.tsv`.

## Verdicts

| Id | Registered prediction | Observed | Verdict |
|---|---|---|---|
| H1 | Every median of p × q < 1 ms (and < 10 µs); the clock sees > 1 ms in a control | Maximum 3.69 µs (Python int, p and q of 2048 bits); with 1024 bits, 1.03 µs (int) and 0.185 µs (gmpy2). Control: 20.7 ms | **PASS** (also < 10 µs) |
| H2 · trial division | b ∈ [0.40; 0.60]; last size 56 to 64 bits | b = **0.499** (R² = 0.9994); last 60 bits (24.0 s); 60 s cap at 64 bits, 3 of 3 | **PASS** |
| H2 · ρ | b ∈ [0.20; 0.33]; last 100 to 124 bits | b = **0.248** (R² = 0.989); steps: 0.245; last 108 bits (44.9 s); 120 s cap at 112 bits, 1 of 3 | **PASS** |
| H2 · FLINT | c ∈ [0.6; 1.4]; last 230 to 290 bits | c = **0.843** (R² = 0.992, from 128 bits); last 250 bits (141 s); 300 s cap at 260 bits, 1 of 3 | **PASS** |
| H2 · order | From 56 bits: FLINT < ρ < trial division | 0 violations | **PASS** |
| H2 · extrapolation | At 2048 bits all three > age of the universe; at 1024, > 10⁶ years | Yes in all 6 (see below) | **PASS** (it is an extrapolation) |
| H3 | 24 attack cells and 5 G1 cells with a prediction; FLINT on M4 without a prediction | 29 of 29 as predicted; the control was opened by none; FLINT opened M4 in 39.9 s | **PASS** |
| H4 | What the interface allows does not fail; outside it, the marked failures | 55 of 55 cases with a prediction as predicted; 2 without a prediction (150-bit root: ok in 0.65 s; 160-bit: hangs) | **PASS** |
| C-CORRECCIÓN | 0 unverified factorizations; the generated primes pass FLINT | 267 factorizations verified, 0 discrepancies; the 10 primes of H3, tested with FLINT | **PASS** |
| C-VER | Accepts the good factor and rejects 5 false ones | 6 of 6 | **PASS** |

## H1 · Multiplying (`evidence/TC024/h1.json`)

Median per multiplication, 15 measurements of 100,000 to 10,000,000 multiplications each:

| p and q of | n of | Python int | gmpy2 |
|---|---|---|---|
| 16 bits | 32 | 21.9 ns | 28.0 ns |
| 64 bits | 128 | 39.1 ns | 30.3 ns |
| 256 bits | 512 | 113 ns | 42.1 ns |
| 512 bits | 1024 | 291 ns | 72.1 ns |
| 1024 bits | 2048 | **1.03 µs** | 0.185 µs |
| 2048 bits | 4096 | 3.69 µs | 0.573 µs |

## H2 · Un-multiplying (`evidence/TC024/medianas.tsv`, raw data in `h2_<método>.tsv`)

Median of 3 balanced semiprimes per size (wall time; CPU time is in the table and is similar). Excerpt:

| n (bits) | Trial division | ρ (Brent) | FLINT |
|---|---|---|---|
| 20 | 45 µs | 123 µs | 102 µs |
| 32 | 1.15 ms | 195 µs | 103 µs |
| 40 | 21.9 ms | 340 µs | 163 µs |
| 48 | 360 ms | 1.35 ms | 213 µs |
| 56 | 5.82 s | 4.44 ms | 289 µs |
| 60 | **24.0 s** | 10.7 ms | 649 µs |
| 64 | 60 s cap (3 of 3) | 9.46 ms | 1.45 ms |
| 80 | | 330 ms | 7.94 ms |
| 96 | | 5.04 s | 7.64 ms |
| 108 | | **44.9 s** | 13.8 ms |
| 112 | | 120 s cap (1 of 3) | 18.1 ms |
| 128 | | | 50.6 ms |
| 160 | | | 735 ms |
| 200 | | | 5.55 s |
| 240 | | | 73.2 s |
| 250 | | | **141 s** |
| 260 | | | 300 s cap (1 of 3) |

The chart is in [`evidence/TC024/video/tc024-tiempos.svg`](../../evidence/TC024/video/tc024-tiempos.svg) (light and dark mode).

![Time against bits](../../evidence/TC024/video/tc024-tiempos.svg)

### Extrapolations (`evidence/TC024/ajustes.json`): **EXTRAPOLATION, not measurement**

| Method | Fitted model | 1024 bits | 2048 bits | 2048 bits ÷ age of the universe |
|---|---|---|---|---|
| Trial division | log₂ t = −25.39 + 0.499·bits | ~10¹³⁹ years | ~10²⁹³ years | ~10²⁸³ |
| ρ | log₂ t = −21.59 + 0.248·bits | ~10⁶² years | ~10¹³⁹ years | ~10¹²⁹ |
| FLINT (quadratic sieve) | ln t = −20.19 + 0.843·√(ln n·ln ln n) | ~5·10⁸ years (less than the age of the universe) | ~10²¹ years | ~10¹¹ |
| GNFS, **unmeasured reference** | 2700 core-years (RSA-250) × e^(L(k) − L(829)) | ~5.4·10⁵ core-years | ~6.3·10¹⁴ core-years | ~4.6·10⁴ on one core |

Assumptions, written before running: the same machine and one core; the measured curve stays the same outside the range (from 60, 108 and 250 bits up to 2048); no memory limit; for trial division and ρ, the fact that big-number arithmetic costs more is ignored (that lowers the figure). The quadratic sieve is not the best method at those sizes: with GNFS and a million cores, the reference gives ~6.3·10⁸ years for 2048 bits, **less than the age of the universe**. So the phrase «more than the age of the universe» holds only for our methods on one core. The RSA-250 anchor is from Wikipedia («RSA numbers»); the primary source could not be opened. The age of the universe, 1.38·10¹⁰ years (Planck 2018, according to Wikipedia).

## H3 · Badly made 2048-bit locks (`evidence/TC024-b/h3.json`)

| Lock | G1 | Fermat (2²⁰) | p − 1 (B = 2²⁰) | Trial division (2²⁴) | ρ (60 s) | FLINT (120 s) |
|---|---|---|---|---|---|---|
| CONTROL | passes | no (0.42 s) | no (3.8 s) | no (4.8 s) | cap | cap |
| M1 · p = q | rejects | **opens in 128 µs** (1 iteration) | no | no | cap | **opens in 2.32 s** |
| M2 · \|p − q\| ≈ 2⁵⁰⁰ | rejects | **opens in 197 µs** (1 iteration) | no | no | cap | cap |
| M3 · smooth p − 1 (p of 1013 bits, 70 factors ≤ 64,007) | passes | no | **opens in 4.43 s** | no | cap | cap |
| M4 · p of 20 bits | passes (**G1 blind spot**) | no | **opens in 3.33 s** | **opens in 189 ms** | **opens in 3.34 ms** (1022 steps) | **opens in 39.9 s** (no prediction) |

In the crashed TC024 run, the same attacks on CONTROL to M3 gave the same (opens or does not open) with similar times (Fermat on M1: 0.4 ms; FLINT on M1: 2.7 s; p − 1 on M3: 3.8 s); trial division opened M4 in 0.19 s before the crash. The p − 1 and trial division times on M2 and M3 in TC024-b (11 to 14 s, against 4 to 5 s in TC024) show the noise of the shared machine.

## H4 · The page's lock (`evidence/TC024-c/h4.json`)

`site/candados.html` was not edited: SHA-256 `b4bfcc8d…7b27`. It was run in Node with a fake DOM and a single added line that exposes the internal functions (details in the pre-registration).

**What the interface allows does not fail:** the 441 pairs from the `<select>` elements (420 round trips correct with the 26 letters; the 21 with p = q give «Elige dos primos distintos»), empty messages, messages with ñ, of 100,000 letters, with HTML (nothing is injected into the table) and with ligatures, and the spy with its two locks («cerca» opens in 1 step; «lejos» does not, in 100,000).

**Latent failures** (inputs the interface does not allow; I report them for the agent that fixes the page):

| Function | Input | What happens |
|---|---|---|
| `armar` + close | p = 0, or «» (what a `<select>` with a foreign value leaves) | **crashes**: `RangeError: Division by zero` in `potMod` |
| `armar` | p = 1 | **hangs**: φ = 0 and `while (mcd(e, phi) !== 1n)` does not end |
| `armar` | p = −7 | false result: opens «HOLA» as «AAAA» (d ≤ 0) |
| `armar` | p = 15, q = 21 (not primes) | false result: «Hġ[A», no warning |
| `armar` | p = 2, q = 3 (n = 6 < 26) | false result: «BC@A», no warning |
| `armar` | «abc», «7.5», «1e2» | **crashes**: `SyntaxError` from `BigInt` |
| `esPrimo` | 318665857834031151167461 and 3317044064679887385961981 | says «prime» and they are composite: the 12 fixed bases (2 to 37) are not enough (the same pseudoprimes as in TC010) |
| `esPrimo` | a Number instead of BigInt | crashes (`TypeError`) |
| `raiz` | n of 160 to 1024 bits | **hangs**: it starts from `Math.sqrt(Number(n))` and corrects by 1 at a time; at 140 bits it already takes 15 ms, at 150 bits 0.65 s |
| `raiz` | n of 2048 bits | **crashes**: `Number(n)` is `Infinity` |
| `fermat` | n = 101 (prime), 0, 1 or −15 | says «¡Abierto!» with false primes («1 y 101», «0 y 0», «1 y 1», «−15 y 1») |
| `fermat` | semiprime of 256 / 2048 bits | hangs / crashes (because of `raiz`) |

Today none of them can be seen from the page: the `<select>` elements only offer primes from 11 to 97, and the spy's locks have n of ~80 bits, where `raiz` is exact and `esPrimo` is deterministic (n < 3.18·10²³).

**Measurement without a prediction (U1):** in 2,314 of the 10,920 locked letters (21 %), mᵉ < n, so the «locked» number is mᵉ unreduced and it opens with an integer root, without the key. It happens with some letter other than A in 404 of the 420 pairs. Also, 52 letters other than A stay the same when locked (in 30 pairs). The page already warns about A; it says nothing about this. It is not a code error: it is textbook RSA with a small e and single letters.

## What this touches in TC009 and TC010

- **TC009's G1** (\|p − q\| > 2^(nlen/2 − 100)) rejected M1 and M2, as in TC009, and let through M3 (again: smooth p − 1, TC009's blind spot) and **M4**, the 20-bit prime, which TC009 had not tested. G1 only looks at the distance between p and q; a size check on each prime (FIPS 186-5 asks for p, q ≥ √2·2^(nlen/2 − 1), not implemented here or in TC009) would have caught it.
- **Pollard p − 1** with B = 2²⁰ (TC009's G2) opened M3 in 4.4 s, as TC009 opened its M5 in ≈ 2.2 s; it also opened M4, because p − 1 < 2²⁰ is trivially 2²⁰-smooth.
- **TC010's Miller–Rabin:** the page's `esPrimo` is TC010's mutant MB («first 12 bases»), and the same pseudoprimes kill it.

## Budget on guerra

Smoke tests ≈ 6 min. Runs with a receipt: TC024 1786 s, TC024-b 871 s and TC024-c 90 s of wall time, ≈ 46 min in total. Sum of the times of each attempt (≈ CPU): trial division 4.6 min, ρ 7.8 min, FLINT 28.1 min, H3 ≈ 10.7 min (TC024) and ≈ 12.8 min (TC024-b), H1 and H4 ≈ 3 min: ≈ 67 min. Video recording in Windows Chromium: about 10 min (not measured; the output was lost when ssh dropped). Total ≈ 85 min of compute, within the 2 hours. RAM: the peak summed RSS of the TC024 processes was 302 MB; FLINT on M4 reached 108 MB.

## Video

[`evidence/TC024/video/candados.html`](../../evidence/TC024/video/candados.html) (54 s, offline, built by `video.py` from `video_plantilla.html`; each figure carries in a comment the file it comes from), recorded frame by frame on guerra (`grabar.py`, Playwright 1.62.0 and Windows Chromium 151, reused) and assembled on the MacBook with ffmpeg: `tc024-candados.mp4` (1.4 MB) and `tc024-candados.gif` (1.1 MB). Details in `tc024-candados.video.json`. Scenes: multiplying (1.03 µs), the un-multiplying bar growing up to 260 bits, the five 2048-bit locks and the extrapolation, marked as such, with the GNFS reference.

## Unpredicted observations (without interpretation)

- FLINT and ρ have a fixed cost of ≈ 0.1 ms: up to 24 bits, trial division in pure Python beats them (45 µs at 20 bits). FLINT has jumps (68 bits: 5.2 ms; 72 bits: 2.3 ms; 160 bits: 0.73 s; 164 bits: 0.52 s), perhaps due to algorithm switches (SQUFOF up to 76 bits, then the sieve).
- FLINT's extrapolation to 1024 bits (~5·10⁸ years) falls **below** the age of the universe; only 2048 bits exceeds it.
- On M4, FLINT took 39.9 s: it finds p quickly, but proves that q (2028 bits) is prime.
- ρ on M4 opened in 1022 steps, close to √(2²⁰) = 1024.

## What this does NOT show

- **Anything about the Riemann hypothesis.** RSA does not depend on it and this does not touch it either.
- That RSA-2048 is secure: the extrapolation is of our methods on one core. With GNFS and many machines the figure drops enormously (see the table), and nothing here speaks of quantum computers.
- That failing to open the control lock within the caps proves it cannot be opened.
- That real generators avoid M1 to M4: here they are made on purpose with a test generator.
- That the page is broken for the visitor: the H4 failures are latent, with inputs the interface does not let you type.
- It is not an independent reproduction: gmpy2 and FLINT are both tool and verifier, and the same author wrote the attacks, the harness and the oracles.

## Note of 2026-11-25 (later): TC024-d, H4 against the fixed page

What is above does not change: it refers to the page that TC024-c tested (`b4bfcc8d…7b27`). This note adds a new run.

- **What changed:** on the `sitio-mejoras` branch (commit `2a273bc`), `site/candados.html` checks the inputs of `armar`, `esPrimo`, `raiz` and the spy, and rejects with a clear message. `esPrimo` uses the first 13 prime bases (2 to 41), which are exact below A014233(13) = 3317044064679887385961981 (F1, A3), and the page accepts nothing from that number up: «Este número es muy grande para esta página». `raiz` is exact with integers. Details in the pre-registration: [prereg/TC024-d-candado-corregido.md](../../prereg/TC024-d-candado-corregido.md) (commit `2a273bc`, with the page and the harness).
- **How:** `experiments/TC024/pagina_d.mjs`, a new copy of the harness (the scripts with a receipt were not touched), with the same fake DOM and the same oracle. Receipt: `evidence/TC024-d/TC024-d.run.json`, on guerra (Node v22.23.5), on a clean clone passed with `git bundle`; 6.9 s, code 0. Before that there were two smoke runs, declared in the pre-registration: the first failed S2 because of a harness error (it did not count the 16 pairs without «loose» letters).
- **Result (`evidence/TC024-d/h4.json`): PASS.** 69 of 69 cases with a prediction as predicted, 1 without a prediction; no case «hangs», «exception» or «false».

| What failed in TC024-c | In TC024-d |
|---|---|
| `armar` with p = 0, «», «abc», «7.5», «1e2»: it crashed | rejects with a warning («p está vacío: elige un número», «p = «abc» no es un número entero», …) |
| `armar` with p = 1: it hung | rejects with a warning («es muy chico: elige un primo desde 11») |
| `armar` with 15 and 21, 2 and 3, −7: false result without warning | rejects with a warning («p = 15 no es primo: 15 = 3 × 5.») |
| `esPrimo` of 318665857834031151167461: «prime» | says composite, like FLINT |
| `esPrimo` of 3317044064679887385961981, of 2¹²⁷ − 1 and of 1024- and 2048-bit numbers | «too large for this page» (it says neither «prime» nor «composite») |
| `raiz` of 160 to 1024 bits: it hung; of 2048: it crashed | exact up to the limit (also on 2,004 squares k², k² ± 1); from 100 bits, «too large» |
| The spy with n = 101, 0, 1 or −15: «¡Abierto!» with false primes | rejects with a warning («n = 101 es primo: no está hecho con dos primos…») |
| The spy with 256 or 2048 bits: it hung or crashed | «too large for this page» |

- **The interface stays the same.** U1 gave the same numbers as TC024-c: 420 pairs with correct round trips, 21 rejections (p = q), 2,314 of 10,920 letters with mᵉ < n, 404 pairs with some letter other than A, 52 fixed letters other than A in 30 pairs. U2: in the 1,323 U1 runs, the old page and the new one give exactly the same keys, calculations, final state and table. The only difference, predicted: with p = q, the old page left on screen the calculations of the previous lock («n = p × q = 61 × 53») and the new one clears them (63 of 63).
- **What is new about the letters «without the key» (S1 and S2):** with 61 and 53 the page shows «La B es el 2, y 2 × 2 × 2 × 2 × 2 × 2 × 2 = 128… le sale 2: ¡la B, sin la llave!» and «letras: B, C». In the 420 pairs, its list equals the oracle's: 1,894 letters other than A (2,314 − 420); 404 pairs with an example that really opens and 16 that say «ninguna letra».
- **Without a prediction (E16):** `esPrimo(3317044064679887385961979)` (the limit minus 2) said «not prime». It is divisible by 17 (checked separately with trial division).
- **What this does not show:** that the page is a secure lock (it is still toy RSA with single letters, and now it explains that); that 13 bases are enough above the limit (they are not, hence the cap); anything about the Riemann hypothesis. The same assistant fixed the page and wrote the harness: it is not an independent test.

> **Note of 2026-11-25 (TC025):** the lock guard G3 of [TC025](../TC025/RESULTADOS.en.md) rejects M1, M2, M3 and M4 with the same locks (regenerated identical to `evidence/TC024-b/h3.json`) and accepts the control one; M3 and M4, which G1 let through, are caught by the FIPS 186-5 size check (G3a) and the p − 1 smoothness check (G3b).
