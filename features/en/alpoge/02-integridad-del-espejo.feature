# language: en
# Spanish original: features/alpoge/02-integridad-del-espejo.feature. Translated with AI assistance; if they differ, the Spanish original prevails.
# Pre-registration: prereg/TC013-alpoge-integridad-y-guardianes-del-espejo.md (commit 20c2c4e)
# Results: experiments/TC013/RESULTADOS.en.md
# Evidence: evidence/TC013/
# The blind spots are summarized in FINDINGS.md, «Puntos ciegos de guardianes ajenos» (blind spots of third-party guards).

@HU-ALP-1 @alpoge
Feature: The guards of the tamnd mirror see changes to Alpöge's proof
  As a reviewer of Alpöge's proof
  I want to plant changes in a replica of the tamnd/riemann-lean mirror and see which of its guards notices them
  So that I know whether «the copy is equal to the original» means what it says

  Background:
    Given the alpo.ge archive "lean.tar.gz" of 239,275,554 bytes with SHA-256 "9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc"
    And the scripts and manifests of tamnd/riemann-lean at commit "54f24d40"
    And three guards: tamnd's verify-source.sh, tamnd's CI (sha256sum -c) and ours, which compares against the alpo.ge original in both directions
    And Cristian's MacBook Pro (macOS 26.6.2 arm64, Python 3.14.7)

  @CA-ALP1.1 @TC013 @cumple
  Scenario: Without changes, the three guards give OK
    Given the unchanged replica
    When I run the three guards
    Then all three end with exit 0
    And the alpo.ge tree has 175,190 files and matches tamnd's manifest file by file: 0 modified, 0 missing, 0 added
    And the evidence is in "evidence/TC013/TC013.json"
    But this says nothing about the mathematical correctness of the proof or about RH

  @CA-ALP1.2 @TC013 @cumple
  Scenario Outline: Our guard kills every change
    Given the mutant "<mutant>" on a clone of the replica
    When I run our guard
    Then the mutant ends up KILLED, as predicted
    And the evidence is in "evidence/TC013/TC013.json"
    But it was not tested what happens if the alpo.ge original and the mirror change at the same time

    Examples:
      | mutant                                                   |
      | M1 · 1 / 2 changed to 1 / 3 in Statements.lean            |
      | M2 · M1 plus the files.sha256 line rewritten              |
      | M3 · intruder file lean/src/Intruso.lean                  |
      | M4 · Main.lean renamed to Main2.lean                      |
      | M5 · Main.lean deleted                                    |
      | M6 · CRLF in Main.lean                                    |

  @CA-ALP1.3 @TC013 @sobrevive
  Scenario Outline: verify-source.sh lets changed content through and says everything is the same
    Given the mutant "<mutant>"
    When I run tamnd's verify-source.sh
    Then it ends with exit 0 and prints «ok: lean/ is the same as the release»
    And the mutant ends up SURVIVED, as predicted
    And the evidence is in "evidence/TC013/TC013.json"
    But the sentence is false: the script only compares the list of names of the local lean/, never its content

    Examples:
      | mutant                                              |
      | M1 · Statements.lean with s.re = 1 / 3               |
      | M6 · CRLF in Main.lean                               |

  @CA-ALP1.4 @TC013 @sobrevive
  Scenario Outline: tamnd's CI does not see a rewritten manifest or an added file
    Given the mutant "<mutant>"
    When I run "sha256sum -c manifests/files.sha256" as SOURCE.md describes it
    Then it passes and the mutant ends up SURVIVED, as predicted
    And the evidence is in "evidence/TC013/TC013.json"
    But "<why>"

    Examples:
      | mutant                                          | why                                                                      |
      | M2 · M1 plus its files.sha256 line rewritten     | the manifest lives in the same repo: only one anchored outside catches it |
      | M3 · intruder file lean/src/Intruso.lean         | sha256sum -c only checks what it lists                                   |

  @CA-ALP1.5 @TC013 @cumple
  Scenario Outline: Each of tamnd's guards kills what the other lets through
    Given the mutant "<mutant>"
    When I run "<guard>"
    Then the mutant ends up KILLED, as predicted
    And the evidence is in "evidence/TC013/TC013.json"
    But tamnd's GitHub CI was not run: the command from its SOURCE.md was reproduced

    Examples:
      | mutant                          | guard              |
      | M1 · 1 / 2 changed to 1 / 3      | tamnd's CI         |
      | M2 · manifest rewritten          | verify-source.sh   |
      | M3 · intruder file               | verify-source.sh   |
      | M4 · Main.lean renamed           | both               |
      | M5 · Main.lean deleted           | both               |
      | M6 · CRLF in Main.lean           | tamnd's CI         |

  @CA-ALP1.6 @TC013 @cumple
  Scenario: Changing only the dates gives no false alarm
    Given mutant M7, which only changes the date of all of lean/
    When I run the three guards
    Then all three give PASS
    And the predictions end up 21 of 21 right
    And the evidence is in "evidence/TC013/TC013.json"
    But no survivor is an error in Alpöge's proof: the original and the copy are identical today
