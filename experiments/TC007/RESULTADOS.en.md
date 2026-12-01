Spanish original: [RESULTADOS.md](RESULTADOS.md). Translated with AI assistance; if they differ, the Spanish original prevails.

# TC-007 · Robin's inequality up to 10⁹ · Results

Pre-registration: [prereg/TC007-robin-hasta-1e9.md](../../prereg/TC007-robin-hasta-1e9.md), commit `7ce2e98`, made before writing the code.
Code committed before running: `b2df5f4`. Run on 2026-11-25 by an AI assistant (Claude) at Cristian Guerra's request, with `tools/evidencia.py` (receipts in `evidence/TC007/`, all with `cambios_sin_commit: false`).
Environment: Linux x86_64 container (kernel 6.18.44), Xeon 2.30 GHz, 2 threads, `nice -n 10`; rustc 1.97.0, Python 3.13.18, python-flint 0.9.0, sympy 1.14.0.

Robin for all n > 5040 is equivalent to RH (Robin, 1984): a check up to N does **not** establish it (DEF-11). The formal part is BLOCKED (DEF-02). R0 already measured that 5040 fails by 106.94 and that the 27 failures ≤ 5040 match MathWorld; here that is only cited (and the list is used as control C2).

## Declarations

- **Unregistered smoke tests:** the full program and script with N = 10⁷ (hypotheses and the four mutants) and control C1 with N = 10⁸, before the registered run. In them I saw that the maximum was n = 10080 with 1.7558…: **H2 is not a blind prediction** (it was already written in the pre-registration from a hand calculation, but the smoke run showed it before the registered one). Nothing was changed afterwards.
- N = 10⁹ as registered (no reduction needed: 41.9 s in total). With that time, 10¹⁰ would fit (I estimate ~10 min, with 64-bit remainders); **it was not done** and remains pending if wanted.
- In the main run the margin ε = 10⁻⁹ left **no doubtful case**: the ball path was not exercised there; it is exercised in C1 (N = 10⁸, ε = 0.02). The closest approach to the bound in [5041, 10⁹] is the maximum of the ratio, 1.7558 against e^γ = 1.7811 (1.4 % relative slack): much larger than ε.
- The main run's checks use the same Rust program that computes σ; the independent cross-check of σ is sympy (110,000 values) and the exact global sum (H4).

## Hypotheses

| | Registered prediction | Observed | Verdict |
|---|---|---|---|
| H1 · Robin on [5041, 10⁹] | 0 violations | 0 violations in f64, 0 doubtful, 0 undetermined | **PASS** |
| H2 · maximum | between 1.7550 and 1.7570, at n = 10080 | max σ(n)/(n·ln ln n) = 1.7558143389252967 (f64) at n = 10080 | **PASS** (with the caveat in the declaration) |
| H3 · sympy oracle | 0 discrepancies | 110,000 n compared (all ≤ 10⁵ and 10,000 from the sample with seed 20261125), 0 discrepancies | **PASS** |
| H4 · global sum | Σσ(n), n ≤ 10⁹ = exact formula | 822467034112360628 in both | **PASS** |

Files: `evidence/TC007/tc007.json` (and `tc007.json.rust.json` with the program's raw output).

## Controls

| Control | Prediction | Observed | Responds |
|---|---|---|---|
| C1 · ball path | with ε = 0.02 and N = 10⁸, ≥ 1 doubtful, all «satisfies» with balls; 0 violations; same maximum and n as with ε = 10⁻⁹ | 2 doubtful (n = 10080 and 55440), both «satisfies»; 0 violations; max 1.7558143389252967 at n = 10080 in both | yes |
| C2 · 27 failures | N = 10⁵ from n = 2: exactly MathWorld's 27 | 27 found; 0 missing, 0 extra | yes |

## WAR mutants (N = 10⁷, sample of 10⁴ from [5041, 10⁷])

| Mutant | Prediction | Observed | Guards that failed | Verdict |
|---|---|---|---|---|
| M1 · e^γ = 1.70 | KILLED by H1 and H2 | 29 violations (first n = 7560); H2 stays PASS (the maximum of the ratio does not depend on the constant) | H1, C2 | **KILLED** (H2 did not fail: an error in my prediction; C2 did) |
| M2 · σ without n | KILLED by H3 and H4; H1 does not see it | H1 PASS; H2, H3, H4 and C2 fail | H2, H3, H4, C2 | **KILLED**, as predicted (H1 did not see it; H2 and C2 extra) |
| M3 · σ − 1 at the first integer of each segment (76 segments) | KILLED only by H4; H3 survives | only H4 fails (sum 82,246,711,794,720 against 82,246,711,794,796: difference 76) | H4 | **KILLED** only by the global sum; the sample oracle **did not see it** (blind spot, as predicted) |
| M4 · without the large-prime factor | KILLED by H3 and H4 | H3 and H4 fail | H3, H4 | **KILLED**, as predicted |

WAR score: 4 of 4 killed, 0 survivors. M3 shows that the sympy sample (10⁴ values) does not catch an error at segment edges; only the exact global sum catches it.

## Unpredicted observations (without interpretation)

- M1: my prediction that H2 would also fail was wrong: the constant does not enter the ratio. H1 and C2 catch it.
- With ε = 0.02 there are only two doubtful n up to 10⁸ (10080 and 55440): the ratio approaches e^γ very slowly.
- An error in a single element per segment (M3) changes the global sum by the number of segments: it is a cheap and strong guard.

## What this shows and what it does NOT show

- **Shows:** on 5041 ≤ n ≤ 10⁹ there are no violations of σ(n) < e^γ·n·ln ln n; the maximum of the ratio is 1.7558 at n = 10080. The σ program agrees with sympy and with an exact sum, and the mutants are detected.
- **Does NOT show:** anything about the truth of the Riemann hypothesis: Robin for all n > 5040 is equivalent to RH and a finite check does not establish it. It is not an independent reproduction (a single program and a single machine; sympy and the exact sum are the cross-checks).
