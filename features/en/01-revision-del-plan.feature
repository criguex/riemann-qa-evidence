# language: en
# Spanish original: features/01-revision-del-plan.feature. Translated with AI assistance; if they differ, the Spanish original prevails.
# Pre-registration: prereg/R0-revision-plan-externo.md (commit 1873f7f)
# Results: experiments/R0/RESULTADOS.en.md
# Evidence: evidence/R0/
# Full review of the plan: plan-externo/v1.0/REVISION.md

@HU-R0
Feature: The external plan's figures are reviewed before using it
  As a reviewer of the test plan that Cristian received
  I want to compare its figures with a rigorous computation and with Odlyzko's table
  So that I do not build tests that measure something else because of a misplaced figure

  Background:
    Given the plan "plan-externo/v1.0/riemann_hypothesis_test_suite.md" with SHA-256 "77622e2c1ce9badedcc7b67b183ab86e01942443eff4e68e8efef61e822c395c"
    And python-flint 0.9.0 (FLINT 3.6.0) with 128 bits, in a Linux cloud container
    And the receipt "evidence/R0/R0.run.json" says "cambios_sin_commit: true" because of the lean/ folder, which R0 does not use

  @CA-R0.1 @cumple
  Scenario Outline: Three of the four reviewed figures are wrong or badly framed
    Given that the plan says "<what the plan says>"
    When I measure it with FLINT
    Then I observe "<observed>"
    And the registered prediction holds
    And the conclusion is "<conclusion>"
    And the evidence is in "evidence/R0/R0.json"
    But this does not validate the rest of the plan or say anything about the Riemann hypothesis

    Examples:
      | what the plan says                                     | observed                                                                          | conclusion                                                           |
      | H1 · Lehmer pair with gap Δt ≈ 0.00018                  | gap 0.0376984977261401884 (± 6.8·10⁻²⁸)                                            | defect: the real gap is 209 times larger                             |
      | H2 · first million zeros in 0 < t ≤ 600,269.677         | γ of zero 10⁶ = 600,269.6770124449555…; N(600,269.677) = 999,999                   | defect: the interval leaves out the millionth zero by 1.24·10⁻⁵      |
      | H3 · Robin at 5040 as an equality boundary              | σ(5040) = 19,344 exceeds e^γ·5040·ln ln 5040 by 106.94                              | essentially correct, but not an equality: it is a strict violation   |
      | H4 · Re(ρₙ) = 0.5 ± 2⁻¹²⁸                               | 1000 of 1000 with exact real part ½ (radius 0)                                     | it does not describe what is computed: the uncertainty is in the imaginary part |

  @CA-R0.2 @cumple
  Scenario Outline: R0's comparators respond to synthetic data
    Given the control "<control>"
    When I run it
    Then it responds like this: "<observed>"
    And the evidence is in "evidence/R0/R0.json"
    But the controls test the comparator, not the plan's figures

    Examples:
      | control                                                      | observed                                        |
      | C1 · synthetic gaps 0.00018 and 0.0379                        | «plan correct» and «defect», as predicted       |
      | C2 · synthetic balls 0.5 ± 2⁻¹²⁸ and 0.5                      | «not exact» and «exact»                         |
      | C3 · e^γ changed to 1.70 and to 2.0                           | 12 failures (the first at 7560); 5040 satisfies |
      | C4 · Odlyzko's zeros 6709 and 6710 against FLINT              | 7.9·10⁻¹¹ and 1.35·10⁻⁹                         |

  @CA-R0.3 @medición
  Scenario: The plan's script misreports its own size
    Given the script that generates the plan
    When I run it
    Then it prints «16249 bytes»
    But the file is 16,273 bytes, because it counts characters before strip() and not bytes
    And it is recorded in "prereg/R0-revision-plan-externo.md" and "experiments/R0/RESULTADOS.md", without its own receipt in evidence/R0/
    # Observation seen before registering R0, not a hypothesis.
