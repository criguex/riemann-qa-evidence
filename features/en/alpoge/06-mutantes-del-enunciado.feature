# language: en
# Spanish original: features/alpoge/06-mutantes-del-enunciado.feature. Translated with AI assistance; if they differ, the Spanish original prevails.
# Pre-registration: prereg/TC018-alpoge-mutantes-del-enunciado.md (commit 1cf6e7f); M3d: prereg/TC018-m3-caso-N-mayor-que-1.md (commit 92bd255)
# Results: experiments/TC018/RESULTADOS.en.md; M3d: experiments/TC018-m3/RESULTADOS.en.md
# Evidence: evidence/TC018-b/ (the good one) and evidence/TC018/ (the one that crashed in the summary); videos in evidence/TC018/video/; M3d: evidence/TC018-m3/ (video in evidence/TC018-m3/video/)

@HU-ALP-6 @alpoge @macmini
Feature: Each symbol of Alpöge's statement does work, or we know which one is redundant
  As a reviewer of Alpöge's proof
  I want to change one symbol of each statement in Statements.lean and ask Lean to refute the mutant
  So that I know whether the statement says what it seems to, without depending on the proof that proves it

  Background:
    Given Alpöge's "Statements.lean", copied byte for byte (SHA-256 "79ef7ca7…47bf", equal to tamnd's manifest 54f24d40)
    And Lean version "4.33.1" and Mathlib at commit "0df444a", with the official cache
    And Cristian's Mac mini (Apple M2 Pro, 10 cores, 16 GB, Darwin 25.2.0)
    And a guard that fails if a bridge theorem depends on "rhOfAll", "allChi", "claimAll" or "critAll", or on a module outside Mathlib and the project
    And that each bridge theorem only counts if its "#print axioms" is propext, Classical.choice and Quot.sound
    And that Hardy's Z function was copied from Mathlib v4.36.0, because 0df444a does not include it

  @CA-ALP6.1 @TC018 @cumple
  Scenario Outline: The controls respond
    When I run the control "<control>"
    Then I observe "<observed>", as predicted
    And the evidence is in "evidence/TC018-b/TC018.json"
    But a control that passes says nothing about Alpöge's proof

    Examples:
      | control                                                         | observed                                                          |
      | C0 · the original Statements.lean compiles                      | exit 0 (Statements in 90 s) and the 5 hashes equal to tamnd's     |
      | C1 · RiemannZetaZerosOnLine = RiemannHypothesis := rfl          | compiles, guard OK, standard axioms                               |
      | C2 · the guard sees the decoys                                  | C2a, C2b, C2c and the original guard fail; control C2e passes     |
      | C3 · the manifest versions are Alpöge's                         | the 9 packages match                                              |
      | K-EQ · 1 / 2 changed to 2⁻¹                                     | EQUIVALENT                                                        |

  @CA-ALP6.2 @TC018 @cumple
  Scenario: M2 · Without «non-trivial» the statement is false
    Given mutant M2 of "RiemannZetaZerosOnLine" without the trivial-zeros clause
    When I ask Lean to prove its negation
    Then Lean proves it with ζ(−2) = 0 ("m2_refutado")
    And the verdict is KILLED, as predicted

  @CA-ALP6.3 @TC018 @cumple
  Scenario: M4 · With 0 ≤ Re s the Dirichlet statement is false
    Given mutant M4 of "DirichletLZerosOnLine" with "0 ≤ s.re"
    When I ask Lean to prove its negation with N = 2, trivial χ and s = 0
    Then Lean proves it because the Euler factor (1 − 2^(−s)) vanishes at s = 0 ("m4_refutado")
    And the verdict is KILLED, as predicted
    But this also shows that "0 < s.re" does do work: the statement includes non-primitive characters

  @CA-ALP6.4 @TC018 @cumple
  Scenario Outline: The moved line and the ½ edge fall to a zero that FLINT certifies
    Given the mutant "<mutant>"
    When Lean proves "if Z(14)·Z(15) < 0, the mutant is false"
    And FLINT gives Z(14) = −0.10562626777988… and Z(15) = 0.71994239134213…, with the product entirely below 0 at 128 bits
    Then the verdict is conditionally KILLED, as predicted
    But the sign of Z is decided by FLINT, not by the Lean kernel

    Examples:
      | mutant                                                    |
      | M1 · RiemannZetaZerosOnLine with s.re = 1 / 3             |
      | M5 · DirichletLNonvanishingRightOfHalf with 1 / 2 ≤ s.re  |

  # Status as of 2026-11-25 (night): EQUIVALENT proved in Lean (TC018-m3, evidence/TC018-m3/TC018-m3.json).
  # In TC018-b the case N ≥ 2 had been left UNDECIDED in Lean, as predicted at the time.
  @CA-ALP6.5 @TC018 @TC018-m3 @cumple @equivalente
  Scenario: M3 · Removing (χ ≠ 1 ∨ s ≠ 1) only touches a junk value, and that value is never 0
    Given mutant M3 of "DirichletLNonvanishingRightOfHalf" without "(χ ≠ 1 ∨ s ≠ 1)"
    When I ask Lean to compare it with the original
    Then Lean proves "M3 ↔ (original ∧ ∀ N, LFunction (1 : DirichletCharacter ℂ N) 1 ≠ 0)"
    And Lean proves the case N = 1, which is ζ(1) ≠ 0
    And in TC018-b the case N ≥ 2 was left UNDECIDED in Lean, as predicted at the time
    And FLINT, via the limit that defines that value in Mathlib, gives it as different from 0 for N = 1 to 30 (added without a prediction)
    And in TC018-m3 Lean computes the junk value for every N and proves that it is positive for N ≥ 2, as predicted
    And Lean proves "M3 ↔ original" (m3_equivalente) with only propext, Classical.choice and Quot.sound
    And the evidence is in "evidence/TC018-m3/TC018-m3.run.json", with code 0 and 3 of 3 rows as predicted
    But the value depends on Mathlib 0df444a's x/0 = 0 convention, not on the L-function

  @CA-ALP6.6 @TC018 @falla
  Scenario: The first run crashed in the summary
    Given the registered run "TC018"
    When all the Lean and FLINT steps end with the expected code
    Then "resumen.py" crashes with "ValueError" because a tuple lost its "False" in a text replacement
    And the receipt "evidence/TC018/TC018.run.json" ends up with code 1 and "resultados_faltantes"
    And the run is repeated as "TC018-b" with a new script, without touching the first one
    But check 2 of "verificar.py" will fail because of that receipt until Cristian decides what to do
