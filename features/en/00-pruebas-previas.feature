# language: en
# Spanish original: features/00-pruebas-previas.feature. Translated with AI assistance; if they differ, the Spanish original prevails.
# Pre-registration: prereg/A-odlyzko-zeros1.md (commit 8e9e56a); prereg/B-error-de-la-tabla.md and prereg/C-mutar-el-contador.md (commit 342b44d); prereg/B2-error-de-la-tabla-decimal.md (commit 90ad8ca)
# Results: experiments/A/RESULTADOS.en.md, experiments/B/RESULTADOS.en.md, experiments/B2/RESULTADOS.en.md, experiments/C/RESULTADOS.en.md
# Evidence: evidence/A/, evidence/B/, evidence/B2/, evidence/C/
# Runs of 2026-10-28, before the external plan. In TRAZABILIDAD.md, A partly covers TC-003, B and B2 support it, and C resembles TC-005.

@HU-00 @previas
Feature: Odlyzko's table and our zero counter can be trusted
  As a reviewer of the numerical tests
  I want to compare Odlyzko's public table of zeros with a rigorous computation and plant errors in our zero counter
  So that I know what I can use as a reference before running the external plan

  Background:
    Given Odlyzko's table "zeros1.gz" with the first 100,000 zeros and SHA-256 "0d17d50f8b2a8bd128219ea03c8bce55d7d947ec8f27d7f56f30973c2e91bad0"
    And python-flint 0.6.0 on a Mac with Apple Silicon

  @CA-00.1 @A @cumple
  Scenario Outline: The first 100,000 zeros of the table match FLINT
    When I check with FLINT at 64 bits that "<hypothesis>"
    Then I observe "<observed>"
    And the evidence is in "evidence/A/real.json"
    But this says nothing about the Riemann hypothesis: only that a published table and an independent tool agree

    Examples:
      | hypothesis                                                       | observed                                |
      | H1 · the 100,000 values are within ≤ 3·10⁻⁹ + FLINT radius        | 0 failures; largest difference 2.998·10⁻⁹ |
      | H2 · zeta_nzeros(74921) is exactly 100,000                        | 100000.000000000000                     |
      | H3 · there are 100,000 strictly increasing lines                  | 100,000, increasing                     |

  @CA-00.2 @A @cumple
  Scenario Outline: A's comparator is not asleep
    Given that I break the comparison like this: "<trap>"
    When I run the comparator
    Then I observe "<observed>"
    And the evidence is in "<evidence>"
    But a control that fails on purpose only shows that the comparator is looking, not that the table is exact

    Examples:
      | trap                                                                 | observed                           | evidence           |
      | C1 · one value altered by 10⁻⁶ (index 81,009, seed 20261028)          | 1 failure, at index 81,009         | evidence/A/C1.json |
      | C2 · indices shifted by one                                           | 99,999 of 99,999 fail              | evidence/A/C2.json |
      | C3 · tolerance of 10⁻¹², below the rounding                           | 99,465 of 100,000 fail             | evidence/A/C3.json |

  @CA-00.3 @B @falla @inválida
  Scenario: Test B is not valid because its control failed
    Given a perfect table made from FLINT's values rounded to 9 decimals
    When I measure in floating point how many zeros exceed 5·10⁻¹⁰ + radius
    Then the prediction was 0 and 156 of 100,000 came out, with maximum 5.020·10⁻¹⁰
    And test B is declared invalid, as its pre-registration said
    And the cause, found afterwards, is 64-bit floating point: our design error, not the table's or FLINT's
    And the evidence is in "evidence/B/C1.json"
    But the numbers B measured on the real table support no conclusion

  @CA-00.4 @B2 @cumple
  Scenario: With exact decimals B2's control does respond
    Given the same perfect table, now in "Decimal" with 40 digits
    When I measure how many zeros exceed 5·10⁻¹⁰ + radius
    Then 0 cases come out, with maximum 4.99989·10⁻¹⁰ and mean 1.6·10⁻¹²
    And the evidence is in "evidence/B2/C1.json"
    But B2 was registered after seeing B's data, and says so

  @CA-00.5 @B2 @cumple
  Scenario Outline: The table's error has no bias and sometimes exceeds the rounding
    When I measure in exact decimal "<hypothesis>"
    Then I observe "<observed>"
    And the evidence is in "evidence/B2/real.json"
    But it does not explain where the extra error comes from, and the table meets the precision it declares (3·10⁻⁹)

    Examples:
      | hypothesis                                                          | observed                        |
      | H1 · the mean of the difference is within ±10⁻¹⁰                     | 2.5·10⁻¹²                       |
      | H2 · the fraction above 5·10⁻¹⁰ + radius is between 0 and 50 %       | 22,955 of 100,000 (23.0 %)      |

  @CA-00.6 @B2 @falla
  Scenario: The prediction that the error grows with height did not hold
    When I measure the Spearman correlation between n and the size of the error
    Then the prediction was greater than 0.1 and it came out 0.015
    And hypothesis H3 is published as not met
    And the evidence is in "evidence/B2/real.json"
    But it only holds for these 100,000 zeros

  @CA-00.7 @C @cumple
  Scenario: The unmutated zero counter agrees with the three references
    Given our zero counter by sign changes of Z(t), up to T = 1000
    When I run it unchanged
    Then it counts 649 zeros, the same as rigorous FLINT and Odlyzko's table
    And there are 0 undetermined evaluations and the four guards K1 to K4 pass
    And the evidence is in "evidence/C/ninguno.json"
    But FLINT is both tool and guard: an error shared by FLINT would not be seen

  @CA-00.8 @C @cumple
  Scenario Outline: The guards kill each planted error that moves the zeros
    Given the mutant "<mutant>"
    When I run the counter
    Then I observe "<observed>"
    And the guards "<guards>" fail
    And the mutant ends up KILLED, as predicted
    And the evidence is in "<evidence>"
    But only these five errors were tested

    Examples:
      | mutant                                          | observed                                         | guards          | evidence            |
      | M2 · skips the Gram interval of zero 100        | 648                                              | K1, K2, K4      | evidence/C/M2.json  |
      | M3 · 6-bit precision                            | 1 change and 5,896 undetermined evaluations      | K1, K2, K3, K4  | evidence/C/M3.json  |
      | M4 · θ(t) with log(2π)                          | 738                                              | K1, K2, K4      | evidence/C/M4.json  |
      | M5 · Gram points only (k = 1)                   | 605                                              | K1, K2, K4      | evidence/C/M5.json  |

  @CA-00.9 @C @sobrevive
  Scenario: Flipping the sign of Z everywhere is not seen, as predicted
    Given mutant M1, which multiplies Z(t) by −1
    When I run the counter
    Then it counts 649 sign changes and no guard fails
    And the mutant ends up SURVIVED, as predicted: it is an equivalent mutant
    And the evidence is in "evidence/C/M1.json"
    But it shows a real limit: the guards look at where the zeros are, none looks at the value of Z
