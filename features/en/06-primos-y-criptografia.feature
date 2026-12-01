# language: en
# Spanish original: features/06-primos-y-criptografia.feature. Translated with AI assistance; if they differ, the Spanish original prevails.
# Requirement: REQ-RH-004 · Cryptographic simulation and prime gaps (TRAZABILIDAD.md). Plan cases: TC-009 and TC-010
# Pre-registration: prereg/TC009-densidad-primos-y-monitores.md (commit 4a82802); prereg/TC009-d2-modelo-sin-rejilla-chica.md (commit 0e96c55, written after seeing TC009-d); prereg/TC010-miller-rabin-y-cota-de-bach.md (commit 8509223)
# Results: experiments/TC009/RESULTADOS.en.md, experiments/TC010/RESULTADOS.en.md
# Evidence: evidence/TC009/, evidence/TC010/
# FINDINGS.md (F2): the d2 repeat was added to the same script that a, b, c and d had already used. Since G1 it gives a warning, because git has the version that each receipt ran.
# The sources that came from memory were confirmed later: see features/en/09-fuentes.feature (F1 and F2).

@HU-04 @REQ-RH-004
Feature: RSA-sized primes behave as the theory says and the monitors see the traps
  As a reviewer of the cryptographic part of the plan
  I want to measure the real density of large primes, test monitors and guards with broken generators and check Bach's bound on a finite range
  So that I can separate what was measured from what is a model, knowing that RSA's security does not depend on the hypothesis

  Background:
    Given a Linux x86_64 container with Python 3.13.18, gmpy2 2.2.1 and python-flint 0.9.0 (FLINT 3.6.0)
    And a SHAKE-256 generator with a fixed seed, which is not a real key generator

  @CA-04.1 @TC009 @cumple
  Scenario Outline: The density of 1024- and 2048-bit primes is within 3σ
    When I check "<hypothesis>"
    Then I observe "<observed>"
    And the evidence is in "evidence/TC009/TC009-a.json"
    But it is a single sample, not repeated; the 1024-bit one ended up at +2.1σ

    Examples:
      | hypothesis                                    | observed                                         |
      | H1 · 1024 bits with \|z\| < 3                   | 317 primes; expected 281.90; z = +2.09           |
      | H2 · 2048 bits with \|z\| < 3                   | 74 primes; expected 70.46; z = +0.42             |
      | H3 · BPSW = FLINT and 25-round Miller-Rabin    | 0 discrepancies and 0 failures in 150,000 candidates |
      | H4 · no duplicates                             | 0 in both                                        |

  @CA-04.2 @TC009 @cumple
  Scenario Outline: The proportion monitor sees generators with gross bias
    Given the generator "<generator>"
    When I run the CRYPTO_PRIME_BIAS_ALERT monitor with threshold |z| > 3
    Then I observe "<observed>"
    And the evidence is in "evidence/TC009/TC009-b.json"
    But in M3 the z alert was not guaranteed; what kills it is the duplicate detector

    Examples:
      | generator                       | observed                                                   |
      | C-b1 · baseline                 | z = +1.82; 0 duplicates; no alert                          |
      | M1 · multiples of 3             | 0 primes; z = −7.52; alert: KILLED                         |
      | M3 · 500 distinct × 40          | 19,500 duplicates: alert; z = +19.15: KILLED               |

  @CA-04.3 @TC009 @cumple
  Scenario Outline: With a sieved generator, the naive monitor gives a false alarm, as predicted
    Given a generator sieved up to B = 1000
    When it is watched by "<monitor>"
    Then I observe "<observed>"
    And the evidence is in "evidence/TC009/TC009-b.json"
    But without knowing the generator's sieve bound, the proportion monitor is useless for real generators

    Examples:
      | monitor                                         | observed                                |
      | the naive monitor (B = 1)                        | z = +38.49; alert (false alarm)         |
      | the adjusted monitor (B = 1000)                  | z = −0.17; no alert                     |
      | the adjusted monitor on the unsieved baseline    | z = −15.04; alert                       |

  @CA-04.4 @TC009 @cumple
  Scenario Outline: The weak-key controls respond
    Given the control "<control>"
    When I run it
    Then I observe "<observed>"
    And the evidence is in "evidence/TC009/TC009-c.json"
    But G1 and G2 are minimal guards, not a FIPS validation

    Examples:
      | control                                    | observed                                        |
      | C-c1 · random keys pass G1                  | 158 of 158                                      |
      | C-c2 · Fermat with 10007·10009             | recovers (10007, 10009) at iteration 1          |
      | C-c3 · Pollard with 2311·1019 and B = 11    | 2311; with 1019·1031 it gives 1                 |
      | C-c4 · 20 random keys                      | Fermat 0 of 20; Pollard 0 of 20                 |

  @CA-04.5 @TC009 @cumple
  Scenario Outline: The condition |p − q| > 2⁹²⁴ catches keys with close primes
    Given keys with "<mutant>"
    When I apply guard G1 and Fermat's attack with 2²⁰ iterations
    Then G1 rejects them and Fermat "<fermat>"
    And the mutant ends up KILLED by G1
    And the evidence is in "evidence/TC009/TC009-c.json"
    But G1 is stricter than the cheap attack: it rejects keys that Fermat does not break

    Examples:
      | mutant                            | fermat                                      |
      | M4 · \|p − q\| ≈ 2⁶⁴ (20 keys)      | recovers 20 of 20, in at most 1 iteration   |
      | k = 500                           | recovers, in 1 iteration                    |
      | k = 520                           | recovers, in 9,664 iterations               |
      | k = 530, 540 and 560              | recovers none in 2²⁰ iterations             |

  @CA-04.6 @TC009 @sobrevive
  Scenario: Keys with smooth p − 1 pass the distance guard
    Given 5 keys whose p − 1 is smooth
    When I apply guard G1
    Then G1 lets 5 of 5 through: mutant M5 ends up SURVIVED against G1, as predicted
    And Pollard p − 1 with B = 2²⁰ factors 5 of 5, about 2.2 s each: KILLED by G2
    And the evidence is in "evidence/TC009/TC009-c.json"
    But it is a blind spot of G1 by design, since it only looks at the distance |p − q|

  @CA-04.7 @TC009 @cumple
  Scenario Outline: The explicit-formula model converges and respects the envelope
    Given the counterfactual MODEL with the explicit formula
    When I check "<hypothesis>"
    Then I observe "<observed>"
    And the evidence is in "evidence/TC009/TC009-d.json"
    But it is a model: the real primes do not change

    Examples:
      | hypothesis                                            | observed                                            |
      | H5 · E_K decreases and E₁₀₀₀₀₀ ≤ E₁₀/10                 | E₁₀ = 0.1395 … E₁₀₀₀₀₀ = 0.003954                    |
      | H6 · true ψ inside the envelope                        | 0 violations; maximum ratio 0.918 at n = 96         |
      | H7 · sound model with maximum R < 1                    | maximum R = 0.769 at x = 100.58; 0 alerts           |

  @CA-04.8 @TC009 @falla
  Scenario: The fake pair alerted, but much earlier than predicted
    Given mutant M6, a fake pair of zeros with β = 0.75
    When I run the TC009-d model on the grid from 10²
    Then it alerts at 1056 of 4000 points with maximum R = 4.51
    But the first alert was at x = 100.0 and it had been predicted between 10⁶ and 10¹⁰: that part of the prediction failed
    And the evidence is in "evidence/TC009/TC009-d.json"

  @CA-04.9 @TC009 @falla @inválida
  Scenario: The control with the pair on the line alerted, and M6 became invalid
    Given control C-d2, a pair on the line (β = 0.5), which should not alert
    When I run the TC009-d model
    Then it alerts at 1 point: R = 1.0006 at x = 100.58
    And the control did not respond, so M6 is INVALID as registered
    And the evidence is in "evidence/TC009/TC009-d.json"
    But H5, H6 and H7 of TC009-d do not depend on that control and stand

  @CA-04.10 @TC009 @cumple
  Scenario Outline: With the grid from 10⁴ the control responds and the fake pair dies
    Given the new pre-registration TC009-d2, which declares what was seen in TC009-d
    When I run the model with "<case>"
    Then I observe "<observed>"
    And the evidence is in "evidence/TC009/TC009-d2.json"
    But changing the grid after seeing data is a post hoc change, and it is declared as such

    Examples:
      | case                               | observed                                                          |
      | H7b · sound model                   | maximum R = 0.151; 0 alerts                                       |
      | C-d2b · pair on the line            | maximum R = 0.218; 0 alerts: the control responds                 |
      | M6b · fake pair with β = 0.75       | alert at 1306 points; first at x = 7.23·10⁷: KILLED               |
      | β = 0.55                            | maximum R = 0.227; no alert                                       |
      | β = 0.6                             | maximum R = 0.256; no alert                                       |
      | β = 0.9                             | alert from x = 10⁴; maximum R = 276                               |

  @CA-04.11 @TC010 @cumple
  Scenario Outline: Bach's bound holds for all odd composites below 2³²
    When I check "<hypothesis>"
    Then I observe "<observed>"
    And the evidence is in "<evidence>"
    But Bach's bound is conditional on GRH: here only a finite range is checked

    Examples:
      | hypothesis                                              | observed                                                  | evidence                      |
      | H1 · smallest witness ≤ 2 ln² n for every odd composite   | 0 violations in 1,944,203,427 odd composites              | evidence/TC010/TC010-a.out    |
      | H2 · maximum of the smallest witness: 11 at 3,215,031,751 | 11 at n = 3,215,031,751                                   | evidence/TC010/TC010-a.out    |
      | H2 · maximum of w/(2 ln² n): 0.207134 at n = 9            | 0.207134 at n = 9                                         | evidence/TC010/TC010-a.out    |
      | H3 · odd primes below 2³²                                | 203,280,220                                               | evidence/TC010/TC010-a.out    |
      | H4 · independent Python = Rust up to 10⁷                 | 0 differences in 162 pairs                                | evidence/TC010/TC010-b.json   |
      | H5 · the five strong pseudoprimes                        | all five composite; all with w ≤ 2 ln² n                  | evidence/TC010/TC010-c.json   |

  @CA-04.12 @TC010 @cumple
  Scenario Outline: TC010's controls respond
    Given the control "<control>"
    When I run it
    Then I observe "<observed>"
    And the evidence is in "evidence/TC010/"
    But the same author wrote the Rust and Python implementations

    Examples:
      | control                                    | observed                                      |
      | C1 · Rust list with one pair altered        | 1 difference, at n = 4033                     |
      | C2 · bound 0.05·ln² n, tighter              | 178 violations up to 10⁷; first at n = 9      |
      | C3 · sieve against fmpz.is_prime            | 0 differences on odd numbers < 10⁵            |
      | C4 · Rust sieve against numpy sieve         | 664,578 in both                               |

  @CA-04.13 @TC010 @cumple
  Scenario Outline: A trivial oracle kills Miller-Rabin variants with few bases
    Given the mutant "<mutant>"
    When I compare it with the sieve and with fmpz.is_prime
    Then I observe "<observed>" and the mutant ends up KILLED
    And the evidence is in "evidence/TC010/TC010-c.json"
    But it does not say that 12 or 13 bases are safe in general

    Examples:
      | mutant                        | observed                                               |
      | MA · base 2 only               | first failure 2047; 16 errors for n < 10⁵              |
      | MB · first 12 bases            | fails 318665857834031151167461 and 3317044064679887385961981 |
      | MC · first 13 bases            | fails only 3317044064679887385961981                   |
      | MD · first 4 bases             | fails 3215031751 and the other three large ones        |
      | ME · Fermat base 2             | first failure 341; 78 errors for n < 10⁵               |
      | MF · without the squaring loop | first failure 5; 4,783 primes misclassified            |

  @CA-04.14 @TC010 @sobrevive
  Scenario Outline: Three mutants survive because the test set does not tell them apart
    Given the mutant "<mutant>"
    When I compare it with the sieve and with fmpz.is_prime
    Then it gives 0 errors and ends up SURVIVED
    And the prediction was "<prediction>"
    And the evidence is in "evidence/TC010/TC010-c.json"
    But it is classified as a blind spot of the test set, not as a Miller-Rabin bug

    Examples:
      | mutant                            | prediction           |
      | MG · bases a ≤ ln² n               | SURVIVED             |
      | MH · bases a ≤ ln n                | no firm prediction   |
      | MI · first 14 bases (up to 43)     | no firm prediction   |
