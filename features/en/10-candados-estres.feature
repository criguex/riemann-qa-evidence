# language: en
# Spanish original: features/10-candados-estres.feature. Translated with AI assistance; if they differ, the Spanish original prevails.
# Pre-registration: prereg/TC024-estres-de-candados.md (commit 64459fd); prereg/TC024-b-repeticion-h3-y-h4.md (commit b88e698, written after seeing TC024); prereg/TC024-c-raiz-sin-redondeo.md (commit dd8ac36, written after seeing TC024-b); prereg/TC024-d-candado-corregido.md (commit 2a273bc, with the fixed page, after two smoke runs)
# Results: experiments/TC024/RESULTADOS.en.md
# Evidence: evidence/TC024/ (H1, H2, C-VER; run with code 1), evidence/TC024-b/ (H3), evidence/TC024-c/ (H4 and final verdicts), evidence/TC024-d/ (H4 against the fixed page)
# FINDINGS.md (F17, F18): TC024 crashed in H3 and in H4 because of two errors of mine; TC024-b and TC024-c repeated them with one-line copies.
# Outside the external plan: it tests station 6 of the site (site/candados.html). Only semiprimes generated here; no real key.

@HU-CANDADOS @TC024 @guerra
Feature: An RSA lock does not open without knowing p and q, and a badly made one does
  As a visitor to station 6 who wants to know why the lock holds
  I want to measure how much it costs to multiply, how much it costs to un-multiply and which badly made locks open
  So that what the page says comes from measured data and not from memory

  Background:
    Given guerra with WSL2 Ubuntu 24.04, Python 3.12.3, python-flint 0.9.0 (FLINT 3.6.0) and gmpy2 2.3.2
    And a SHAKE-256 generator with a fixed seed, which is not a real key generator
    And each factor found is checked by multiplying back and with FLINT's primality test

  @CA-TC024.1 @cumple
  Scenario: Multiplying two primes takes less than a millisecond
    When I multiply p × q with p and q of 16 to 2048 bits, with Python int and with gmpy2
    Then the median of each case is less than 1 ms
    And the same stopwatch sees more than 1 ms for trial division on a 40-bit semiprime
    But this says nothing about what it costs to go back
    # Measured: maximum 3.69 µs (p and q of 2048 bits); with 1024 bits, 1.03 µs (int) and 0.185 µs (gmpy2). Control: 20.7 ms

  @CA-TC024.2 @cumple
  Scenario Outline: Un-multiplying grows as each method's theory says
    Given balanced semiprimes from 20 bits up, 3 per size
    When I factor them with "<method>" until an attempt exceeds "<cap>"
    Then the fit "<form>" gives "<prediction>"
    And the raw data are in "evidence/TC024/h2_<file>.tsv"
    But the machine is shared and the three methods run at the same time

    Examples:
      | method                    | cap   | form                            | prediction                                  | file      |
      | trial division            | 60 s  | log₂ t = a + b·bits             | b between 0.40 and 0.60; last size 56 to 64  | tentativa |
      | Pollard ρ (Brent)         | 120 s | log₂ t = a + b·bits             | b between 0.20 and 0.33; last size 100 to 124 | rho      |
      | FLINT fmpz.factor (sieve) | 300 s | ln t = a + c·√(ln n · ln ln n)   | c between 0.6 and 1.4; last size 230 to 290  | flint     |
    # Measured: trial division b = 0.499, last 60 bits (24.0 s); ρ b = 0.248, last 108 bits (44.9 s); FLINT c = 0.843, last 250 bits (141 s)

  @CA-TC024.3 @cumple
  Scenario: From 56 bits, the library beats ρ and ρ beats trial division
    When I compare the medians of each size measured by several methods
    Then FLINT is faster than ρ and ρ is faster than trial division
    # Measured: 0 violations (evidence/TC024-c/veredictos.json)

  @CA-TC024.4 @cumple
  Scenario: Extrapolated to 2048 bits, no measured method finishes before the age of the universe
    Given each method's fit
    When I extrapolate it to 1024 and 2048 bits on one core of guerra
    Then at 2048 bits all three give more than 1.38·10¹⁰ years
    And at 1024 bits all three give more than 10⁶ years
    But it is an EXTRAPOLATION, not a measurement; the general number field sieve (GNFS) and many machines bring the number down a lot
    # Extrapolated to 2048 bits: trial division ~10^293 years, ρ ~10^139, FLINT ~10^21 (10^11 times the age of the universe). At 1024 bits FLINT gives ~5·10^8 years
    # GNFS reference (not measured): ~6.3·10^14 core-years for 2048 bits; with a million cores, ~6.3·10^8 years

  @CA-TC024.5 @cumple
  Scenario Outline: The badly made 2048-bit locks open in one go
    Given the 2048-bit lock "<lock>"
    When I attack it with Fermat, Pollard p − 1, trial division up to 2²⁴, ρ and FLINT, each with its cap
    Then it is opened by "<prediction>"
    And the evidence is in "evidence/TC024-b/h3.json"

    Examples:
      | lock                       | prediction                                                    |
      | M1 · p = q                 | Fermat in 1 iteration; FLINT in less than 120 s               |
      | M2 · \|p − q\| ≈ 2⁵⁰⁰        | Fermat in 1 iteration                                         |
      | M3 · smooth p − 1          | Pollard p − 1 in 0.1 to 30 s                                   |
      | M4 · 20-bit prime          | p − 1, trial division and ρ; FLINT without a prediction       |
    # Measured: M1 Fermat 128 µs and FLINT 2.32 s; M2 Fermat 197 µs; M3 p − 1 4.43 s; M4 ρ 3.34 ms, trial division 189 ms, p − 1 3.33 s and FLINT 39.9 s
    # 29 of 29 cells with a prediction as predicted (TC024-b; the TC024 run crashed at M4 · ρ, FINDINGS F17)

  @CA-TC024.6 @cumple
  Scenario: A well-made lock of the same size does not open
    Given a 2048-bit lock with random 1024-bit p and q
    When I attack it with the same five attacks and the same caps
    Then none opens it
    But not opening it within a cap does not prove it cannot be opened
    # Measured: Fermat, p − 1 and trial division ended without a factor; ρ (60 s) and FLINT (120 s) hit the cap

  @CA-TC024.7 @sobrevive
  Scenario: TC009's guard G1 has a blind spot with the small prime
    When I check the five locks with G1 (|p − q| > 2^(nlen/2 − 100))
    Then it rejects M1 and M2 and lets M3, M4 and the control through
    But M3 and M4 survive G1 (predicted): G1 only looks at |p − q|; a size check on each prime would catch M4
    # Measured: 5 of 5 as predicted

  @CA-TC024.8 @cumple
  Scenario: The page's lock does not fail with what the interface allows
    Given the JavaScript of "site/candados.html" run in Node with a fake DOM
    When I test the 441 pairs from the <select> elements, empty and long messages, messages with ñ and with HTML, and the spy with its two locks
    Then it does not crash, does not hang and does not give a false result
    And the evidence is in "evidence/TC024-c/h4.json"
    # Measured: 420 pairs with correct round trips and 21 rejected (p = q); no HTML injection; the spy opens «cerca» in 1 step and not «lejos»
    # Without a prediction: in 2,314 of 10,920 locked letters mᵉ < n (they open with an integer root, without the key), in 404 of the 420 pairs

  @CA-TC024.9 @falla
  Scenario Outline: With inputs the interface does not allow, the page's functions fail
    When I call "<function>" with "<input>"
    Then "<prediction>"
    But the interface does not let you type that input: it is a latent failure, not one the visitor sees

    Examples:
      | function | input                                        | prediction                         |
      | armar    | p = 0                                        | crashes (division by zero)         |
      | armar    | p = 1                                        | hangs                              |
      | armar    | p = 15, q = 21 or p = 2, q = 3 or p = −7     | gives a different message without warning |
      | armar    | «abc», «», «7.5», «1e2»                       | crashes                            |
      | esPrimo  | 318665857834031151167461 and 3317044064679887385961981 | says «prime» and they are composite |
      | raiz     | n of 170 to 1024 bits                        | hangs                              |
      | raiz     | n of 2048 bits                               | crashes                            |
      | fermat   | n prime, 0, 1 or −15                         | says it opened with false «primes» |
    # Measured (TC024-c): the 27 inputs behave as predicted; they are latent failures of the page, reported in FINDINGS.md
    # The @falla tag is about the page, not the prediction: the prediction held
    # Fixed later in the page (branch sitio-mejoras): see @CA-TC024.11

  @CA-TC024.10 @cumple
  Scenario: Each factorization is verified and the verifier sees the false factors
    When I multiply back each factor found and test its primality with FLINT and gmpy2
    Then there is no discrepancy
    And the verifier rejects f + 2, 1, n, a prime that does not divide and a composite that divides
    # Measured: 267 factorizations verified, 0 discrepancies; C-VER 6 of 6

  @CA-TC024.11 @TC024-d @cumple
  Scenario Outline: With the fixed page, the same inputs are rejected with a clear warning
    Given the fixed JavaScript of "site/candados.html" run in Node with the same fake DOM
    When I call "<function>" with "<input>"
    Then "<result>"
    But the interface stays the same: on the 441 pairs from the <select> elements it gives the same as the old page

    Examples:
      | function | input                                                 | result                                              |
      | armar    | p = 0, 1, −7, 15 and 21, 2 and 3, «abc», «», «7.5», «1e2» | rejects with a warning («p = 15 no es primo: 15 = 3 × 5.») |
      | esPrimo  | 318665857834031151167461                              | says composite, like FLINT                          |
      | esPrimo  | 3317044064679887385961981, 2^127 − 1, 1024 bits       | «Este número es muy grande para esta página»        |
      | raiz     | n of 40 to 82 bits and 2,004 squares k², k² ± 1       | exact                                               |
      | raiz     | n of 100, 160, 1024 and 2048 bits                     | «muy grande para esta página»                       |
      | fermat   | n prime, 0, 1, −15, 4, 45, 256 and 2048 bits          | rejects with a warning; does not say «¡Abierto!»    |
    # Measured (evidence/TC024-d/h4.json): 69 of 69 cases with a prediction as predicted, 1 without a prediction; 0 hangs, 0 exceptions, 0 false
    # U2: 1,323 of 1,323 runs equal to the old page (with p = q, the new one also clears the old calculations: 63 of 63)

  @CA-TC024.12 @TC024-d @cumple
  Scenario: The page explains why some letters open without the key
    Given a lock on the page with n and e
    When a letter satisfies that its number raised to e is less than n
    Then the page names it and shows the example with numbers it computes itself
    And it says that this is why real locks add padding to the message
    # Measured: with 61 and 53, «2 × 2 × 2 × 2 × 2 × 2 × 2 = 128… ¡la B, sin la llave!» and «letras: B, C»
    # In the 420 pairs, the page's list equals the oracle's: 1,894 letters; 404 pairs with an example and 16 with «ninguna letra»
