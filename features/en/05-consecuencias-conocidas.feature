# language: en
# Spanish original: features/05-consecuencias-conocidas.feature. Translated with AI assistance; if they differ, the Spanish original prevails.
# Requirement: REQ-RH-003 · Known consequences (von Koch, Mertens, Robin) (TRAZABILIDAD.md). Plan cases: TC-006, TC-007 and TC-008
# Pre-registration: prereg/TC006-pi-contra-li.md (commit e000b9e); prereg/TC007-robin-hasta-1e9.md (commit 7ce2e98); prereg/TC008-tabla-x049.md (commit b1c04ab)
# Results: experiments/TC006/RESULTADOS.en.md, experiments/TC007/RESULTADOS.en.md, experiments/TC008/RESULTADOS.en.md
# Evidence: evidence/TC006/, evidence/TC007/, evidence/TC008/
# TC006's from-memory figures were later confirmed at the source: see features/en/09-fuentes.feature (F1).

@HU-03 @REQ-RH-003
Feature: The known consequences of the hypothesis hold on finite ranges
  As a reviewer of the numerical consequences of the hypothesis
  I want to check Schoenfeld's bound for π(x) and Robin's inequality as far as computation reaches
  So that I have measured evidence, knowing that a finite range proves nothing

  Background:
    Given a Linux x86_64 container with rustc 1.97.0, Python 3.13.18 and python-flint 0.9.0
    And mpmath 1.3.0, not 1.4.1 as the brief said (FINDINGS.md, F1)

  @CA-03.1 @TC006 @cumple
  Scenario Outline: π(x) satisfies Schoenfeld's bound at the tested points
    When I check "<hypothesis>"
    Then I observe "<observed>"
    And the verdict is PASS
    And the evidence is in "evidence/TC006/tc006.json"
    But the bound was tested on integers, not on real x between integers

    Examples:
      | hypothesis                                         | observed                                                            |
      | H1 · the sieve and Lucy give the same π(x)          | 89 overlapping points (x ≤ 10¹¹), 0 discrepancies                   |
      | H2 · π(10^k) equal to the table, k = 1…12           | 12 of 12; π(10¹²) = 37,607,912,018                                  |
      | H3 · Schoenfeld at the points with x ≥ 2657         | 69 points, 0 violations; maximum ratio 0.972 at x = 2658            |
      | H4 · Schoenfeld at every integer 2657 ≤ x ≤ 10⁶      | 997,344 integers, 0 violations                                      |
      | H5 · the largest x < 2657 that violates is 2656     | 2656 (ratio 1.0187)                                                 |
      | H6 · the plan's form (√x ln x)                      | 0 violations, 0 undetermined                                        |

  @CA-03.2 @TC006 @cumple
  Scenario Outline: TC006's controls respond
    Given the control "<control>"
    When I run it
    Then I observe "<observed>"
    And the evidence is in "evidence/TC006/tc006.json"
    But FLINT computes li and is also a guard; C3 uses mpmath as a cross-check

    Examples:
      | control                                     | observed                                      |
      | C1 · envelope x^0.3, tighter                 | 89 of 96 points violate; the first at x = 10  |
      | C2 · synthetic bounds 1.0001 and 0.9999      | violates / satisfies / undetermined           |
      | C3 · FLINT's li against mpmath               | 0 bad points of 96                            |
      | C4 · numpy as a third sieve                  | 67 points, 0 discrepancies                    |

  @CA-03.3 @TC006 @falla
  Scenario: The tight envelope failed earlier than assumed
    Given control C1, with the x^0.3 envelope
    When I run it
    Then it first fails at x = 10, not near 10⁴ as assumed when registering
    And the evidence is in "evidence/TC006/tc006.json"
    But the control responded: it was enough for it to fail at some point

  @CA-03.4 @TC006 @cumple
  Scenario Outline: The mutants of π, li and the constant die
    Given the mutant "<mutant>"
    When I run with points ≤ 10⁹
    Then "<guards>" fail and the mutant ends up KILLED
    And the evidence is in "evidence/TC006/TC006-<id>.run.json"
    But "<note>"

    Examples:
      | id  | mutant                                         | guards           | note                                                          |
      | MS1 | the sieve misses the first odd number of the segment | H1, H2, C4 | as predicted                                                  |
      | ML1 | Lucy counts 1 as prime                          | H1, H2, H3, C4   | H3 was not predicted                                          |
      | MB1 | 1/(8π) changed to 1/(80π)                       | H3, H4           | H4 was not listed                                             |
      | ML2 | Li = li − li(2) in FLINT                        | C3, H5           | the bound alone (H3, H4, H6) does not tell li from Li: blind spot |

  @CA-03.5 @TC006 @bloqueado
  Scenario: Proving in Lean that the hypothesis implies Schoenfeld's bound
    Given that the plan asks for the formal part of TC-006
    When we look for how to prove it in Lean today
    Then it is BLOCKED (DEF-02)
    And there is no formal run: the numerical part is in "evidence/TC006/tc006.json"
    But the numerical part does not prove the bound: it only checks it on a finite range

  @CA-03.6 @TC007 @cumple
  Scenario Outline: Robin holds between 5041 and 10⁹
    When I check "<hypothesis>"
    Then I observe "<observed>"
    And the verdict is PASS
    And the evidence is in "evidence/TC007/tc007.json"
    But Robin for all n > 5040 is equivalent to the hypothesis: a check up to 10⁹ does not establish it (DEF-11)

    Examples:
      | hypothesis                                      | observed                                                               |
      | H1 · 0 violations on [5041, 10⁹]                 | 0 violations, 0 doubtful, 0 undetermined                               |
      | H2 · maximum between 1.7550 and 1.7570 at n = 10080 | 1.7558143389252967 at n = 10080 (already seen in a smoke test)      |
      | H3 · sympy gives the same σ(n)                   | 110,000 values, 0 discrepancies                                        |
      | H4 · the sum of σ(n) up to 10⁹ is the exact one  | 822467034112360628 in both                                             |

  @CA-03.7 @TC007 @cumple
  Scenario Outline: Robin's controls respond
    Given the control "<control>"
    When I run it
    Then I observe "<observed>"
    And the evidence is in "<evidence>"
    But in the main run the ball path was not used: there were no doubtful cases

    Examples:
      | control                                          | observed                                                | evidence                      |
      | C1 · ball path, ε = 0.02 and N = 10⁸              | 2 doubtful (10080 and 55440), both satisfy; 0 violations | evidence/TC007/tc007-C1.json  |
      | C2 · MathWorld's 27 failures up to 10⁵            | 27 found; 0 missing, 0 extra                            | evidence/TC007/tc007.json     |

  @CA-03.8 @TC007 @cumple
  Scenario Outline: The mutants of σ and of the constant die
    Given the mutant "<mutant>"
    When I run with N = 10⁷
    Then "<guards>" fail and the mutant ends up KILLED
    And the evidence is in "evidence/TC007/tc007-<id>.json"
    But the sympy sample (10⁴ values) does not see M3: only the global sum sees it

    Examples:
      | id | mutant                                              | guards                    |
      | M1 | e^γ = 1.70                                          | H1, C2                    |
      | M2 | σ without n                                         | H2, H3, H4, C2            |
      | M3 | σ − 1 at the first integer of each segment          | only H4 (difference 76)   |
      | M4 | without the large-prime factor                      | H3, H4                    |

  @CA-03.9 @TC007 @falla
  Scenario: M1 was predicted to make H2 fail, and it did not
    Given mutant M1, with e^γ changed to 1.70
    When I run with N = 10⁷
    Then H2 stays PASS, because the constant does not enter the ratio
    And the prediction «KILLED by H1 and H2» failed on H2
    And the evidence is in "evidence/TC007/tc007-M1.json"
    But the mutant died anyway, by H1 and C2

  @CA-03.10 @TC007 @bloqueado
  Scenario: The formal part of Robin
    Given that the plan asks for the formal part of TC-007
    When we look for how to prove it in Lean today
    Then it is BLOCKED (DEF-02)
    And there is no formal run: the numerical part is in "evidence/TC007/tc007.json"
    But σ(5040) = 19,344 is checked by the Lean kernel in TC002 ("evidence/TC002/TC002-lake.out")

  @CA-03.11 @TC008 @bloqueado
  Scenario: Rejecting a proof of O(x^0.49) does not prove it false
    Given that the plan takes the rejection of a proof of «π(x) − li(x) = O(x^0.49)» as evidence that it is false
    When we review what would be needed to refute it
    Then Littlewood's theorem would be needed, which is not formalized in Mathlib v4.36.0
    And TC-008 is BLOCKED on the formal side (DEF-12)
    And in its place only the table in "evidence/TC008/tc008.md" is published, without hypotheses
    But that Littlewood is not formalized was only checked in Mathlib, not outside it

  @CA-03.12 @TC008 @medición
  Scenario Outline: The table of |π(x) − li(x)| / x^0.49 is published as data
    Given TC006's 92 points with x ≥ 10
    When I compute the ratio at x = <x>
    Then π(x) = <pi>, π(x) − li(x) = <difference> and the ratio is <ratio>
    And the full table is in "evidence/TC008/tc008.md"
    But a finite table neither refutes nor confirms an asymptotic order

    Examples:
      | x    | pi             | difference  | ratio    |
      | 10³  | 168            | −9.610      | 0.3256   |
      | 10⁶  | 78,498         | −129.5      | 0.1487   |
      | 10⁹  | 50,847,534     | −1,700.96   | 0.06617  |
      | 10¹⁰ | 455,052,511    | −3,103.59   | 0.03907  |
      | 10¹¹ | 4,118,054,813  | −11,587.62  | 0.04721  |
      | 10¹² | 37,607,912,018 | −38,262.80  | 0.05044  |

  @CA-03.13 @TC008 @cumple
  Scenario: The table agrees with mpmath and its mutant dies
    Given control C1, which recomputes with mpmath at 50 digits at 10⁶ and 10⁹
    When I run it
    Then the relative difference is 1.95·10⁻²⁵ and 6.5·10⁻²⁶, below 10⁻²⁰
    And mutant M1 (exponent 0.5) makes C1 fail with code 3 and ends up KILLED
    And the evidence is in "evidence/TC008/tc008.json"
    But this says nothing about the truth of the Riemann hypothesis
