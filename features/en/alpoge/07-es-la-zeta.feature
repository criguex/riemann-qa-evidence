# language: en
# Spanish original: features/alpoge/07-es-la-zeta.feature. Translated with AI assistance; if they differ, the Spanish original prevails.
# Pre-registration: prereg/TC023-alpoge-es-la-zeta.md (commit 1cf6e7f)
# Results: experiments/TC023/RESULTADOS.en.md
# Evidence: evidence/TC023/ (video in evidence/TC023/video/)

@HU-ALP-7 @alpoge @macmini
Feature: The Mathlib riemannZeta that Alpöge uses is the classical zeta
  As a reviewer of Alpöge's proof
  I want to pin down in Lean the identities that define ζ and the Dirichlet L-functions, and check their values against FLINT and Odlyzko
  So that I can rule out that the proof talks about another function with the same name

  Background:
    Given Lean version "4.33.1" and Mathlib at commit "0df444a", with the official cache
    And Cristian's Mac mini (Apple M2 Pro, 10 cores, 16 GB) with python-flint 0.9.0 in a venv
    And Odlyzko's table "evidence/A/zeros1.gz", with its SHA-256 checked before using it
    And the same independence guard and the same axiom rule as TC018
    And the receipt "evidence/TC023/TC023.run.json" says "cambios_sin_commit: true" because TC018's evidence was not yet committed

  @CA-ALP7.1 @TC023 @cumple
  Scenario Outline: Lean pins down the function
    When I compile "<theorem>" from source
    Then it compiles, passes the guard and uses only the standard axioms, as predicted
    And the evidence is in "evidence/TC023/lean.tsv"
    But this says nothing about the truth of RH

    Examples:
      | theorem                                                               |
      | L1 · modulus 1 is ζ                                                   |
      | L2 · L(χ, 1) ≠ 0 if χ ≠ 1                                             |
      | L3 · ζ is the series Σ n^(−s) on Re s > 1                             |
      | L4 · Euler product                                                    |
      | L5 · uniqueness: a single f differentiable on ℂ ∖ {1} agrees with the series |
      | L6 · ζ(2), ζ(4), ζ(0), ζ(−1), ζ(−2), residue and junk value at 1      |
      | L7 · trivial character: L(1_N, s) = ∏(1 − p^(−s))·ζ(s)                |

  @CA-ALP7.2 @TC023 @cumple
  Scenario Outline: FLINT and Odlyzko give the same numbers
    When I compare "<comparison>"
    Then I observe "<observed>", as predicted
    And the evidence is in "evidence/TC023/numeros.json"
    But that FLINT computes the same function as Mathlib is not proved in Lean

    Examples:
      | comparison                                             | observed                                                        |
      | F1 · ζ(2), ζ(4), ζ(0), ζ(−1), ζ(−2) against closed forms | the 5 balls overlap                                            |
      | F2 · truncated series at 4 points                      | the 4 differences stay under the tail bound                     |
      | F3 · first 100 zeros of zeros1                         | maximum difference 4.99·10⁻¹⁰                                   |
      | F4 · Dirichlet L of modulus ≤ 30                       | overlapping balls; the 248 non-principal L(χ, 1) without 0      |

  @CA-ALP7.3 @TC023 @cumple
  Scenario Outline: The planted traps die
    Given the mutant "<mutant>"
    When I run the comparator or Lean
    Then the verdict is KILLED, as predicted

    Examples:
      | mutant                                               |
      | MZ1 · riemannZeta 2 = π²/8 in Lean                   |
      | MZ2 · uniqueness without the differentiability hypothesis |
      | MZ3 · ζ(2) = π²/8 in the comparator                  |
      | MZ4 · zero 50 shifted by 10⁻⁶                        |

  @CA-ALP7.4 @TC023 @sobrevive
  Scenario: An error of 10⁻¹⁰ in the table gets past the comparator
    Given zero 50 of zeros1 shifted by 10⁻¹⁰
    When I compare it with FLINT
    Then the comparator says IGUAL and the mutant survives, as predicted
    But it is the limit of the table, which has 9 decimals: the comparator cannot see less than 5·10⁻¹⁰
