# language: en
# Spanish original: features/08-reproducibilidad.feature. Translated with AI assistance; if they differ, the Spanish original prevails.
# Requirement: REQ-RH-005 · Reproducibility, traceability and fault injection (TRAZABILIDAD.md). Plan case: TC-012
# Pre-registration: prereg/TC012-reproducibilidad.md (commit ba7cc8d)
# Results: experiments/TC012/RESULTADOS.en.md (with two orchestrator updates about H3)
# Evidence: evidence/TC012/

@HU-05 @REQ-RH-005
Feature: verificar.py gives the same fingerprint on other interpreters, environments and on GitHub
  As someone who wants to repeat the audit without the author
  I want the fingerprint of the data to come out the same with another Python, another configuration and in CI
  So that «same result» means something and an environment change is not mistaken for a data change

  Background:
    Given the exported commit "e83723a8095f7dea4c81d99efc984d445d581d47" and its fingerprint "F6D7-A505-EE09"
    And a Linux x86_64 container

  @CA-05.16 @TC012 @cumple
  Scenario Outline: The fingerprint does not change with the interpreter or the environment
    When I run verificar.py with "<axis>"
    Then the fingerprint is "F6D7-A505-EE09" and the verdict is REPRODUCIBLE
    And the evidence is in "evidence/TC012/TC012.json"
    But only Linux x86_64 was run: nothing about ARM64, macOS or Windows

    Examples:
      | axis                                                     |
      | H1 · Python 3.13.18, 3.12.3 and 3.9.25, and a repeat       |
      | H2 · TZ=Asia/Tokyo and LC_ALL=C                           |
      | H2 · hash seeds 1, random and random                      |
      | H2 · a path with spaces and «ñ»                           |

  @CA-05.17 @TC012 @cumple
  Scenario: On GitHub Actions the three versions give the local fingerprint
    Given commit "e6a5acd" (runs 45620634639 and 45620643854)
    When CI runs verificar.py with Python 3.9.25 on ubuntu-24.04 and 3.12.16 and 3.13.18 on ubuntu-latest
    Then the fingerprint is "E746-4B52-7128" in all three, the same as the local one with Python 3.13.18
    And the three jobs end with code 0 and the misma-huella job passes
    And H3's verdict is REPRODUCIBLE, with a declared deviation
    And it is recorded in "experiments/TC012/RESULTADOS.md" (orchestrator update 2): there is no receipt in evidence/, because these are GitHub logs
    But H3 said «on ubuntu-latest»: Python 3.9 runs on ubuntu-24.04 because ubuntu-latest no longer ships it
    # Before G1 the verdict was partial: 3.9 did not run on GitHub (INFRA_ERROR) and 3.12 and 3.13 ended with code 1.

  @CA-05.18 @TC012 @cumple
  Scenario Outline: The reproducibility controls respond
    Given the control "<control>"
    When I run it
    Then I observe "<observed>"
    And the evidence is in "evidence/TC012/TC012.json"
    But the fingerprint is that of commit e83723a, not of the latest commit

    Examples:
      | control                                         | observed                                         |
      | C1 · one bit flipped in evidence/C/M3.json       | fingerprint A496-C22A-7E4E; receipts FALLA; exit 1 |
      | C2 · only the date of the files changes          | the same fingerprint F6D7-A505-EE09              |
      | C3 · comparator with equal and different fingerprints | REPRODUCIBLE and DIVERGE                    |
      | C4 · truly different interpreters                | three different sys.version strings              |

  @CA-05.19 @TC012 @cumple
  Scenario Outline: The comparison detects a fingerprint that depends on the environment
    Given the mutant "<mutant>"
    When I run the 9 cases
    Then "<observed>" and the mutant ends up KILLED
    And the evidence is in "evidence/TC012/TC012.json"
    But a mutant as strong as M2 is killed by any comparison between two runs

    Examples:
      | mutant                                         | observed                                    |
      | M1 · the fingerprint includes the Python version | only the interpreter axis diverges         |
      | M2 · the fingerprint includes the time          | the 9 runs give 9 different fingerprints    |
      | M3 · the fingerprint iterates an unsorted set   | the seed and interpreter axes diverge       |
      | M4 · the fingerprint includes the absolute path | only the path axis diverges                 |

  @CA-05.20 @TC012 @falla
  Scenario: With the hash seed fixed, the order of a set changed between Python versions
    Given mutant M3, with the prediction «with a fixed seed it would survive»
    When I run with PYTHONHASHSEED=0
    Then Python 3.9 gives a different fingerprint from 3.12 and 3.13
    And that part of the prediction failed
    And the evidence is in "evidence/TC012/TC012.json"
    But the cause was not investigated: unconfirmed

  @CA-05.21 @TC012 @sobrevive
  Scenario: A fingerprint that depends on the operating system is not seen here, as predicted
    Given mutant M5, with platform.system() in the fingerprint
    When I run the 9 cases, all on Linux
    Then a single fingerprint comes out and the mutant ends up SURVIVED, as predicted
    And the evidence is in "evidence/TC012/TC012.json"
    But it is a declared blind spot: closing it needs macOS and Windows, which are not run here
