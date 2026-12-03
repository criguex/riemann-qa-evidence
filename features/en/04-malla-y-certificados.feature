# language: en
# Spanish original: features/04-malla-y-certificados.feature. Translated with AI assistance; if they differ, the Spanish original prevails.
# Requirement: REQ-RH-002 · Zeros certified with interval arithmetic (TRAZABILIDAD.md). Plan cases: TC-004 and TC-005
# Pre-registration: prereg/TC004-par-de-lehmer-malla-gruesa.md (commit 2d93465); prereg/TC005-certificados-y-cero-falso.md (commit 48fec23)
# Results: experiments/TC004/RESULTADOS.en.md, experiments/TC005/RESULTADOS.en.md
# Evidence: evidence/TC004/, evidence/TC005/
# Note: experiments/TC004/RESULTADOS.md says «mpmath 1.4.1 for G2», but FINDINGS.md (F1) says pip had downgraded it to 1.3.0. This is not cleared up in the repo.

@HU-02 @REQ-RH-002
Feature: A coarse grid does not skip zeros without anyone noticing, and a fake certificate does not pass
  As a reviewer of the zeros of ζ
  I want to see whether a coarse-step search misses the Lehmer pair and whether a separate validator rejects altered certificates
  So that I know the guards see both ways of getting it wrong: missing a zero or accepting a false one

  Background:
    Given python-flint 0.9.0 (FLINT 3.6.0) in a Linux cloud container
    And the Lehmer pair 6709–6710, separated by 0.0376984977261401884 according to R0

  @CA-02.16 @TC004 @cumple
  Scenario Outline: The grid misses the Lehmer pair exactly where predicted
    Given the window [7003, 7008] with 20 offsets per step
    When I search for sign changes of Z with step h = <step>
    Then <missed> of 20 offsets miss the pair, at "<offsets>"
    And in each miss 2 zeros are missing and G4 flags zeros 6709 and 6710
    And the evidence is in "evidence/TC004/TC004-principal.json"
    But it is a 5-unit window near t ≈ 7005: it does not generalize to other heights

    Examples:
      | step | missed | offsets           |
      | 0.01 | 0      | none              |
      | 0.05 | 5      | j = 1…5           |
      | 0.1  | 12     | j = 1…12          |
      | 0.2  | 16     | j = 0…6 and 11…19 |
      | 0.5  | 18     | j = 0…2 and 5…19  |

  @CA-02.17 @TC004 @cumple
  Scenario Outline: The count guard sees every miss and gives no false alarms
    When I check "<hypothesis>"
    Then I observe "<observed>"
    And the evidence is in "<evidence>"
    But FLINT is both tool and guard (G1, G4)

    Examples:
      | hypothesis                                                   | observed                                      | evidence                               |
      | H2 · G1 fails in the 51 misses and in no other                | G1 fails if and only if G4 fails, in all 100  | evidence/TC004/TC004-principal.json    |
      | H3 · control window [7016, 7021]: 100 of 100 pass             | 100 of 100 pass                               | evidence/TC004/TC004-control.json      |
      | H4 · 0 undetermined evaluations                              | 0 in the 200 configurations                   | evidence/TC004/TC004-principal.json    |
      | H5 · θ against mpmath.siegeltheta, 22 points                 | 22 of 22                                      | evidence/TC004/TC004-principal.json    |

  @CA-02.18 @TC004 @pendiente
  Scenario: The balls of the Lehmer pair are isolated
    When I measure the gap between FLINT's midpoints
    Then it comes out 0.0376985, within [0.0376; 0.0378]
    And the evidence of the midpoints is in "evidence/TC004/TC004-principal.json"
    But the radius of the balls was not saved: disjointness has no receipt in this test
    # Verdict in RESULTADOS: «partial». R0 measured the gap with ± 6.8·10⁻²⁸.

  @CA-02.19 @TC004 @cumple
  Scenario Outline: The scanner's controls respond
    Given the control "<control>"
    When I run it
    Then I observe "<observed>"
    And the evidence is in "<evidence>"
    But C3 is evaluated with the run of mutant M3

    Examples:
      | control                                  | observed                                     | evidence                            |
      | C1 · fine grid h = 0.01                   | 20 of 20 pass                                | evidence/TC004/TC004-principal.json |
      | C2 · h = 0.2, j = 0                       | 2 changes of 4; G1 and G4 fail               | evidence/TC004/TC004-M1.json        |
      | C3 · G2 with mutant θ (log 2π)            | fails at 22 of 22 points                     | evidence/TC004/TC004-M3.json        |

  @CA-02.20 @TC004 @cumple
  Scenario Outline: The guards kill the mutants that change something
    Given the mutant "<mutant>"
    When I run the scanner on the main window
    Then "<guards>" fail and the mutant ends up KILLED
    And the evidence is in "evidence/TC004/TC004-<id>.json"
    But M3 is seen only by G2: G1 and G4 do not see a phase error that does not change the sign of Z

    Examples:
      | id | mutant                                   | guards                                 |
      | M1 | h = 0.2, j = 0                            | G1 and G4                              |
      | M3 | θ with log 2π                             | only G2 (22 of 22 points)              |
      | M4 | only counts changes from + to −           | G1 and G4 (does not locate 6709 or 6711) |
      | M6 | the guard uses b′ = 7008.5                | G1 (false alarm)                       |

  @CA-02.21 @TC004 @sobrevive
  Scenario Outline: Two equivalent mutants survive, as predicted
    Given the mutant "<mutant>"
    When I run the scanner on the main window
    Then it finds 4 of 4 changes and no guard fails
    And the mutant ends up SURVIVED, as predicted
    And the evidence is in "evidence/TC004/TC004-<id>.json"
    But "<why>"

    Examples:
      | id | mutant                                 | why                                                                    |
      | M2 | undetermined taken as positive          | there were no undetermined values here; it would be a blind spot if one appeared |
      | M5 | discards the last cell                  | there are no zeros in [7007.99; 7008]                                  |

  @CA-02.22 @TC005 @cumple
  Scenario Outline: The certificate of the first 1000 zeros passes and is reproducible
    Given the certificate with K = 1000 and T = 1419.919504, generated at 128 bits and validated at 192 with separate code
    When I check "<hypothesis>"
    Then I observe "<observed>"
    And the evidence is in "<evidence>"
    But FLINT generates and validates: there is no independent engine (DEF-08)

    Examples:
      | hypothesis                                   | observed                                                      | evidence                          |
      | H1 · passes V1 to V6, width ≤ 3·10⁻¹²          | PASS on V1…V6; width 10⁻¹² in all 1000                        | evidence/TC005/TC005-ninguno.json |
      | H2 · two generations identical byte for byte  | the same SHA-256 in certificado.json and certificado2.json    | evidence/TC005/certificado.json   |

  @CA-02.23 @TC005 @cumple
  Scenario: The plan's fake zero is rejected
    Given mutant M1, the fake zero σ = 0.500001 and t = 14.134725
    When I validate it
    Then V3, V4 and V5 fail, exactly the ones predicted
    And the mutant ends up KILLED
    And the evidence is in "evidence/TC005/TC005-M1.json"
    But that these 1000 zeros are on the line was already known

  @CA-02.24 @TC005 @cumple
  Scenario Outline: Each planted error is caught by the expected check
    Given the mutant "<mutant>"
    When I validate it
    Then exactly "<checks>" fail
    And the mutant ends up KILLED
    And the evidence is in "evidence/TC005/TC005-<id>.json"
    But mutants combining two errors were not tested

    Examples:
      | id  | mutant                                          | checks   |
      | M1b | only σ = 0.500001                                | V3       |
      | M2  | entry 500 shifted +10⁻⁶                          | V4       |
      | M3  | entry 500 deleted and renumbered                 | V6       |
      | M3b | entry 1000 deleted                               | V6       |
      | M4  | entry 500 duplicated                             | V5, V6   |
      | M5  | entries 500 and 501 swapped                      | V5       |
      | M6  | intervals 500 and 501 touching                   | V5       |
      | M7  | one digit changed without recomputing the hash   | V1       |

  @CA-02.25 @TC005 @cumple
  Scenario Outline: The validator's controls respond
    Given the control "<control>"
    Then I observe "<observed>"
    And the evidence is in "evidence/TC005/"
    But completeness depends on K being set by whoever validates, not by the file

    Examples:
      | control                                                 | observed                                               |
      | C1 · baseline with code 0 and mutants with code ≠ 0      | baseline 0; the 9 mutants return code 1                |
      | C2 · V4 fails with the interval shifted by 10⁻⁶ (M2)     | V4 fails                                               |
