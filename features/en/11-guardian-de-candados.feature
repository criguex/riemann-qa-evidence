# language: en
# Spanish original: features/11-guardian-de-candados.feature. Translated with AI assistance; if they differ, the Spanish original prevails.
# Pre-registration: prereg/TC025-guardian-de-candados.md (commit 5d3a1b8)
# Results: experiments/TC025/RESULTADOS.en.md
# Evidence: evidence/TC025/ (one run, code 0; 178 of 178 cells as predicted)
# Outside the external plan: it follows TC009 (G1, M5) and TC024-b (G1 lets M3 and M4 through). Only keys generated here; no real key.
# «Lock guard G3» is not G1 or G2 of verificar.py.

@HU-CANDADOS @TC025 @guerra
Feature: A guard that sees weak locks
  As whoever generates RSA keys for the repo's tests
  I want a guard that looks at the size of p and q, the smoothness of p − 1 and q − 1, |p − q| and gcd(p − 1, e)
  So that TC024's badly made locks do not pass, and so that I know where it does not see

  Background:
    Given guerra with WSL2 Ubuntu 24.04, Python 3.12.3, python-flint 0.9.0 (FLINT 3.6.0) and gmpy2 2.3.2
    And guard G3: G3a √2·2^1023 ≤ p, q ≤ 2^1024 − 1; G3b p − 1 and q − 1 are not 2²⁰-smooth; G3c |p − q| > 2⁹²⁴; G3d gcd(p − 1, e) = gcd(q − 1, e) = 1
    And G3a, G3c and G3d come from FIPS 186-5 (A.1.1 and A.1.3); G3b goes beyond FIPS

  @CA-TC025.1 @cumple
  Scenario Outline: G3 rejects TC024's badly made locks and accepts the control one
    Given TC024's lock "<lock>", regenerated with its seed and with e = 65537
    When I check it with G3
    Then G3 "<verdict>" and the parts that reject are "<parts>"
    And the evidence is in "evidence/TC025/g3.json"

    Examples:
      | lock                  | verdict  | parts                           |
      | CONTROL               | accepts  | none                            |
      | M1 · p = q            | rejects  | G3c                             |
      | M2 · \|p − q\| ≈ 2⁵⁰⁰   | rejects  | G3c                             |
      | M3 · smooth p − 1     | rejects  | G3a (p and q) and G3b (p)       |
      | M4 · 20-bit prime     | rejects  | G3a (p and q) and G3b (p)       |
    # Measured: all five as predicted; regenerated identical to evidence/TC024-b/h3.json. G1 let M3 and M4 through

  @CA-TC025.2 @cumple
  Scenario: G3 accepts 5000 well-generated keys and G3b gives no false alarms
    Given 5000 keys of 2048 bits with e = 65537, made with the steps of FIPS 186-5 A.1.3
    When I check them with G3
    Then G3 accepts all 5000
    And G3b rejects 0 of 10,000 primes, with a 95 % interval of [0; 0.074 %] per key
    But the generator already enforces G3a, G3c and G3d: what is measured is G3b; and the interval says how much could be seen with N = 5000
    # Measured: 5000 of 5000 accepted; G3b 0 of 5000 (95 % CI [0; 0.074 %]). 2²⁰-smooth part of p − 1: median 18.8 bits, maximum 108 bits

  @CA-TC025.3 @cumple
  Scenario: G3 costs milliseconds per key; asking Pollard the same question costs seconds
    When I measure the time of the whole of G3 on the 5000 keys and that of G3b′ (Pollard with the same bound) on 1000
    Then the median of G3 is between 0.5 and 20 ms
    And that of G3b′ between 0.5 and 5 s, with the same verdict as G3b
    But the machine is shared
    # Measured: G3 2.63 ms (p95 4.56 ms); G3b′ 1.06 s, 1000 of 1000 with the same verdict as G3b

  @CA-TC025.4 @cumple
  Scenario Outline: A smooth p − 1 with the right size is seen only by G3b
    Given the trap "<trap>": "<what it is>"
    When I check it with G3 and attack it with Pollard p − 1 (B = 2²⁰)
    Then G3 rejects only because of "<part>"
    And Pollard opens it in 0.1 to 60 s

    Examples:
      | trap   | what it is                                   | part    |
      | T0     | p − 1 2¹⁶-smooth, 1024-bit p ≥ √2·2^1023      | G3b (p) |
      | T0q    | the same on q                                | G3b (q) |
    # Measured: T0 rejected only by G3b (p), Pollard opens it in 2.40 s; T0q only by G3b (q), Pollard in 2.26 s

  @CA-TC025.5 @sobrevive
  Scenario: An almost smooth p − 1 gets past G3b (predicted blind spot)
    Given trap T1: p − 1 = 2·r·∏ primes < 2¹⁶, with r prime between 2²⁰ and 1.5·2²⁰
    When I check it with G3 and attack it with Pollard p − 1
    Then G3 accepts it
    And Pollard with B = 2²⁰ does not open it
    And Pollard with B = 2²¹ opens it in 0.1 to 120 s
    But that is the blind spot of any bound B: G3b only covers the attacker who uses that bound
    # Measured: r = 1,215,647 (2^20.21); G3 accepts (SURVIVED, predicted); Pollard B = 2²⁰ does not open (2.46 s); B = 2²¹ opens in 4.82 s

  @CA-TC025.6 @cumple
  Scenario Outline: A 1024-bit p that does not reach √2·2^1023 is caught by G3a
    Given the trap "<trap>": "<what it is>"
    When I check it with G3
    Then G3 "<verdict>"

    Examples:
      | trap   | what it is                                           | verdict                  |
      | T2a    | the largest prime less than √2·2^1023                | rejects (only G3a p)     |
      | T2b    | a random 1024-bit prime less than √2·2^1023          | rejects (only G3a p)     |
      | T2c    | the smallest prime greater than or equal to √2·2^1023 (control) | accepts       |
    # Measured: T2a (1074 below the bound) and T2b (1.371·2^1023) rejected only by G3a (p); T2c (36 above) accepted

  @CA-TC025.7 @cumple
  Scenario: With the bound in floating point, the guard rejects a good key at the boundary
    Given mutant MG-float: G3a with x ≥ math.sqrt(2) · 2.0**1023
    When I check T2a, T2b, T2c and the 5000 good keys
    Then it rejects T2a and T2b, and also T2c (false alarm: math.sqrt(2) rounds up)
    And it accepts the 5000 good keys
    # Measured: as predicted; the rounded bound ends up ≈ 2^969.8 above the true one

  @CA-TC025.8 @sobrevive
  Scenario: With e = 3, G3d catches gcd(p − 1, 3) = 3, but G3 does not look at the range of e
    Given trap T3 (e = 3, gcd(p − 1, 3) = 3) and control T3c (e = 3, gcd = 1)
    When I check them with G3
    Then G3 rejects T3 only because of G3d, and the key has no d (3 is not invertible modulo lcm(p − 1, q − 1))
    And G3 accepts T3c, although FIPS 186-5 asks for 2¹⁶ < e < 2²⁵⁶ (a gap in G3, predicted)
    # Measured: T3 rejected only by G3d (p) and without d; T3c accepted by G3 (SURVIVED, predicted); the informational check «e in range» rejects both

  @CA-TC025.9 @cumple
  Scenario: The guard's controls respond
    When I regenerate TC024's locks, test the primes with FLINT and compare G3b and G3c with another way of computing them
    Then the locks are identical to evidence/TC024-b/h3.json
    And all primes pass FLINT
    And the repeated gcd gives the same as dividing one prime at a time, and G3c the same as G1
    # Measured: C-REPRO 5 of 5; C-PRIMOS 26 of 26 (and 10,000 of 10,000 with BPSW); C-G3b 13 of 13 and 500 of 500; C-G3c 13 of 13 and 5000 of 5000
