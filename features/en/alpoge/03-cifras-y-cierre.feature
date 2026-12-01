# language: en
# Spanish original: features/alpoge/03-cifras-y-cierre.feature. Translated with AI assistance; if they differ, the Spanish original prevails.
# Pre-registration: prereg/TC014-alpoge-cifras-y-cierre-de-imports.md (commit be3942f)
# Results: experiments/TC014/RESULTADOS.en.md
# Evidence: evidence/TC014/

@HU-ALP-2 @alpoge
Feature: The published figures of Alpöge's proof match and the whole archive is on Main's path
  As a reviewer of Alpöge's proof
  I want to count files, lines and declarations and compute which modules Main really imports
  So that I know which part of the archive must be audited and whether the press figures are true

  Background:
    Given the lean/src tree extracted from alpo.ge's "lean.tar.gz" (SHA-256 "9631b4f0…49c7fc")
    And Cristian's MacBook Pro (macOS 26.6.2 arm64, Python 3.14.7)
    And the receipt "evidence/TC014/TC014.run.json" says "cambios_sin_commit: true" because of uncommitted TC013 and TC016 evidence; cierre.py was committed

  @CA-ALP2.1 @TC014 @cumple
  Scenario Outline: The figures and the imports match
    When I check "<hypothesis>"
    Then I observe "<observed>" and the verdict is PASS
    And the evidence is in "evidence/TC014/TC014.json"
    But the declarations are a textual count, not the count of the compiled environment

    Examples:
      | hypothesis                                                | observed                                      |
      | H1 · 175,187 .lean files and 17,374,215 lines              | 175,187 and 17,374,215                        |
      | H2 · between 0.9 M and 1.2 M declarations                  | 1,061,425                                     |
      | H3 · 0 unresolved imports                                  | 0; external ones used: Mathlib, Lean and Batteries |
      | H5 · CutCptCopy is in the closure of Main                  | yes                                           |

  @CA-ALP2.2 @TC014 @falla
  Scenario: It was predicted that there were modules Main does not use, and there are none
    Given prediction H4: the import closure from Main has fewer than 175,187 modules
    When I compute the closure from Main
    Then the closure has 175,187 modules and 0 are left out
    And the prediction failed
    And the evidence is in "evidence/TC014/TC014.json"
    But the import closure is not the dependency closure of the declarations: an imported module may contribute nothing to the theorem

  @CA-ALP2.3 @TC014 @cumple
  Scenario Outline: The closure tool sees the changes
    Given the control "<control>"
    When I compute the closure
    Then it gives "<observed>", as expected
    And the evidence is in "evidence/TC014/TC014.json"
    But C2 and C3 were done by changing in memory the import list of Main, not on a copy of the tree as the pre-registration said: they test the computation, not the reading of the file

    Examples:
      | control                                                 | observed                                       |
      | C1 · synthetic tree of 6 modules                         | closure from A = {A, B, C, D}; 1 unresolved    |
      | C2 · without import Supplements.Kernels.MainTheoremsAll  | closure = {Main, Statements}                   |
      | C3 · with import Supplements.NoExiste                    | 1 more unresolved                              |

  @CA-ALP2.4 @TC014 @pendiente
  Scenario: The figure of declarations checked by nanoda
    Given the third-party figure «1,484,729 declarations checked by nanoda» (Waterloo)
    When there is a build
    Then it can be checked
    But today it has no receipt: it is not in evidence/TC014/
    # Still INCONCLUSIVE without a build (experiments/TC014/RESULTADOS.en.md).
