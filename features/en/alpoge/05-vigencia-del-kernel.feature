# language: en
# Spanish original: features/alpoge/05-vigencia-del-kernel.feature. Translated with AI assistance; if they differ, the Spanish original prevails.
# Pre-registration: prereg/TC016-alpoge-vigencia-del-kernel.md (commit be3942f)
# Results: experiments/TC016/RESULTADOS.en.md
# Evidence: evidence/TC016/

@HU-ALP-4 @alpoge
Feature: The Lean kernel that accepted Alpöge's proof has the known soundness patches
  As a reviewer of Alpöge's proof
  I want to compare Lean's src/kernel tree across versions
  So that I know whether the kernel that accepted the proof (v4.33.1) had a hole that was already fixed

  Background:
    Given GitHub's public API for leanprover/lean4, queried with gh from Cristian's MacBook Pro
    And the receipt "evidence/TC016/TC016.run.json" says "cambios_sin_commit: true" because of TC013's evidence; correr.sh was committed

  @CA-ALP4.1 @TC016 @cumple
  Scenario Outline: v4.33.1 and v4.34.x have the same kernel
    When I read the src/kernel tree of tag "<tag>"
    Then it starts with "<tree>"
    And the evidence is in "evidence/TC016/TC016.out"
    But this does not say that kernel v4.33.1 has no bugs: only that it has the known patches up to v4.36.0

    Examples:
      | tag                            | tree     |
      | H1 · v4.33.1 (Alpöge's)         | 636837af |
      | H2 · v4.34.0                    | 636837af |
      | H2 · v4.34.1                    | 636837af |

  @CA-ALP4.2 @TC016 @cumple
  Scenario: The method sees the difference between v4.33.0 and v4.33.1
    Given control C1
    When I compare the src/kernel tree of v4.33.0 with that of v4.33.1
    Then they are different: "2de8c537…" against "636837af…"
    And the method does see the patches
    And the evidence is in "evidence/TC016/TC016.out"
    But it says nothing about the independent kernels (nanoda, con-leche, con-ron)

  @CA-ALP4.3 @TC016 @medición
  Scenario Outline: Three changes to the kernel after v4.33.1, none about soundness according to its title
    Given commit "<commit>" from <date>
    When I read its title: "<title>"
    Then I classify it as "<class>"
    And the evidence is in "evidence/TC016/TC016.out"
    But the classification comes from the title, not from reading the diff: it remains unconfirmed

    Examples:
      | commit   | date       | title                                                                           | class                                                              |
      | 8af42c4e | 2026-08-25 | fix: correct lean_kernel_diag_is_enabled declaration to match generated C (#14886) | a C declaration                                             |
      | 2a7175c7 | 2026-08-28 | feat: remove deprecated in-kernel native reduction (#14953)                     | removing native reduction from the kernel: a risk for the build phase |
      | f03441b0 | 2026-09-22 | chore: remove unreachable C++ code (#15268)                                     | removing dead code                                                 |
