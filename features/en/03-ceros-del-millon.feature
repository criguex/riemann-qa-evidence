# language: en
# Spanish original: features/03-ceros-del-millon.feature. Translated with AI assistance; if they differ, the Spanish original prevails.
# Requirement: REQ-RH-002 · Zeros certified with interval arithmetic (TRAZABILIDAD.md). Plan case: TC-003
# Pre-registration: prereg/TC003-millon-de-ceros-odlyzko.md (commit 7b47a14); prereg/TC003C-millon-de-ceros-completo.md (commit 11c3022); prereg/TC003B-motor-riemann-siegel.md (commit 22853f8); prereg/TC003D-motor-hasta-el-cero-un-millon.md (commit 257496d)
# Results: experiments/TC003/RESULTADOS.en.md, experiments/TC003C/RESULTADOS.en.md, experiments/TC003B/RESULTADOS.en.md, experiments/TC003D/RESULTADOS.en.md
# Evidence: evidence/TC003/, evidence/TC003C/, evidence/TC003B/, evidence/TC003D/

@HU-02 @REQ-RH-002
Feature: The first million zeros match the table and our own engine
  As a reviewer of the zeros of ζ
  I want to compare the million zeros of Odlyzko's zeros6 table with FLINT and with an engine written from scratch
  So that the agreement does not depend on a single tool

  Background:
    Given Odlyzko's table "zeros6.gz" with SHA-256 "6acacb4707c429bf368f32823a8eef0e0737b6318d3e144c78975a4986d155da"
    And python-flint 0.9.0 (FLINT 3.6.0) in a Linux cloud container

  @CA-02.1 @TC003 @cumple
  Scenario Outline: FLINT and zeros6 agree on 314,000 zeros
    Given the scope registered before running: n = 1…300,000 and seven windows of 2000 zeros
    When I check "<hypothesis>"
    Then I observe "<observed>"
    And the evidence is in "evidence/TC003/resumen.json"
    But TC003 leaves 69 % of the million unchecked; TC003C completes it

    Examples:
      | hypothesis                                            | observed                                                         |
      | H1 · \|table − FLINT\| ≤ 4·10⁻⁹ + radius                | 0 failures; largest difference 3.0336·10⁻⁹ (n = 999,569)         |
      | H2 · exact N(T) at 15 ends and N(600,269.678) = 10⁶    | the 15 ends exact; N(600,269.678) = 1,000,000                    |
      | H3 · exact real part ½ (radius 0)                      | 314,000 of 314,000                                               |
      | H4 · radius of the imaginary part ≤ 10⁻¹⁰               | maximum 5.86·10⁻¹⁴                                               |
      | H5 · the table has 2,001,052 increasing lines           | 2,001,052, increasing                                            |

  @CA-02.2 @TC003 @cumple
  Scenario Outline: TC003's comparator is not asleep
    Given that I break the comparison like this: "<trap>"
    When I run the comparator
    Then I observe "<observed>"
    And the evidence is in "evidence/TC003/resumen.json"
    But FLINT is both tool and guard: an error shared by FLINT would not be seen

    Examples:
      | trap                                                      | observed                                           |
      | C1 · one value +10⁻⁶ (index 4987, seed 20261125)           | 1 failure, at 4987                                 |
      | C2 · indices shifted by one                                | 314,000 of 314,000; maximum difference 6.887       |
      | C3 · tolerance 10⁻¹²                                       | 313,481 of 314,000 (99.83 %)                       |
      | C4 · T = 600,269.677, the plan's bound                     | 999999.000000000000: confirms DEF-09               |

  @CA-02.3 @TC003C @cumple
  Scenario Outline: FLINT and zeros6 agree on the 687,000 missing zeros
    When I check "<hypothesis>"
    Then I observe "<observed>"
    And the evidence is in "evidence/TC003C/resumen.json"
    But the exact count was checked at the ends of each stretch, not at each zero

    Examples:
      | hypothesis                                              | observed                                                      |
      | H1 · \|table − FLINT\| ≤ 4·10⁻⁹ + radius                  | 0 failures; largest difference 3.0194·10⁻⁹ (n = 969,646)      |
      | H2 · exact N(T) at 14 ends and N(600,269.678) = 10⁶      | the 14 ends with radius 0; N(600,269.678) = 1,000,000         |
      | H3 · exact real part ½                                   | 687,000 of 687,000                                            |
      | H4 · radius ≤ 10⁻¹⁰                                       | maximum 5.862·10⁻¹⁴                                           |
      | H5 · TC003 and TC003C together cover n = 1…10⁶ without overlap | 313,000 + 687,000; intersection 0; union 1,000,000       |

  @CA-02.4 @TC003C @cumple
  Scenario Outline: TC003C's comparator is not asleep
    Given that I break the comparison like this: "<trap>"
    When I run the comparator
    Then I observe "<observed>"
    And the evidence is in "evidence/TC003C/resumen.json"
    But it is not an independent reproduction: its author ran it with AI assistance

    Examples:
      | trap                                                     | observed                                       |
      | C1 · one value +10⁻⁶ (index 309,973, seed 20261125)       | 1 failure, at 309,973                          |
      | C2 · indices shifted by one                               | 687,000 of 687,000; maximum difference 1.798   |
      | C3 · tolerance 10⁻¹²                                      | 685,874 of 687,000 (99.84 %)                   |
      | C4 · T = 600,269.677                                      | 999999.000000000000                            |

  @CA-02.5 @TC003B @cumple
  Scenario Outline: Our own engine's pilot holds before the registered range
    Given the Riemann–Siegel engine in Rust, with only the standard library and without FLINT
    When I run the pilot "<criterion>"
    Then I observe "<observed>"
    And the evidence is in "evidence/TC003B/piloto.json"
    But the formulas for C₁ to C₄, θ and Gabcke's bound are from memory, unconfirmed at the source

    Examples:
      | criterion                                                      | observed                                             |
      | P1 · each term helps on [100, 200): median ≤ 0.5                | 0.114; 0.0096; 0.205; 0.063                          |
      | P1 · each term helps on [200, 1000): median ≤ 0.5               | 0.059; 0.0051; 0.137; 0.025                          |
      | P2 · e₄ ≤ 0.017·t^(−11/4) + 10⁻¹² on [200, 1000)                | 80 of 80; the largest e₄ is 0.70 of the bound        |
      | P3 · 570 zeros in [200, 1000), each within ≤ 10⁻⁷ of the B2 file | 570; worst difference 2.89·10⁻⁹                     |

  @CA-02.6 @TC003B @cumple
  Scenario Outline: Our own engine finds the 99,351 zeros between t = 1000 and 74,921
    When I check "<hypothesis>"
    Then I observe "<observed>"
    And the evidence is in "evidence/TC003B/real.json"
    But the engine is not rigorous (f64 and double-double without intervals) and FLINT still referees the count

    Examples:
      | hypothesis                                                  | observed                                          |
      | H0 · \|Z_motor − Z_FLINT\| ≤ Gabcke's bound at 296 points     | 296 of 296; largest difference 3.6·10⁻¹¹          |
      | H1 · 99,351 zeros = 100,000 − 649                            | 99,351                                            |
      | H2 · all within ≤ 4·10⁻⁹ of Odlyzko's table                  | 0 failures; worst 2.994·10⁻⁹ (zero 42,358)        |
      | H3 · 301 zeros within ≤ 10⁻⁹ + live FLINT radius             | 0 failures; worst 6.43·10⁻¹¹ (zero 694)           |
      | H4 · all within ≤ 10⁻⁹ + archived FLINT radius (B2)          | 0 failures of 99,351; worst 6.43·10⁻¹¹ (zero 694) |

  @CA-02.7 @TC003B @cumple
  Scenario Outline: The engine's six controls respond
    Given the control "<control>"
    When I run it
    Then I observe "<observed>"
    And the evidence is in "evidence/TC003B/real.json"
    But zeros with t < 1000 are not covered

    Examples:
      | control                                                    | observed                                          |
      | C1 · one zero shifted by 10⁻⁷ (j = 1247, zero 1896)          | H2 and H4 fail only at that index                 |
      | C2 · list without the first zero                            | 99,350 of 99,350 fail                             |
      | C3 · tolerance 10⁻¹²                                        | 99,112 of 99,351 fail                             |
      | C4 · list missing one zero                                  | 99,350 ≠ 99,351                                   |
      | C5 · B2 file against live FLINT 3.6.0                       | worst difference 7.2·10⁻¹⁵, within the radii      |
      | C6 · engine self-test                                       | passes                                            |

  @CA-02.8 @TC003B @cumple
  Scenario Outline: The count and the table kill the engine's five mutants
    Given the mutant "<mutant>"
    When I run the engine on the registered range
    Then the count gives "<count>" and the table marks "<table>"
    And the mutant ends up KILLED
    And the evidence is in "<evidence>"
    But only these five errors were tested

    Examples:
      | mutant                          | count                 | table                      | evidence                  |
      | M1 · without C₁                  | 99,351: passes        | 99,213 of 99,351 fail      | evidence/TC003B/M1.json   |
      | M2 · without correction          | 98,529 (822 fewer)    | 98,529 of 98,529 fail      | evidence/TC003B/M2.json   |
      | M3 · θ with flipped sign         | 138,480 (39,129 more) | 138,480 of 138,480 fail    | evidence/TC003B/M3.json   |
      | M4 · f32 in the main sum         | 99,385 (34 more)      | 99,385 of 99,385 fail      | evidence/TC003B/M4.json   |
      | M5 · sum up to N − 1             | 95,875 (3476 fewer)   | 95,875 of 95,875 fail      | evidence/TC003B/M5.json   |

  @CA-02.9 @TC003B @sobrevive
  Scenario: Removing C₁ passes the count, as predicted
    Given mutant M1, without the C₁ term
    When I look only at the count guard
    Then it counts 99,351 zeros, the same as the baseline
    And it survives the count, as predicted: it is a blind spot of the count that the table covers
    And the evidence is in "evidence/TC003B/M1.json"
    But M1 passes the table at 138 zeros (0.14 %): a guard that looked at few zeros might not see it

  @CA-02.10 @TC003D @cumple
  Scenario: The extended engine repeats bit for bit what TC003B gave
    Given TC003B's engine with three registered changes
    When I run it on [1000, 74,921)
    Then 99,351 of 99,351 lines are equal to TC003B's
    And the compressed list has the same SHA-256 as TC003B's ("f096a1dd…")
    And the evidence is in "evidence/TC003D/regresion.json"
    But it is the same machine: the binary depends on the machine (DEF-13)

  @CA-02.11 @TC003D @cumple
  Scenario Outline: Our own engine finds the 999,351 zeros between t = 1000 and zero 10⁶
    When I check "<hypothesis>"
    Then I observe "<observed>"
    And the evidence is in "evidence/TC003D/real.json"
    But the assumption |Z′(γ)| ≥ 0.1 held with little margin: the smallest slope was 0.110

    Examples:
      | hypothesis                                                 | observed                                          |
      | H0 · \|Z_motor − Z_FLINT\| ≤ bound at 100 points             | 100 of 100; largest difference 3.2·10⁻¹²          |
      | H1 · the 101 blocks agree with FLINT                        | 101 of 101; 999,351 zeros                         |
      | H2 · all within ≤ 5·10⁻⁹ of zeros6                          | 0 failures; worst 3.061·10⁻⁹ (zero 991,045)       |
      | H3 · 199 zeros within ≤ 10⁻⁹ + live FLINT radius            | 0 failures; worst 1.14·10⁻¹⁰ (zero 999,924)       |
      | B1 · medians e_K/e_(K−1) ≤ 0.5                              | the same values as TC003B's pilot                 |
      | B2 · e₄ ≤ Gabcke's bound at 80 points                       | 80 of 80; 0.70 of the bound                       |

  @CA-02.12 @TC003D @cumple
  Scenario Outline: The extended engine's seven controls respond
    Given the control "<control>"
    When I run it
    Then I observe "<observed>"
    And the evidence is in "evidence/TC003D/real.json"
    But that there are no zeros off the line is said by FLINT's count, not by the engine

    Examples:
      | control                                           | observed                                            |
      | C1 · one zero shifted by 10⁻⁷ (zero 886,267)        | fails only at zero 886,267                          |
      | C2 · list without the first zero                   | 999,350 of 999,350 fail                             |
      | C3 · tolerance 10⁻¹²                               | 997,013 of 999,351 fail                             |
      | C4 · list without C1's zero                        | only [534,000, 540,000) fails: 10,843 against 10,844 |
      | C5 · zeros6 against FLINT                          | worst 2.47·10⁻⁹                                     |
      | C6 · engine self-test                              | passes in all three processes                       |
      | C7 · SHA-256 of zeros6.gz                          | same as expected                                    |

  @CA-02.13 @TC003D @falla
  Scenario: The miswritten C₄ constant was predicted SURVIVED and died
    Given mutant M6, with the C₄ constant miswritten
    When I run the engine on the full range
    Then the table fails at 2 zeros: 693 (difference 6.83·10⁻⁹) and 694 (7.31·10⁻⁹), both at t ≈ 1055
    And B2 fails at 79 of 80 points and H0 fails at t = 3000, 9000 and 21,000
    And the mutant ends up KILLED, but the registered prediction said SURVIVED: the prediction failed
    And the evidence is in "evidence/TC003D/M6.json"
    But G2 killed it only because of the two lowest zeros of the range; with a slightly larger t₀ it probably would not have seen it (inference, not measured)

  @CA-02.14 @TC003D @cumple
  Scenario: Without double-double in the phase, two zeros fall out of tolerance
    Given mutant M7, with the phase in f64
    When I run the engine on the full range
    Then the table fails at 2 zeros: 711,138 (difference 9.4·10⁻⁹) and 999,405 (5.3·10⁻⁹)
    And H0 fails at 98 of 100 points
    And the mutant ends up KILLED, as predicted
    And the evidence is in "evidence/TC003D/M7.json"
    But without those two small-slope zeros, M7 would have survived

  @CA-02.15 @TC003B @TC003D @pendiente
  Scenario: The engine's formulas are confirmed at the primary source
    Given the formulas for C₁ to C₄, θ and Gabcke's constant, written from memory
    When there is access to Gabcke's thesis (1979) and to Arias de Reyna, Math. Comp. 80 (2011)
    Then they are compared against the source
    But until then the pilot and the comparisons test them without confirming them, and there is no evidence from the source in evidence/TC003B/ or in evidence/TC003D/
    # Pending in experiments/TC003B/RESULTADOS.en.md and experiments/TC003D/RESULTADOS.en.md, and «unconfirmed» in FINDINGS.md.
