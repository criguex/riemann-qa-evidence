# language: en
# Spanish original: features/alpoge/14-kernel-independiente.feature. Translated with AI assistance; if they differ, the Spanish original prevails.
# Pre-registration: prereg/TC021-alpoge-kernel-independiente.md (commit ef41bfd)
# Scripts: experiments/TC021/ (herramientas.sh, correr.sh on war, humo_macmini.sh)
# Evidence: none yet. Plan: docs/PLAN-fase-build.md

@HU-ALP-14 @alpoge @war
Feature: Kernels that did not compile Alpöge's proof accept it, and reject a mutated export
  As a reviewer of Alpöge's proof
  I want to export the closure of the 5 theorems of Main and replay it in nanoda, lean4lean and the Lean kernel
  So that I do not depend only on the kernel that compiled it

  Background:
    Given lean4export "v4.33.0", lean4lean "arena-v4.33.0" and nanoda "0da9f98", with Lean "v4.33.1" (there is no version for v4.33.1)
    And that only nanoda is independent of the Lean kernel: lean4lean is derived from it and uses the same export parser
    And that con-leche and con-ron are not used here: they come with later versions of Lean

  @CA-ALP14.1 @TC021 @pendiente
  Scenario: The three checkers reject the mutated fixture
    Given the export of "target : 0 = 0" and "wrong : True"
    When I replace the value of "target" with that of "wrong" using mutate_export.py
    Then nanoda, lean4lean and the Lean kernel accept the base and reject the mutant (0.95)

  @CA-ALP14.2 @TC021 @pendiente
  Scenario: The three checkers reject the mutated real export
    When I replace the value of "riemannHypothesis" with that of "LFunction_ne_zero_of_half_lt_re" in the export of Main
    Then all three reject it with a type error in "riemannHypothesis" (0.9)
    But a checker that accepts the mutant does not count as acceptance of the base

  @CA-ALP14.3 @TC021 @pendiente
  Scenario Outline: Each checker accepts the closure of the 5 theorems
    When I pass the export through "<checker>"
    Then it accepts it (<confidence>)
    But rejecting is not refuting: a rejection is investigated before concluding

    Examples:
      | checker                                    | confidence |
      | nanoda, with the axioms printed            | 0.75       |
      | lean4lean --import                         | 0.65       |
      | Lean kernel from the export                | 0.8        |

  @CA-ALP14.4 @TC021 @pendiente
  Scenario: leanchecker --fresh accepts Main
    When I run "leanchecker --fresh Main" on B1's .olean files
    Then it exits with 0 (0.75)

  @CA-ALP14.5 @TC021 @pendiente
  Scenario: The cost and the size are measured
    When each step finishes
    Then I publish the size of the export, the declarations each checker counts, the time and the RAM
    And no checker dies for lack of memory in WSL's 30 GB (0.6)
