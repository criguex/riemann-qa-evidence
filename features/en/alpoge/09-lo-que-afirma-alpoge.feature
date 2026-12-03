# language: en
# Spanish original: features/alpoge/09-lo-que-afirma-alpoge.feature. Translated with AI assistance; if they differ, the Spanish original prevails.
# Source: https://alpo.ge/remark.pdf (SHA-256 3fc97784b71ddd44ff8aa0a177e99622a1c61b13cfa843a0989ee4a7a0cfeb8d)
# Unofficial translation: docs/alpoge/remark.es.md
# Review: docs/alpoge/REVISION-remark.md
# No pre-registration: it is a reading of the note against the evidence that already exists, not a new experiment.
# An AI did it (Claude Code, Opus 5.5) at Cristian Guerra's request. It is not a peer review or an independent reproduction.

@HU-ALP-NOTA @alpoge
Feature: What Alpöge claims in his note is split into measured, pending and not checkable
  As a reviewer of Alpöge's proof
  I want to set each claim in his note of Nov 20, 2026 against the evidence in the repo
  So that I know what we have already measured, what remains to be measured and what is out of our reach

  Background:
    Given the alpo.ge note "remark.pdf", 4 pages, with SHA-256 "3fc97784…eb8d", the same as in docs/CONTEXTO-ALPOGE.md
    And its unofficial translation in "docs/alpoge/remark.es.md"
    And the evidence of TC013, TC014, TC015, TC016, TC018, TC023, B0, B1-b, TC017-c, TC020, TC021-c2 and TC021-c3

  @A1 @no-comprobable
  Scenario: A1 · The Riemann hypothesis asks for optimal control over the primes and has guided mathematicians for 150 years
    Given that the note says it as context in the first paragraph
    When I look for a case in the repo that measures it
    Then there is none, and the figure of 150 years remains unconfirmed
    But not checkable does not mean false

  @A2 @TC013 @cumple
  Scenario: A2 · The proof is in the 14 parts that footnote 1 links to
    Given footnote 1, which links "lean.tar.gz.part01" to "part14"
    When I download the parts, join them and compute the hashes
    Then there are 14 parts and joined they give "lean.tar.gz" of 239,275,554 bytes with SHA-256 "9631b4f0…49c7fc"
    And the tree has 175,190 files, equal file by file to tamnd's manifest
    And the evidence is in "evidence/TC013/TC013.json" and in "docs/CONTEXTO-ALPOGE.md"
    But that the archive is the one linked says nothing about whether the proof is correct

  @A3 @TC018 @TC023 @cumple
  Scenario: A3 · What is proved is the Riemann hypothesis
    Given "Main.lean" with "theorem riemannHypothesis : RiemannHypothesis := rhOfAll", without premises
    When I check the statement with TC018's mutants and the zeta with TC023
    Then "RiemannHypothesis" is Mathlib's definition and "RiemannZetaZerosOnLine = RiemannHypothesis := rfl" compiles
    And changing 1/2 to 1/3 or removing «non-trivial» gives statements that Lean refutes
    And Mathlib's "riemannZeta" is the classical zeta, with the first 100 zeros within less than 4.99·10⁻¹⁰ of Odlyzko's table
    And the evidence is in "evidence/TC018-b/TC018.json", "evidence/TC023/lean.tsv" and "evidence/TC023/numeros.json"
    But this measures the statement, not the proof

  @A4 @B1 @TC017 @TC020 @TC021 @cumple
  Scenario: A4 · It is a proof: Lean accepts it in full
    Given that B1-b compiled all 175,187 modules with exit 0 and 0 "error:" lines
    And that TC017-c recomputed the axioms from the proofs: only "propext", "Classical.choice" and "Quot.sound"
    When con-leche, a checker written separately from Lean's kernel, checks the 5 theorems of "Main" and everything they use (TC021-c2, Dec 3)
    Then it accepts the 1,468,414 declarations, with exit code 0
    And with "--compare" it confirms that "Main" proves the 5 challenge statements with the same type, and rejects mutant M1 (TC021-c3)
    And the evidence is in "experiments/TC021-c/RESULTADOS-c2.md", "experiments/TC021-c/RESULTADOS-c3.md" and "evidence/TC021-c2/"
    But Comparator, nanoda and lean4lean still have no verdict because of memory (TC019-b2, TC021), and TC022's poisoned cache was not run
    But even if two checkers accept it, people have to check that the mathematics is correct

  @A5 @B1 @TC017 @TC018 @TC021 @cumple
  Scenario: A5 · The method resolves the generalized Riemann hypothesis
    Given that in Lean GRH is three of the author's definitions about Dirichlet L-functions, with no equivalent in Mathlib
    And that TC018 killed mutants M4 and M5 and found that the clause "(χ ≠ 1 ∨ s ≠ 1)" is mathematically redundant
    When I measure the three Dirichlet theorems of "Main.lean" like A4 and A7
    Then they compile, use only the three standard axioms and con-leche accepts them (TC021-c2)
    And they prove exactly their statements in "Statements.lean" (TC021-c3)
    And the evidence is in "evidence/TC018-b/TC018.json" and "experiments/TC021-c/RESULTADOS-c3.md"
    But the note says «GRH» without qualification, and what is in Lean is only for Dirichlet L-functions

  @A6 @no-comprobable
  Scenario: A6 · With more time he also expects the extended Riemann hypothesis
    Given that it is an expectation about the future
    When I read the five theorems of "experiments/TC018/entradas-alpoge/Main.lean"
    Then none is about a function other than ζ or the Dirichlet L-functions, which fits with it not being done
    But an expectation cannot be measured

  @A7 @TC015 @TC016 @TC017 @TC020 @cumple
  Scenario: A7 · The arguments are formalized without assumptions
    Given that the five theorems of "Main.lean" have no premises
    And that the two text scanners find 0 "sorry", "axiom" and "native_decide"
    But those scanners let 3 of 10 traps through and "CutCptCopy" creates declarations that are not in the text
    When I run "#print axioms" on the B1-b build and recompute the axioms of the whole environment from the proofs (TC017-c, Nov 30)
    Then the five theorems use only "propext", "Classical.choice" and "Quot.sound"
    And none of the project's 1,905,921 constants declares an axiom or depends on another one, including those that "CutCptCopy" creates
    And the evidence is in "evidence/TC017-c/" and "experiments/TC017/RESULTADOS.md"
    But the axioms say what the proof depends on, not whether the kernel checked it properly (TC021) or whether a trap at the bottom would be seen (TC020)

  @A8 @no-comprobable
  Scenario: A8 · Claude overtook him near the finish and he guided it up to the situation analogous to the toy model
    Given that it is about the process between the author and Claude
    When I look for a published record of that process
    Then there is none
    But not checkable does not mean false

  @A9 @no-comprobable
  Scenario: A9 · The method imitates Stepanov's multiplicity with a chain of theta lifts of length √X that Claude suggested
    Given that it is background mathematics and part of the process
    When I look for a case in the repo that measures it
    Then there is none, and whether the Lean tree has that chain remains unconfirmed
    But we do not evaluate the mathematics

  @A10 @no-comprobable
  Scenario: A10 · The argument has a huge amount of mathematics and will be massively simplified
    Given that it is an opinion and an expectation
    When I look for how to measure it
    Then there is no way
    But not checkable does not mean false

  @A11 @TC014 @cumple
  Scenario: A11 · The argument is incredibly long
    When I count the "lean/src" tree
    Then there are 175,187 ".lean" files, 17,374,215 lines and 1,061,425 declarations counted on the text
    And the 175,187 modules are in the import closure of "Main"
    And the evidence is in "evidence/TC014/TC014.json"
    But «incredibly» is a judgment; what was measured are the figures

  @A12 @B1 @TC017 @cumple
  Scenario: A12 · The formalization is finished
    Given that B0 compiled 2,014 modules without errors and that the text has no "sorry"
    When B1-b compiles the 175,187 modules and TC017-c recomputes the axioms of the whole environment
    Then it compiles in full, with 0 "error:" lines, and no constant depends on "sorryAx" or on a project axiom
    And the evidence is in "experiments/B1/RESULTADOS.md" and "experiments/TC017/RESULTADOS.md"
    But compiling with code 0 is not «proved»: here "sorry" and theorems of type False have already compiled

  @A13 @no-comprobable
  Scenario: A13 · It is routine to produce a huge, unreadable document with enough detail
    Given that this document is not published
    When I look for how to measure it
    Then there is no way
    But not checkable does not mean false

  @A14 @no-comprobable
  Scenario: A14 · The circumstances of the announcement: the Sunday, Dario, the restriction and the cynical view
    Given that they are internal facts and opinions without a public record
    When I check only the calendar
    Then Nov 15, 2026 was a Sunday and the «GRH» step of the timeline is from Monday the 16th
    But that only says the dates are consistent with each other, not that the rest is true

  @A15 @TC013 @TC014 @cumple
  Scenario: A15 · He decided to present only Lean
    Given that alpo.ge has the 14 parts and the note, without a paper
    When I compare the total number of files in the tree with the ".lean" files
    Then there are 175,190 files and 175,187 are ".lean"
    And the evidence is in "evidence/TC013/TC013.json", "evidence/TC014/TC014.json" and "experiments/TC013/tamnd/SOURCE.md"
    But exactly what the 3 remaining files are remains unconfirmed, and we cannot rule out a document that was not published

  @A16 @no-comprobable
  Scenario: A16 · The document reached more than 250,000 pages and Claude called it the GRH «book»
    Given that the document is not published
    When I look for how to measure it
    Then there is no way
    But not checkable does not mean false

  @A17 @no-comprobable
  Scenario: A17 · Opinions on OpenAI results: Ehrhart, Navier-Stokes and Siegel's argument
    Given that they are opinions and background mathematics outside this repo
    When I look for a case in the repo that measures them
    Then there is none
    But we do not judge those opinions

  @A18 @no-comprobable
  Scenario: A18 · He had a sign-only proof from Weil and Deligne with qN = M^k + R
    Given that it is background mathematics, with a sketch in footnote 3
    When I look for a case in the repo that measures it
    Then there is none, and whether it is formalized in the tree remains unconfirmed
    But we do not evaluate the mathematics

  @A19 @no-comprobable
  Scenario: A19 · With multiplicity 2 on O(2, n) and more theta lifts «we were going to win»
    Given that it is background mathematics and an appraisal of the moment
    When I look for how to measure it
    Then there is no way
    But we do not evaluate the mathematics

  @A20 @no-comprobable
  Scenario: A20 · He knows little about automorphic forms on higher-rank groups
    Given that it is a self-description
    When I look for how to measure it
    Then there is no way
    But not checkable does not mean false

  @A21 @no-comprobable
  Scenario: A21 · There may be suboptimal choices and short arguments will come; Behrend's trick will be unnecessary
    Given that they are expectations
    When I look for how to measure them
    Then there is no way
    But not checkable does not mean false

  @A22 @no-comprobable
  Scenario: A22 · Claude gave the timeline after an exhaustive search and it is approximate
    Given that there is no published history of git or of the conversations
    When I read the timeline in section 2
    Then it is not in date order: step 6 (10/8/26) comes after step 5 (10/20/26)
    But the author already warns that it is approximate and that he paraphrases a summary that «might not make any sense»

  @A23 @no-comprobable
  Scenario Outline: A23 · The 20 steps of the timeline
    Given the step "<step>" dated "<date>"
    When I look for a case in the repo that measures it
    Then there is none, and whether the Lean tree has a module for that step remains unconfirmed
    But we do not evaluate the mathematics

    Examples:
      | step                                                           | date      |
      | A23.1 · Stepanov determinant                                   | 10/6/26   |
      | A23.2 · D^p ≡ 0 on a CM curve; divisibility of D^a·θ(0)/Ω^a    | 10/9/26   |
      | A23.3 · qN = M^k + R with the «path» quadric                   | 10/19/26+ |
      | A23.4 · W(1_S) ≥ 0 with a determinant                          | 10/6/26+  |
      | A23.5 · Sum of Λ; Guinand-Weil sign                            | 10/20/26  |
      | A23.6 · W(1_(0,1] + (~X^η)·1_(0,1/X]) ≥ 0 gives > 1 − η        | 10/8/26   |
      | A23.7 · Determinants with GGP periods                          | 10/14/26  |
      | A23.8 · Iterated theta lifts, m of the order of √X             | 11/15/26  |
      | A23.9 · Chowla-Selberg, Weyl and the Siegel mass               | 11/15/26  |
      | A23.10 · Lower bound on the divisibility                       | 11/15/26  |
      | A23.11 · Iwasawa tower by analogy with F_(q^n)/F_q             | 10/6/26   |
      | A23.12 · Seesaw: Bessel period (Rallis)                        | 11/15/26  |
      | A23.13 · Bost's slope inequality                               | 10/6/26   |
      | A23.14 · «Cost» of each lift: 2/3 a priori                     | 11/15/26  |
      | A23.15 · Integral structure through the Hecke characters       | 11/15/26  |
      | A23.16 · Relative trace formula                                | 10/14/26  |
      | A23.17 · Classes in H^1 and weakening of Vandiver              | 11/15/26  |
      | A23.18 · Covolumes and congruences                             | 11/15/26  |
      | A23.19 · Iwasawa tower with Behrend                            | 10/19/26  |
      | A23.20 · GRH (the result is A5)                                | 11/16/26  |

  @A24 @no-comprobable
  Scenario: A24 · «The Lean should be enough to make everything clear»
    Given that establishing the result is A4, measured on Dec 3
    When I ask whether 17,374,215 lines make the argument clear to whoever reads it
    Then there is no way to measure it
    But not checkable does not mean false

  @A25 @no-comprobable
  Scenario: A25 · The weakening of Vandiver would imply the vanishing of several K-groups of ℤ
    Given that it is background mathematics, stated with doubts («I think», «maybe»)
    When I look for a case in the repo that measures it
    Then there is none
    But we do not evaluate the mathematics
