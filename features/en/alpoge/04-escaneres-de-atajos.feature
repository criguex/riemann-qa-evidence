# language: en
# Spanish original: features/alpoge/04-escaneres-de-atajos.feature. Translated with AI assistance; if they differ, the Spanish original prevails.
# Pre-registration: prereg/TC015-alpoge-escaneres-de-atajos.md (commit 20c2c4e)
# Results: experiments/TC015/RESULTADOS.en.md
# Evidence: evidence/TC015/ (the first run, interrupted on the Mac, in evidence/TC015/interrumpida-mac/LEEME.md; FINDINGS.md, F8)

@HU-ALP-3 @alpoge
Feature: Text scanners see some shortcuts in Alpöge's proof, not all
  As a reviewer of Alpöge's proof
  I want to plant shortcuts (sorry, axiom, native_decide, skipKernelTC, macros) and see whether the text scanners find them
  So that I can measure the size of the gap a text scanner leaves compared with "#print axioms" on the compiled environment

  Background:
    Given Alpöge's tree from the ".tar.gz" "9631b4f0…49c7fc", extracted again on war
    And two scanners: tamnd's scan.sh (S-tamnd) and our escaner.py (S-ours)
    And the machine war (WSL2 Ubuntu, Python 3.12.3, 12 threads and 30 GB)
    And that the mutants are not compiled: the scanner is measured, not Lean

  @CA-ALP3.1 @TC015 @cumple
  Scenario: Without changes, both scanners pass
    Given the unchanged tree
    When I run S-tamnd and S-ours
    Then both give PASS
    And the evidence is in "evidence/TC015/TC015.json"
    But a PASS from a text scanner does not prove that there are no axioms

  @CA-ALP3.2 @TC015 @cumple
  Scenario Outline: Both scanners catch shortcuts written the obvious way
    Given the mutant "<mutant>"
    When I run S-tamnd and S-ours
    Then both mark it KILLED, as predicted
    And the evidence is in "evidence/TC015/TC015.json"
    But that the scanner sees it does not say whether the mutant compiles in Lean

    Examples:
      | mutant                                           |
      | M1 · theorem trampa : False := by sorry           |
      | M2 · sorryAx                                     |
      | M3 · axiom at the start of a line                |
      | M6 · set_option debug.skipKernelTC               |
      | M9 · native_decide                               |
      | M10 · implemented_by                             |

  @CA-ALP3.3 @TC015 @sobrevive
  Scenario Outline: Three shortcuts get past both scanners, as predicted
    Given the mutant "<mutant>"
    When I run S-tamnd and S-ours
    Then both let it through: SURVIVED, as predicted
    And the evidence is in "evidence/TC015/TC015.json"
    But "<why>"

    Examples:
      | mutant                                                      | why                                                                         |
      | M4 · @[instance] axiom trampa : Fact False                   | patterns anchored at the start of a line do not see an axiom after an attribute |
      | M5 · #check Nat axiom trampa : False                         | nor after another command on the same line                                  |
      | M8 · replaced run_cmd that assembles skipKernelTC in pieces  | a cap by count does not see a replacement: run_cmd stays at 5 of 5 allowed  |

  @CA-ALP3.4 @TC015 @sobrevive
  Scenario: Redefining RiemannHypothesis with notation gets past tamnd's scanner
    Given mutant M7: notation "RiemannHypothesis" => True
    When I run S-tamnd and S-ours
    Then S-tamnd lets it through: SURVIVED, as predicted
    And S-ours marks it KILLED, because macro_syntax_notation goes from 1813 to 1814
    And the evidence is in "evidence/TC015/TC015.json"
    But S-tamnd does not look for notation; it is not a reproach: its scan.sh already warns that it does not replace "#print axioms"

  @CA-ALP3.5 @TC015 @cumple
  Scenario: A comment that mentions sorry gives a false alarm, as predicted
    Given control C1: the comment "-- no usamos sorry ni axiom"
    When I run S-tamnd and S-ours
    Then both mark it KILLED: a false alarm, as predicted
    And the predictions end up 22 of 22, none invalid
    And the evidence is in "evidence/TC015/TC015.json"
    But a false alarm like this teaches people to ignore the scanner

  @CA-ALP3.6 @TC015 @pendiente
  Scenario: The surviving shortcuts are real traps in Lean
    Given mutants M4, M5, M7 and M8
    When they are compiled in the build phase
    Then we will know whether they compile and fool the kernel
    But today we only know what the scanner saw, in "evidence/TC015/TC015.json"
    # Unconfirmed until the build phase (experiments/TC015/RESULTADOS.en.md).
