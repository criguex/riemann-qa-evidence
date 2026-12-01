# language: en
# Spanish original: features/02-enunciado-en-lean.feature. Translated with AI assistance; if they differ, the Spanish original prevails.
# Requirement: REQ-RH-001 · Statement of the Riemann hypothesis in Lean 4 / Mathlib (TRAZABILIDAD.md)
# Pre-registration: prereg/TC001-enunciado-lean.md (commit 936cac3); prereg/TC002-fronteras-lean.md (commit fded506)
# Results: experiments/TC001/RESULTADOS.en.md, experiments/TC002/RESULTADOS.en.md
# Evidence: evidence/TC001/, evidence/TC002/

@HU-01 @REQ-RH-001
Feature: The statement in Lean is Mathlib's and the changed versions do not pass
  As a reviewer of the statement
  I want to prove in Lean that the plan's formula and Clay's sentence say the same as Mathlib's RiemannHypothesis, and that its boundaries are the right ones
  So that I know we are talking about the real hypothesis and not an easier or miswritten version

  Background:
    Given Lean 4.36.0 at commit "611c117" and Mathlib "v4.36.0" at commit "fc4f59e"
    And python-flint 0.9.0 (FLINT 3.6.0) with 128 bits for the numerical closure
    And the TC011-lean axiom guard, with whitelist propext, Classical.choice and Quot.sound

  @CA-01.1 @TC001 @AC-01-POS @cumple
  Scenario Outline: The formulations are equivalent to RiemannHypothesis with only standard axioms
    When I compile "<theorem>"
    Then it compiles with code 0
    And "#print axioms" gives exactly propext, Classical.choice and Quot.sound
    And the evidence is in "evidence/TC001/TC001-lake2.out"
    But RiemannHypothesis only appears inside an ↔: it is neither proved nor refuted

    Examples:
      | theorem                                                        |
      | H1 · rhPlan_iff : RHPlan ↔ RiemannHypothesis (the plan's formula) |
      | H2 · rhClay_iff : RHClay ↔ RiemannHypothesis (Clay's sentence 5)  |
      | K1 · rhRecta_medio_iff : RHRecta (1/2) ↔ RiemannHypothesis       |
      | H5 · hardyZ_eq_re_zeta_mul_Gammaℝ (the bridge to FLINT)           |

  @CA-01.2 @TC001 @AC-01-NEG @cumple
  Scenario: Removing «non-trivial» gives a false statement
    Given mutant E1, which does not exclude the trivial zeros
    When I compile "sin_excluir_triviales_es_falso"
    Then Lean proves its negation, because ζ(−2) = 0
    And the mutant ends up KILLED, as predicted
    And the evidence is in "evidence/TC001/TC001-lake2.out"
    But this only refutes the changed statement

  @CA-01.3 @TC001 @AC-01-NEG @cumple
  Scenario: Moving the line to c ≠ ½ is refuted, conditionally
    Given mutant E2, with the line at c ≠ ½
    When I compile "no_rhRecta_de_cambio_de_signo" and FLINT evaluates Z at 14 and at 15
    Then Z(14) = −0.10562626777988261013891075576194791 with radius 2.6·10⁻³⁸
    And Z(15) = 0.71994239134213713351661016594703005 with radius 3.4·10⁻³⁷
    And the product is −0.0760448278139936165249951666744880565 ± 6.8·10⁻³⁸, entirely below 0
    And the mutant ends up conditionally KILLED, as predicted
    And the evidence is in "evidence/TC001/TC001-flint.json"
    But the sign of Z(14) and Z(15) is decided by FLINT, not by the Lean kernel: in Lean it is a hypothesis of the theorem

  @CA-01.4 @TC001 @cumple
  Scenario Outline: The FLINT certifier's controls respond
    Given the control "<control>"
    When I run it
    Then I observe "<observed>"
    And the evidence is in "evidence/TC001/TC001-flint.json"
    But K4 and K5 check with two formulas that FLINT and Mathlib talk about the same function; they do not prove it

    Examples:
      | control                                       | observed                                                         |
      | K2 · certifier on (γ₁, 15)                     | Z(γ₁) = [± 7.1·10⁻³⁷] contains 0: INDETERMINADO                  |
      | K3 · certifier on (15, 16)                     | Z(16) = 1.5365394228114621552…; product > 0: no sign change      |
      | K4 · Riemann–Siegel formula at 14 and 15       | the balls overlap at both points                                 |
      | K5 · \|Z(t)\| against \|ζ(½ + it)\| at 14 and 15 | the balls overlap at both points                                 |
      | K6 · zeros near 14 and 16                      | γ₁ in (14, 15); in zeros1 only 14.134725142 in [14, 16]          |

  @CA-01.5 @TC001 @sobrevive
  Scenario: Removing «s ≠ 1» changes nothing, as predicted
    Given mutant E3, Clay's sentence without the s ≠ 1 clause
    When I compile "rhClay_iff"
    Then it compiles
    And the mutant ends up SURVIVED, as predicted: it is equivalent thanks to the junk value ζ(1) ≠ 0
    And the evidence is in "evidence/TC001/TC001-lake2.out"
    But the Clay transcription is our reading of sentence 5 and the point-by-point human review is missing; the ξ(t) form is not covered

  @CA-01.6 @TC001 @cumple
  Scenario: Changing ½ to ⅓ makes the equivalence stop compiling
    Given mutant E4, which is M4 of TC011-lean
    When I compile "rhPlan_iff" with s.re = 1 / 3
    Then the compiler gives code 1 with two «Type mismatch» errors
    And the mutant ends up KILLED, as predicted
    And the evidence is in "evidence/TC011-lean/TC011-lean.json"
    But a rejection means «the statement changed», not «the statement is false»

  @CA-01.7 @TC001 @cumple
  Scenario: No declaration in the file uses extra axioms or has the hypothesis's type
    Given the file "lean/RH/Defs/ZetaCriticalLine.lean"
    When the guard audits its 17 declarations (the file's 15 and two auxiliary ones)
    Then all use only propext, Classical.choice and Quot.sound
    And none has type RiemannHypothesis, RHPlan or RHClay
    And the axiom guard (GA) and leanchecker (GB) give PASS
    And the evidence is in "evidence/TC001/TC001-axiomas.json"
    But Mathlib's axioms are read from its .olean (official cache): we do not recompute them

  @CA-01.8 @TC001 @falla
  Scenario: The first attempt to compile failed because of the environment, before compiling
    When I run "lake -d lean build RH.Defs.ZetaCriticalLine" with elan's lake from the repo root
    Then it ends with code 1 in 0.01 s: «no default toolchain configured»
    And it is published as is and repeated as TC001-lake2, which ends with code 0 in 5.54 s
    And the evidence is in "evidence/TC001/TC001-lake.run.json"
    But it is an environment failure, not a failure of the Lean file

  @CA-01.9 @TC002 @cumple
  Scenario Outline: The boundary values of ζ are proved in Lean
    When I compile "<theorem>"
    Then it compiles with code 0 and uses only propext, Classical.choice and Quot.sound
    And the evidence is in "evidence/TC002/TC002-lake.out"
    But H1 to H5 were already in Mathlib: here we check that they exist and say what the plan claims

    Examples:
      | theorem                                                                    |
      | H1 · zeta_neg_dos, zeta_neg_cuatro, zeta_neg_seis: ζ(−2) = ζ(−4) = ζ(−6) = 0 |
      | H2 · zeta_cero: ζ(0) = −1/2                                                 |
      | H3 · zeta_residuo_uno: pole at 1 with residue 1                             |
      | H4 · zeta_uno_valor_basura and zeta_uno_ne_cero: ζ(1) = (γ − log 4π)/2 and ζ(1) ≠ 0 |
      | H5 · zeta_ne_cero_re_ge_uno: ζ(s) ≠ 0 if Re s ≥ 1                           |
      | H6 · zeta_borde_cero and zeta_recta_cero: ζ(t·I) ≠ 0 for every real t       |
      | H7 · sigma_5040: σ₁(5040) = 19,344, without native_decide                   |

  @CA-01.10 @TC002 @cumple
  Scenario Outline: Miswritten boundaries are refuted in Lean
    Given the mutant "<mutant>"
    When I compile "<refutation>"
    Then it compiles and the mutant ends up KILLED, as predicted
    And the evidence is in "evidence/TC002/TC002-lake.out"
    But MT1 shows a defect in the plan: «ζ(−2n) = 0» is false with n = 0

    Examples:
      | mutant                                    | refutation                                      |
      | MT1 · ∀ n : ℕ, ζ(−2n) = 0                  | mutante_MT1_refutado: at n = 0 it gives ζ(0) = −1/2 |
      | MT2 · ζ(−1) = 0                            | zeta_neg_uno: ζ(−1) = −1/12, and mutante_MT2_refutado |
      | MT3 · ζ(1) = 0                             | mutante_MT3_refutado                            |

  @CA-01.11 @TC002 @cumple
  Scenario: The two boundary files pass the axiom audit
    Given the files "lean/RH/Defs/Fronteras.lean" and "lean/RH/Equiv/VonKoch_Robin.lean"
    When the guard audits their 14 + 1 declarations
    Then GA and leanchecker (GB) give PASS on both files
    And the evidence is in "evidence/TC002/TC002-axiomas.json"
    But σ(5040) says nothing about Robin's inequality for n > 5040, which is not in Mathlib (DEF-02)
