Translation of [prereg/TC010-miller-rabin-y-cota-de-bach.md](../TC010-miller-rabin-y-cota-de-bach.md), registered on 2026-11-25. Translated with AI assistance after registration; the Spanish original is the registered document and prevails.

# TC010 · Miller–Rabin, the least witness and Bach's bound

Registered on 2026-11-25, before writing the script and before computing what is registered here. It is TC-010 of the external plan with the correction of DEF-14 of [REVISION.md](../../plan-externo/v1.0/REVISION.md): no "GRH violation is injected" (that cannot be done in the integers); the witness set and the algorithm are mutated. Done by an AI assistant (Claude) at the request of Cristian Guerra.

**Golden rule.** None of this proves or claims anything about the Riemann hypothesis (RH) or the generalized Riemann hypothesis (GRH). Bach's bound is a theorem **conditional on GRH**; here only a finite range of integers is checked.

## Fixed inputs

- Rust: rustc 1.97.0 and cargo 1.97.0 (Linux x86_64), standard library only, `release` profile (`opt-level = 3`), 2 threads, `nice -n 10`. Code in `experiments/TC010/rust/`.
- Python 3.13.18 with `/home/user/venv-rh/bin/python -I`; gmpy2 2.2.1 (`is_strong_prp`, `powmod`), python-flint 0.9.0 (FLINT 3.6.0: rigorous `fmpz.is_prime`, `fmpz.factor`), numpy 2.5.5, sympy 1.14.0.
- **Range of the exhaustive sweep:** every odd n with 3 ≤ n < 2³² = 4,294,967,296 (in `u64` the products of two residues < 2³² do not overflow). Fixed after an UNREGISTERED smoke test: the same program goes through 10⁸ in ≈ 3.3 s with 2 threads, so 2³² costs on the order of 2.5 minutes.
- **Range of the cross-check in Python:** odd n with 3 ≤ n < 10⁷.
- Known strong pseudoprimes (values **from the orchestrator's memory**, unconfirmed; the test checks the property, not the origin): 2047; 3215031751; 3825123056546413051; 318665857834031151167461; 3317044064679887385961981. Citable source: OEIS A014233 (smallest strong pseudoprime to the first prime bases) https://oeis.org/A014233; Wikipedia "Miller–Rabin primality test". **Unconfirmed in this session**: oeis.org, wikipedia and ams.org give HTTP 403 from the container's proxy.
- Bach's bound: E. Bach, "Explicit bounds for primality testing and related problems", Math. Comp. 55 (1990), 355–380, https://www.ams.org/journals/mcom/1990-55-191/S0025-5718-1990-1023756-8: under GRH, every odd composite n has a strong witness a ≤ 2 ln² n. The exact text is **unconfirmed** (the form "2 ln² n" comes from REVISION.md, DEF-14).

## Definitions

- **Strong witness** for an odd composite n: base a, 2 ≤ a ≤ n − 1, such that n − 1 = 2^s·d (d odd), a^d ≢ 1 and a^(d·2^r) ≢ −1 (mod n) for every 0 ≤ r < s. n is said to be a *strong pseudoprime* to base a if a is not a witness.
- **Least witness** w(n) = smallest a ≥ 2 that is a witness. For an odd composite n it always exists.
- The odd composites of the sweep are determined with a segmented sieve of Eratosthenes with primes up to ⌊√limit⌋ + 2 (not with Miller–Rabin).

## Hypotheses

- **H1 (Bach, finite range).** For every odd composite n < 2³²: w(n) ≤ 2 ln² n (ln in 64-bit floating point; the ratio w/(2 ln² n) is far from 1, except for small n, so rounding decides nothing). **Prediction: 0 violations.** The maximum of w and the first n where it occurs are reported, and the maximum of the ratio w(n)/(2 ln² n) and where.
- **H2 (maximum, from memory; unconfirmed).** The maximum of w(n) in the range is 11, and the first n where it occurs is 3215031751 (smallest strong pseudoprime to bases 2, 3, 5 and 7, which falls at 11). The maximum of the ratio w/(2 ln² n) is 0.207134 at n = 9 (a = 2): 2/(2 ln² 9) (hand calculation).
- **H3 (prime count, sieve control).** The number of odd primes n with 3 ≤ n < 2³² is 203,280,220 (π(2³²) = 203,280,221, from memory, **unconfirmed**). For the range 3 ≤ n < 10⁷: 664,578 (π(10⁷) = 664,579; also compared with `sympy.primepi`).
- **H4 (cross-check with another implementation).** For 3 ≤ n < 10⁷, an independent implementation in Python (numpy sieve, `gmpy2.is_strong_prp` base by base) and the Rust one (run with limit 10⁷) give: the same number of odd primes and odd composites, the same histogram of w and the same list of pairs (n, w) with w ≥ 3. **Prediction: 0 differences.**
- **H5 (known strong pseudoprimes).** For each of the five numbers: it is composite (`fmpz.is_prime` = False and a full FLINT factorization whose product gives n), and it is a strong pseudoprime to the first k prime bases, with minimum k (from memory, unconfirmed): 2047 (k ≥ 1), 3215031751 (k ≥ 4), 3825123056546413051 (k ≥ 9), 318665857834031151167461 (k ≥ 12), 3317044064679887385961981 (k ≥ 13). The exact maximum k of each, the least witness and whether w ≤ 2 ln² n are reported. **Prediction:** the five k bounds hold and all five times w ≤ 2 ln² n. Factorizations predicted from memory: 2047 = 23·89; 3215031751 = 151·751·28351; 3825123056546413051 = 149491·747451·34233211; for the other two the factorization is not predicted.

## Controls (if they do not respond, that part is INVALID)

- **C1 (the H4 comparator wakes up).** A copy of the Rust list with one pair (n, w) altered (index chosen with seed 20261125 over the list of n < 10⁷) must produce exactly 1 difference, at that n.
- **C2 (the bound check wakes up).** The same check as H1 with the bound 0.05·ln² n (instead of 2·ln² n) must give violations (the first at n = 9: w = 2 > 0.05·ln² 9 = 0.24).
- **C3 (the oracle responds).** On every odd n with 3 ≤ n < 10⁵ the oracle (sieve) and `fmpz.is_prime` agree 100 %; on the five pseudoprimes `fmpz.is_prime` gives False.
- **C4 (the Rust sieve and numpy count the same).** It is H3 for 10⁷ and H4.

## Mutants of the Miller–Rabin implementation (in Python, our own function with `pow`)

Mutated classifier c(n) ∈ {prime, composite}. **Oracle:** `fmpz.is_prime(n)` (rigorous) for the five pseudoprimes, and the sieve for every odd n < 10⁵. A mutant dies if the oracle and c(n) differ at some n of the test set. The test set is: every odd n with 3 ≤ n < 10⁵ ∪ the five pseudoprimes.

| Mutant | What it is | Prediction | What catches it |
|---|---|---|---|
| REF | Miller–Rabin with all integer bases 2 ≤ a ≤ ⌊2 ln² n⌋ (capped at n − 1) | **PASS**: 0 errors on the whole set | oracle (catches nothing) |
| MA | base 2 only | **KILLED**; first failure at n = 2047 | oracle, odd n < 10⁵ (also 2047) |
| MB | only the first 12 prime bases (2…37) | **KILLED** by 318665857834031151167461 (and by 3317044064679887385961981); 0 errors at n < 10⁵ | oracle, only with the large pseudoprimes |
| MC | only the first 13 prime bases (2…41) | **KILLED** by 3317044064679887385961981; 0 errors at n < 10⁵ | oracle, only with the 13-base pseudoprime |
| MD | only the first 4 prime bases (2, 3, 5, 7) | **KILLED** by 3215031751; 0 errors at n < 10⁵ | oracle |
| ME | Fermat base 2 (a^(n−1) ≡ 1) instead of the strong test | **KILLED**; first failure at n = 341 | oracle, n < 10⁵ |
| MF | without the repeated-squaring loop (only checks a^d ≡ ±1) | **KILLED**; first failure at n = 5 (if a = 2 and n = 5: d = 1, 2 ≢ ±1) or the smallest n with s ≥ 2 | oracle, n < 10⁵ (primes classified as composite) |
| MG | integer bases 2 ≤ a ≤ ⌊ln² n⌋ (without the factor 2 of the bound) | **SURVIVED**: no pseudoprime in the set needs half the bound (the bound is loose). Classified "equivalent on the test set": the full bound is not exhausted | none |
| MH | integer bases 2 ≤ a ≤ ⌊ln n⌋ | no firm prediction (there is a large jump between ln n and 2 ln² n); whatever comes out is published | oracle |
| MI | first 14 prime bases (2…43) | no firm prediction (the 13-base pseudoprime may or may not be one for 43); published | oracle |

"KILLED" = the oracle catches the wrong classification. "SURVIVED" = no element of the test set distinguishes the mutant from REF; if a mutant survives that should have died, it is classified as a real bug of the test set or a blind spot.

## What is done with the result

- It is published as is with n, w and the difference. The bound (2 ln² n), the range (2³², 10⁷) and the thresholds are not changed after seeing data.
- If a control does not respond, that part is INVALID and is repeated with a new pre-registration that declares what was already seen.
- If H1 fails (some n with w > 2 ln² n), it is published with n and w. It does not refute GRH (the bound is conditional and holds for every n; here there is a finite range): it would expose an error in the program or in the reading of the bound; the program would be investigated first.
- This test only says how Miller–Rabin witnesses behave on a range of integers and how an oracle catches the mutants. It says nothing about the truth of RH or GRH. It is not an independent reproduction: gmpy2 and FLINT are both tool and guard.

## Evidence kept

`evidence/TC010/`: for each run (`TC010-a` sweep up to 2³², `TC010-a7` sweep up to 10⁷, `TC010-b` cross-check and controls, `TC010-c` pseudoprimes and mutants) the receipt from `tools/evidencia.py` (`.run.json`), `.out`, `.err`, the results JSON and the list `(n, w ≥ 3)` of each Rust sweep (≈ 10⁴ lines, well below 5 MB). The Rust binary is hashed as an input.

## Seen before registering

- Smoke test of the Rust program (not kept) with limit 10⁸: 5,761,454 odd primes and 44,238,545 odd composites; histogram of w: 2 → 44,238,057, 3 → 467, 5 → 20, 7 → 1; maximum 7, first n = 25,326,001; 0 violations of Bach's bound; maximum ratio 0.207134 at n = 9. It took 3.3 s. The smoke-test code is the same that will be committed after this pre-registration.
- The list of values from the orchestrator's memory and my memory of OEIS A014233 (2047, 1373653, 25326001, 3215031751, …). Unconfirmed.
- Nothing registered in H1 for 2³², nor H5, nor the mutants, has been computed.
