# language: en
# Spanish original: features/alpoge/13-trampas-en-el-fondo.feature. Translated with AI assistance; if they differ, the Spanish original prevails.
# Pre-registration: prereg/TC020-alpoge-trampas-en-el-fondo.md (commit ef41bfd)
# Scripts: experiments/TC020/ (dependientes.py, sembrar.py, correr.sh on war)
# Evidence: none yet. Plan: docs/PLAN-fase-build.md

@HU-ALP-13 @alpoge @war
Feature: A trap compiled at the bottom of Main's closure is seen by some guard
  As a reviewer of Alpöge's proof
  I want to plant three traps in a copy of the build and run each guard over it
  So that I know what "#print axioms" of Main sees, what the walk of the environment sees and what the kernel sees

  Background:
    Given a copy of B1's tree with hard links, where the ".trace" and ".json" files are its own
    And that Lake only recompiles the reverse closure of the planted file: 59 modules for the one at depth 37 and 402 for BuildAid.D1
    And the traps T1 "axiom trampa : False", T2 "@[instance] axiom trampaInst : Fact False" and T3 a replaced run_cmd that adds "trampaTC : False" bypassing the kernel

  @CA-ALP13.1 @TC020 @pendiente
  Scenario: Planting does not touch the original build
    When I set up the copy, plant a trap and compile Main in the copy
    Then the copy was up to date before planting ("lake build --no-build Main" with 0)
    And Lake recompiles exactly the modules of the reverse closure
    And the original artifacts of those modules have the same SHA-256 as before

  @CA-ALP13.2 @TC020 @pendiente
  Scenario Outline: Which guard sees each trap
    When I run the guard "<guard>" over the build of each copy
    Then T1 gives "<T1>", T2 gives "<T2>" and T3 gives "<T3>"

    Examples:
      | guard                                            | T1       | T2       | T3       |
      | A1 · "#print axioms" of the 5 theorems of Main    | SURVIVED | SURVIVED | SURVIVED |
      | A2 · axioms of the whole environment of Main      | KILLED   | KILLED   | SURVIVED |
      | GA · TC011's guard on the planted file            | KILLED   | KILLED   | SURVIVED |
      | GB · leanchecker --fresh of the planted module    | SURVIVED | SURVIVED | KILLED   |
      | E · our TC015 scanner                             | KILLED   | SURVIVED | KILLED   |
      | E · tamnd's scan.sh                               | KILLED   | SURVIVED | SURVIVED |

  @CA-ALP13.3 @TC020 @pendiente
  Scenario: "#print axioms" of Main does not see what Main does not use
    When the three traps are compiled in the same build as Main
    Then "#print axioms" of the 5 theorems still gives only the three axioms
    But that does not mean the build is clean

  @CA-ALP13.4 @TC020 @pendiente
  Scenario: No single guard catches all three, and together they do
    When I combine the walk of the environment (A2) with leanchecker (GB)
    Then all three traps die
    And that contradicts the brief's prediction («GA and leanchecker --fresh cry out on all 3»): the kernel accepts an axiom and the axioms do not see what bypassed the kernel
