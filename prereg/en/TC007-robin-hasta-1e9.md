Translation of [prereg/TC007-robin-hasta-1e9.md](../TC007-robin-hasta-1e9.md), registered on 2026-11-25. Translated with AI assistance after registration; the Spanish original is the registered document and prevails.

# TC-007 · Robin's inequality for 5041 ≤ n ≤ 10⁹ (numeric part)

Registered on 2026-11-25, before writing the Rust program and the comparison script, and before computing any value below.

AI use: this pre-registration, the predictions, the code and the analysis are done by an AI assistant (Claude, cloud session) at the request of Cristian Guerra. It corrects TC-007 of external plan v1.0 according to `plan-externo/v1.0/REVISION.md` (DEF-02, DEF-11).

## Scope and what is NOT claimed

- Robin (1984): RH is equivalent to σ(n) < e^γ·n·ln ln n for every n > 5040. **No finite test establishes it** (DEF-11). What is measured is "it holds on [5041, N] for the N tested": evidence, not proof. The formal part (RH ⇒ Robin, or σ(5040) = 19,344 in Lean) is BLOCKED here (DEF-02).
- What R0 did is not repeated: 5040 fails by 106.94 and the 27 failures ≤ 5040 match MathWorld (https://mathworld.wolfram.com/RobinsTheorem.html), measured in `experiments/R0/RESULTADOS.md`. Here the list of 27 is only used as a control of the program (C2).

## Fixed inputs

- Range: **N = 10⁹** (n = 1…N are sieved; the inequality is decided for n ≥ 5041). Reduction rule: if the smoke test at 10⁷ estimates more than 20 min for 10⁹, N goes down to 10⁸ and this is declared in RESULTADOS **before** the registered run.
- Rust 1.97.0 (rustc 2d8144b78 2026-07-07), standard library only. Segmented sieve of σ: segments of 2^17 integers, 2 threads; each segment factorizes with the primes ≤ √N and accumulates σ multiplicatively. Code: `experiments/TC007/robin/`.
- e^γ = 1.7810724179901979852… (Euler–Mascheroni constant, γ = 0.5772156649015328606…). In Rust: f64 literal `1.781072417990198`. In Python: `arb.const_euler().exp()` at 256 bits.
- Decision in f64 with registered relative margin **ε = 10⁻⁹**: let d = σ(n) − e^γ·n·ln ln n (in f64). It violates if d > ε·σ(n); it holds if d < −ε·σ(n); if |d| ≤ ε·σ(n) it stays "doubtful" and is re-decided with FLINT balls at 256 bits (e^γ and ln ln n). It is recorded that the f64 error (~10⁻¹⁵ relative) is several orders of magnitude smaller than ε.
- Python 3.13.18, python-flint 0.9.0, sympy 1.14.0 (`divisor_sigma`).
- Independent oracles: (a) `sympy.divisor_sigma(n)` for every n ≤ 10⁵ and for a sample of 10⁴ n from the range [5041, N], with `random.Random(20261125).sample(range(5041, N+1), 10000)`; (b) the global sum Σ_{n≤N} σ(n) = Σ_{k≤N} k·⌊N/k⌋, computed in Python with exact integers by blocks of constant ⌊N/k⌋ (it does not use a sieve).

## Seen before registering (declared)

- R0 measured the inequality with balls up to 100,000 (an observation not registered there: no n in 5041…100,000 violates it). Nothing is known about [100,001, N].
- By the assistant's hand calculation (without running anything): σ(10080) = 39,312 and σ(10080)/(10080·ln ln 10080) ≈ 1.7558, the largest of the highly composite n that I tried by hand in (5040, 60,000]. Origin of the idea: the assistant's memory; **unconfirmed**.

## Hypotheses

| | Registered prediction | Verdict rule |
|---|---|---|
| **H1** · Robin on the range | 0 violations in 5041 ≤ n ≤ N (decisive f64 plus balls for the doubtful ones) | PASS if 0 violations and 0 undetermined after the balls; if there are violations they are published (n, σ(n), d) |
| **H2** · the maximum | The maximum of σ(n)/(n·ln ln n) on [5041, N] is between 1.7550 and 1.7570 and is reached at n = 10080 | PASS if both; the n and the value are published with 15 digits |
| **H3** · sympy oracle | Rust's σ = `sympy.divisor_sigma` at every n ≤ 10⁵ and in the 10⁴ samples: 0 discrepancies | PASS if 0 |
| **H4** · global sum | Rust's Σσ(n) over [1, N] = Python's exact sum | PASS if equal |

## Controls (if one does not respond, the part it controls is INVALID)

- **C1 · ball path exercised.** With N = 10⁸ and ε = 0.02 (instead of 10⁻⁹) there must be at least one doubtful case (n ≈ 10080, 55440 and others are expected); the balls must decide all of them "holds", and the final result (0 violations, same maximum and same n) must match that of ε = 10⁻⁹. If there are no doubtful cases, the ball path was not exercised and the "doubtful" part is INVALID.
- **C2 · the comparator detects real failures.** With N = 10⁵ and the check starting at n = 2, the set of violations must be **exactly** MathWorld's 27 (2, 3, 4, 5, 6, 8, 9, 10, 12, 16, 18, 20, 24, 30, 36, 48, 60, 72, 84, 120, 180, 240, 360, 720, 840, 2520, 5040) and no more. Otherwise the comparator (or σ) is wrong and H1 is INVALID.

## Mutants (WAR). They run with N = 10⁷, a sample of 10⁴ from [5041, 10⁷] with the same seed, and the same script

| Mutant | What is broken | Prediction | Guard that catches it |
|---|---|---|---|
| M1 | e^γ changed to 1.70 | KILLED | H1 (violations appear, e.g. n = 10080 with ratio ≈ 1.7558 > 1.70) and H2 |
| M2 | σ without n: sum of proper divisors | KILLED | H3 (sympy at n ≤ 10⁵) and H4; H1 does **not** see it (fewer violations, not more) |
| M3 | off-by-one at the segment boundary: σ(n) − 1 for the first integer of each segment except the first | KILLED **only** by H4 (global sum); H3 SURVIVED on the sample (the probability of hitting a boundary with 10⁴ samples in 10⁷ is ~1 %, and ≤ 10⁵ fits in the first segment) | H4 |
| M4 | the factor of the remaining large prime (rem > 1) is omitted | KILLED | H3 and H4 |

KILLED = some guard (H1–H4, C1, C2) fails. Survivors are published as is and classified: real bug or blind spot.

## What is done with the result

- Everything is published as is, including the failed predictions. ε, N, seed and ranges are not changed after seeing data.
- If a control does not respond, that part is INVALID and is repeated with a new pre-registration.
- This test says nothing about the truth of RH.

## Evidence kept

`evidence/TC007/`: receipts of each run (main, C1, C2, mutants) with hashes of code and outputs, `tc007.json` with the maximum, its n, counts, doubtful cases and verdicts.
