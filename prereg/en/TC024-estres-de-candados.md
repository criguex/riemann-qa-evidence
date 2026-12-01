Translation of [prereg/TC024-estres-de-candados.md](../TC024-estres-de-candados.md), registered on 2026-11-25. Translated with AI assistance after registration; the Spanish original is the registered document and prevails.

# TC024 · How hard is it to un-multiply? Stress tests of the locks

Registered on 2026-11-25, before the run with a receipt. The scripts (`experiments/TC024/tc024.py`, `oraculo_h4.py`, `pagina.mjs`, `analizar.py` and `correr.sh`) are committed together with this pre-registration and are not changed after running.
The readable version is in [`features/10-candados-estres.feature`](../../features/10-candados-estres.feature).

AI use: written and run by an AI assistant (Claude Code, Opus 5.5) at the request of Cristian Guerra. **It is not an independent reproduction.**

Translator's note on names: the Spanish original calls the Windows machine «guerra» in this document; it is the same machine called "war" in other pre-registrations. This translation writes "war" in the prose and keeps `guerra` unchanged inside paths, file names and commands.

## Why

Station 6 of the site (`site/candados.html`) says that multiplying two primes is easy and that un-multiplying the result is extremely hard when the numbers are huge. Here that is measured, with data and not from memory: how much multiplying costs, how much factoring costs with three methods as the lock grows, which badly made locks open in one go, and whether the page's JavaScript holds up under extreme inputs.

**Only semiprimes generated here**, with a fixed seed and for educational purposes. No real key belonging to anyone is attacked.

## Fixed inputs

- **Generator:** SHAKE-256 in counter mode (as TC009). Seed `TC024/<parte>/<tamaño>/<repetición>/v1`. Each k-bit prime has its two high bits set to 1 (so n = p·q has exactly 2k bits) and passes `gmpy2.is_prime(·, 30)`.
- **Independent test of each prime and of each factor found:** FLINT (`fmpz.is_prime`, which proves primality, up to 1100 bits; `fmpz.is_probable_prime`, BPSW, above 1100 bits) and also `gmpy2.is_prime(·, 30)` for the factors. Each factorization is checked by multiplying back.
- **Machine:** war, WSL2 Ubuntu 24.04 on Windows, Intel i7-12650H (16 threads: P and E cores mixed, not pinned), Python 3.12.3 (venv with uv in `~/tc024/venv`), python-flint 0.9.0 (FLINT 3.6.0, 1 thread), gmpy2 2.3.2 (GMP 6.3.0), sympy 1.14.0 (not used in the calculations), Node v22.23.5 (official binary in `~/tc024/node`, SHA-256 checked against `SHASUMS256.txt`).
- **Receipt:** `tools/evidencia.py --id TC024` run on war on a clone of the repo passed with `git bundle`; the whole log sealed with `experiments/B0/sellar.py`. If the run goes wrong, it is repeated with another id (`TC024-b`) and this is declared.
- **Budget:** at most 2 hours of compute on war. RAM: each attempt runs in a child process with `RLIMIT_AS` (512 MB for trial division and ρ, 768 MB for FLINT in H2, 1 GB in H3); at most 4 compute processes at once. `recursos.csv` measures RAM and load every 15 s.
- **What FLINT uses inside** (read in the source code of FLINT v3.6.0, the version that comes with python-flint 0.9.0; `src/fmpz_factor/factor.c` SHA-256 `1090f508…`, `factor_no_trial.c` `72ab9bd9…`, `factor_smooth.c` `b955cbc1…`, `src/ulong_extras/factor.c`):
  - n of one word (≤ 64 bits): `n_factor`: trial division, Pollard–Brent ρ, Hart's one-line method and SQUFOF.
  - larger n: trial division (1000 primes), primality test, perfect power, `fmpz_factor_smooth` (trial division with a tree and ECM with Montgomery curves, looking for factors of up to bits/3 − 17 bits, at most 100), and then **SQUFOF if the cofactor has ≤ 76 bits** or **the quadratic sieve (`qsieve_factor`)** if it is larger. Each factor it returns has its primality proved.
  - The online documentation (3.7.0-dev) says the same in one sentence: "combines trial division, perfect power detection, the elliptic curve method, Pollard–Brent rho, SQUFOF and the quadratic sieve, and proves the primality of every factor it returns".

## Seen before this pre-registration (smoke tests, seed `humo`, they do not count)

They were run to set caps and check that the code works. They are declared because I already know those numbers:

- Full `cver` (6 of 6 respond) and full H1 with the seed `humo`: the highest median was 4.3 µs (Python int, p and q of 2048 bits); the clock control, 25 ms.
- H2: trial division at 40, 48 and 52 bits (52 bits ≈ 1.5 s); ρ at 64, 80 and 96 bits (96 bits ≈ 2 to 5 s); FLINT at 64 to 240 bits (160 bits ≈ 0.4 s; 200 bits ≈ 4 to 8 s; 240 bits ≈ 63 to 82 s wall, 50 to 62 s CPU, 97 MB of RSS). And a test fit of FLINT with only 128 to 152 bits gave c = 0.66.
- The five H3 locks generated with the seed `humo` (sizes and G1), without running any attack on them. The attacks were only tried with small numbers from TC009 (10007·10009 with Fermat; 2311·1019 with p − 1).
- H4: only control case K1 (61 and 53, «HOLA») to check the fake DOM.

## Hypotheses and predictions

### H1 · Multiplying is instant

p × q with p and q of 16, 32, 64, 128, 256, 512, 1024 and 2048 bits, with Python `int` and with `gmpy2.mpz`. `timeit`: at least 10,000 multiplications per measurement, 15 measurements, the median per multiplication is reported.

| Prediction | Rule |
|---|---|
| Every median < 1 ms | PASS if it holds in all 16 cases and the product is correct |
| (finer) every median < 10 µs | reported separately |
| Clock control: the same timer sees > 1 ms for trial division on a 40-bit semiprime | if not, H1 is invalid |

### H2 · Un-multiplying explodes

Balanced semiprimes (p and q of bits/2 bits each). The same n for the three methods. 3 semiprimes per size.

| Method | What it is | Sizes of n | Cap per attempt | Budget |
|---|---|---|---|---|
| trial division | Trial division in pure Python: 2 and then odd numbers up to √n | 20, 24, …, 120 | 60 s | 15 min |
| ρ | Pollard ρ, Brent's variant, 128 differences per gcd, gmpy2 arithmetic | 20, 24, …, 200 | 120 s | 20 min |
| FLINT | `fmpz.factor` (see above) | 20, 24, …, 196 and 200, 210, …, 400 | 300 s | 35 min |

Stopping rule: a method stops after the first size at which some attempt hits the cap, or when it runs out of budget (checked at the end of each size). Time = wall (`perf_counter`) inside the child, only around the method; CPU time is also published. The three methods and H3 run at the same time (4 compute processes on 16 threads): that adds noise and is declared.

**Fits** (on medians of sizes with all 3 attempts finished and verified, and median ≥ 10 ms):

| Method | Form | Prediction |
|---|---|---|
| trial division | log₂ t = a + b·bits (theory: b = 1/2, because ~√n divisors are tried) | b in [0.40; 0.60]; last complete size between 56 and 64 bits |
| ρ | log₂ t = a + b·bits (theory: b = 1/4, because ~√p steps are expected) | b in [0.20; 0.33]; last complete size between 100 and 124 bits. The steps and the variant with b fixed at 1/4 are also fitted |
| FLINT | ln t = a + c·√(ln n · ln ln n) (the L[1/2] form of the quadratic sieve), only with n ≥ 128 bits | c in [0.6; 1.4]; last complete size between 230 and 290 bits |
| Order | From 56 bits, at each size measured by several methods (median ≥ 1 ms): FLINT < ρ < trial division | 0 violations |

**Extrapolation (marked as such; it is not a measurement):** with each fit, t(1024) and t(2048) are computed in seconds and in years, for one war core. Assumptions: the same machine, the same implementation, the curve stays the same outside the measured range, no memory limit; for trial division and ρ it is ignored that arithmetic on larger numbers costs more (that makes the extrapolation **lower** than reality). The quadratic sieve is not the best known algorithm for those sizes: the L[1/3, (64/9)^(1/3)] scale of the number field sieve (GNFS) is added, separately and marked as a reference (not measured), anchored at RSA-250 (829 bits, ≈ 2700 core-years, according to Wikipedia, "RSA numbers"; the primary source could not be opened), without the o(1) term. Age of the universe: 1.38·10¹⁰ years (Planck 2018, according to Wikipedia).

| Prediction | Rule |
|---|---|
| At 2048 bits, the three measured methods (on one core) give more than the age of the universe; at 1024 bits, more than 10⁶ years | PASS if all 6 inequalities hold |

### H3 · Badly made locks open quickly

Five **2048-bit** locks (the size of RSA-2048), one of each kind:

| Lock | How it is made |
|---|---|
| CONTROL | p and q of 1024 bits at random |
| M1 | p = q (n = p²) |
| M2 | q = the next prime after p + 2⁵⁰⁰ (\|p − q\| ≈ 2⁵⁰⁰) |
| M3 | p − 1 = 2·(distinct primes < 2¹⁶), q at random; n of 2048 bits |
| M4 | a hidden 20-bit p; q of 2028 bits |

Attacks on each lock (each in its own process, with its own cap): **Fermat** (2²⁰ iterations, as TC009), **Pollard p − 1** (stage 1 only, B = 2²⁰, base 2, as TC009), **trial division** up to 2²⁴, **ρ** (cap 60 s) and **FLINT** (cap 120 s, 1 GB). "Opens" = returns a factor that passes verification. TC009's guard **G1** (\|p − q\| > 2^(nlen/2 − 100)) is also recorded.

Prediction (order of magnitude; "no" = does not open within its cap or budget):

| Lock | G1 | Fermat | p − 1 | trial division 2²⁴ | ρ 60 s | FLINT 120 s |
|---|---|---|---|---|---|---|
| CONTROL | passes | no | no | no | no | no |
| M1 p = q | rejects | **opens**, 10⁻⁶ to 10⁻² s (1 iteration) | no | no | no | **opens**, 10⁻² to 120 s (perfect power and primality proof of p; time without a firm prediction) |
| M2 close primes | rejects | **opens**, 10⁻⁶ to 10⁻² s | no | no | no | no |
| M3 smooth p − 1 | passes | no | **opens**, 0.1 to 30 s | no | no | no |
| M4 small prime | passes (G1's blind spot) | no | **opens**, 0.1 to 30 s (p − 1 < 2²⁰ is 2²⁰-smooth) | **opens**, 10⁻³ to 1 s | **opens**, 10⁻⁴ to 0.1 s | **no prediction** (ECM finds p quickly, but FLINT has to prove that q, of 2028 bits, is prime) |

Rule: each cell holds if opens/does not open matches and, when it opens, the time falls within the interval. The control has to stay closed in all 5 columns; if any attack opens it, H3 is invalid.

### H4 · The page's lock

`site/candados.html` **is not edited** (another agent is fixing it). How it is run without a browser:

1. `pagina.mjs` reads the page's two `<script>` blocks as they are and, to the station 6 one, adds **a single line** before `window.__listo = true;` that exposes its internal functions (`window.__exp = {…}`). The SHA-256 of the HTML, of each script and of the modified script are kept.
2. It runs them in `node:vm` with a minimal fake DOM (`getElementById`, `<select>`, `<tbody>`, buttons, queued `setTimeout`). `fetch` fails on purpose: `marcador.json` does not enter the calculations.
3. Each case runs in a new context with a `vm` time cap (5 s; 20 s for K8 and the `esPrimo` cases; 30 s for the spy). "Hangs" = it went past the cap.
4. "Interface": the `<select>` only accepts the values of its options (the 21 primes from 11 to 97), and a foreign one leaves it at «» like a browser. "Function": the value goes in raw, **something the interface does not allow**.
5. The primality oracle is FLINT (`oraculo_h4.py`), not the JavaScript.

Classes: `ok`, `rechaza con aviso` (rejects with a warning), `falso` (wrong result without a warning), `excepción` (crashes), `cuelga` (hangs), `abre bien` / `no abre` (spy: opens correctly / does not open), `inyección` (injection). The predictions for each case are written in `pagina.mjs`:

| Case | Input | Through the interface? | Prediction |
|---|---|---|---|
| K1 control | 61 and 53, «HOLA» | yes | ok |
| K2 | p = q = 61 | yes | rejects with a warning |
| K3 | p = 0 | no | exception (division by 0n when locking) |
| K4 | p = 1 | no | hangs (φ = 0: the loop that looks for e does not end) |
| K5 | p = −7 | no | false |
| K6 | p = 15, q = 21 (not primes) | no | false |
| K7 | p = 2, q = 3 (n = 6 < 26) | no | false |
| K8 | p and q primes of 1024 bits | no | ok |
| K9 to K12 | p = «abc», «», «7.5», «1e2» | no | exception (`BigInt` does not accept them; «» gives 0n) |
| T1 | empty message | yes | rejects with a warning |
| T2 | «ñandú 123 ¡hola!» | yes | ok (it keeps the letters A to Z) |
| T3 | 100,000 letters | yes | ok (cuts at 12) |
| T4 | `<img src=x onerror=alert(1)>` | yes | ok, no injection in the table |
| T5 | «ﬀ» | yes | ok |
| U1 | the 441 pairs of the `<select>` × the 26 letters | yes | ok: 420 pairs round-trip correctly, 21 (p = q) rejected. Also measured (no prediction): how many letters other than A stay the same when locked and how many are not reduced modulo n (mᵉ < n) |
| E1 to E4, E7 to E10 | `esPrimo` with 561, 101, 3215031751, 3825123056546413051, 2¹²⁷ − 1, 2⁵²¹ − 1, a 1024-bit prime and a 2048-bit semiprime | no | ok |
| E5, E6 | `esPrimo` with 318665857834031151167461 and 3317044064679887385961981 (TC010: they pass bases 2 to 37) | no | **false** (says prime) |
| E11 | `esPrimo(0)`, `(1)`, `(−5)` | no | ok |
| E12 | `esPrimo(7)` with a Number | no | exception |
| R | `raiz` of n from 40 to 2048 bits (`Math.sqrt` of a Number and correction by 1) | no | ok up to 140 bits; 150 and 160 without prediction; hangs from 170 to 1024 bits; exception at 2048 (Number = Infinity) |
| F1, F2 controls | the spy with the page's «cerca» (close) and «lejos» (far) locks | yes | opens correctly; does not open |
| F3 | n = 101 (prime) | no | false («los primos eran 1 y 101», "the primes were 1 and 101") |
| F4, F5 | n = 0, n = 1 | no | false |
| F6 | n = 10007² | no | opens correctly |
| F7 | n = −15 | no | false |
| F8 | 256-bit semiprime | no | hangs (in `raiz`) |
| F9 | 2048-bit semiprime | no | exception (in `raiz`) |

Overall H4 prediction: **with what the interface allows (K1, K2, T1 to T5, U1, F1, F2) it does not crash, does not hang and does not give false results**; with inputs outside the interface, it does, in the marked cases.

### Correctness controls

| Control | Prediction |
|---|---|
| C-CORRECCIÓN | 0 factorizations that do not verify (product and primality with FLINT and gmpy2); the generated primes pass FLINT's test |
| C-VER | the verifier accepts a good factor and rejects 5 false ones (f + 2, 1, n, a prime that does not divide, a composite that divides) |

The automatic verdicts are computed by `analizar.py` (`veredictos.json`); `RESULTADOS.md` copies and comments on them.

## Evidence it leaves

`evidence/TC024/`: `TC024.run.json` (receipt), `TC024.log.tsv` (sealed log), `entorno.txt`, `recursos.csv`, `h1.json`, `h2_<método>.tsv` and `.json` (raw data: n, p, q, status, times, steps, factor, verification), `h3.json`, `cver.json`, `h4_oraculo.json`, `h4.json`, `medianas.tsv`, `ajustes.json`, `veredictos.json`. Afterwards, on the MacBook: the chart (light and dark SVG) and the video (`evidence/TC024/video/`), with each figure taken from those files.

## What this does NOT show

- Nothing about the Riemann hypothesis. The security of RSA does not depend on RH, and this does not touch it either.
- That RSA-2048 is secure: the extrapolation is of **our** methods on **one** core; with the best known algorithm and many machines the number drops a lot (that is why the GNFS reference is included). It says nothing about quantum computers.
- That real key generators avoid M1 to M4: here they are made on purpose, with a test generator that is not a key generator.
- That FLINT is slow or fast in general: it is measured on a shared machine, with noise.
