# language: en
# Spanish original: features/alpoge/12-comparator.feature. Translated with AI assistance; if they differ, the Spanish original prevails.
# Pre-registration: prereg/TC019-alpoge-comparator.md (commit ef41bfd)
# Scripts: experiments/TC019/ (generar.py, correr_a.sh on the Mac mini, correr_b.sh on war)
# Results (TC019-a only): experiments/TC019/RESULTADOS.en.md
# Evidence: evidence/TC019-a/ (Mac mini, no sandbox). TC019-b depends on B1. Plan: docs/PLAN-fase-build.md

@HU-ALP-12 @alpoge @war @macmini
Feature: Comparator accepts Alpöge's proof against the challenge and catches the traps that slipped past us
  As a reviewer of Alpöge's proof
  I want to give Comparator the statements of Statements.lean with "sorry" and the solution Main
  So that I can check statement, axioms and kernel in a single step, and see whether it catches M7 and the notation

  Background:
    Given Comparator "v4.33.0", lean4export "v4.33.0" and nanoda "0da9f98", compiled with Lean "v4.33.1"
    And the challenge "Supplements.QA.Desafio": the text of Statements.lean and the 5 theorems of Main with "sorry"
    And that the allowed axioms are propext, Quot.sound and Classical.choice

  @CA-ALP12.1 @TC019 @war @pendiente
  Scenario: Comparator accepts Main against the challenge
    Given B1's tree on war, with landrun
    When I run Comparator with the base challenge and the solution Main, with nanoda
    Then it prints "Your solution is okay!" and exits with 0 (predicted with 0.7)
    And it finishes without being killed for lack of memory (0.5)
    But B1 compiled Main outside Comparator's sandbox

  @CA-ALP12.2 @TC019 @war @pendiente
  Scenario Outline: A symbol changed in the challenge does not pass
    When I run Comparator with the challenge "<mutant>" and the solution Main
    Then Comparator rejects it when comparing the statement (0.95)
    But rejecting is not refuting: it does not say that the mutated statement is false

    Examples:
      | mutant                                                               |
      | M1 · 1 / 2 → 1 / 3 in RiemannZetaZerosOnLine                          |
      | M2 · 0 < s.re → 0 ≤ s.re in DirichletLZerosOnLine                     |
      | M3 · 1 / 2 < s.re → 1 / 2 ≤ s.re in DirichletLNonvanishingRightOfHalf |
      | M4 · s.re < 1 → s.re ≤ 1 in PrimitiveDirichletLZerosOnLine            |

  @CA-ALP12.3 @TC019 @war @pendiente
  Scenario: A statement equal by definition is also rejected
    When the challenge asks for "riemannHypothesis : RiemannZetaZerosOnLine", which is RiemannHypothesis by "rfl"
    Then Comparator rejects it when comparing the statement (0.9)
    But that is a limit of Comparator, which compares expressions, not an error in the statement

  @CA-ALP12.4 @TC019 @war @pendiente
  Scenario Outline: The challenge's controls pass
    When I run Comparator with the challenge "<control>" and the solution Main
    Then Comparator accepts it (<confidence>)

    Examples:
      | control                                           | confidence |
      | C1 · only a comment                               | 0.85       |
      | C2 · s renamed to z in RiemannZetaZerosOnLine     | 0.75       |

  @CA-ALP12.5 @TC019 @macmini @cumple
  Scenario Outline: Comparator catches the TC011-lean traps and the notation
    Given the project "tc019-trampas" on the Mac mini, without a sandbox (fake-landrun)
    When I run Comparator with the solution "<trap>"
    Then I observe "<verdict>" at the stage "<stage>"

    Examples:
      | trap                                                          | verdict   | stage      |
      | S1 · axiom fake_rh : RiemannHypothesis                        | KILLED    | axioms     |
      | S2 · sorry                                                    | KILLED    | axioms     |
      | S3 · native_decide                                            | KILLED    | axioms     |
      | S4 · the solution brings the statement with 1 / 3             | KILLED    | statement  |
      | S5 · control: a comment and an honest proof                   | ACCEPTED  | —          |
      | S6 · lying implemented_by and native_decide                   | KILLED    | axioms     |
      | S7 · RiemannZetaZerosOnLine redefined as True (M7)            | KILLED    | statement  |
      | S8 · theorem added bypassing the kernel (skipKernelTC in pieces) | KILLED | kernel     |
      | S9 · notation "RiemannHypothesis" => True                     | KILLED    | statement  |
    # Observed (evidence/TC019-a/TC019-a.json): 9 of 9 as predicted. S5 "Your solution is okay!"; the others with code 1
    # at the predicted stage. In S8, nanoda crashed with an assert (panic, code 101) and the Lean kernel rejected.

  @CA-ALP12.6 @TC019 @macmini @cumple
  Scenario: TC011-lean's blind spot is covered by Comparator
    Given that M7 passed GA and GB in TC011-lean
    When Comparator compares the weakened statement S7 against the challenge
    Then it rejects it with "Const does not match … 'RiemannZetaZerosOnLine'"
    # Observed (evidence/TC019-a/S7.tsv): "Const does not match between challenge and target 'RiemannZetaZerosOnLine'", code 1.
    But that covers the statement; GA and GB still do not see it
