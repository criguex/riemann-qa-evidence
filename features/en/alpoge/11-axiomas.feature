# language: en
# Spanish original: features/alpoge/11-axiomas.feature. Translated with AI assistance; if they differ, the Spanish original prevails.
# Pre-registration: prereg/TC017-alpoge-axiomas.md (commit ef41bfd); Mac mini repeat: prereg/TC017-b-macmini-nombres-de-archivo.md (commit 9e255c2)
# Repeats on war: prereg/TC017-b-war-axiomas-entorno-lineal.md (commit ce4e6b5) and prereg/TC017-c-war-nombres-de-modulo.md (commit 8866638)
# Scripts: experiments/TC017/ (correr.sh, correr_b.sh and correr_c.sh on war; correr_macmini.sh and correr_macmini_b.sh on the Mac mini)
# Results: experiments/TC017/RESULTADOS.en.md
# Evidence: evidence/TC017-c/ (war; this one counts), evidence/TC017/ and evidence/TC017-b/ (war, A2 stopped in both), evidence/TC017-macmini-b/ (Mac mini). Plan: docs/PLAN-fase-build.md

@HU-ALP-11 @alpoge @war @macmini
Feature: Alpöge's proof uses only the three standard axioms, and nothing in the project depends on another one
  As a reviewer of Alpöge's proof
  I want the axioms of the 5 theorems of Main and of each constant of the environment, recomputed from the bodies
  So that I do not depend on the list that each .olean stores, which is what "#print axioms" reads

  Background:
    Given B1's full build on war: Lean "v4.33.1", Mathlib "0df444a" from the cache and the 175,187 modules compiled from source
    And that B1 ended with H1 and H2 PASS
    And the tool "axiomas-entorno", which imports Main and recomputes the axioms of each constant without using "exportedAxiomsExt"
    And that the allowed axioms are propext, Classical.choice and Quot.sound

  @CA-ALP11.1 @TC017 @cumple
  Scenario: "#print axioms" of the 5 theorems gives the three axioms
    When I run "#print axioms" of the 5 theorems of Main
    Then each depends exactly on propext, Classical.choice and Quot.sound (predicted with 0.85)
    And any other axiom is a finding about the proof
    # Observed (evidence/TC017-c/a1_print_axioms.tsv): all 5, [propext, Classical.choice, Quot.sound]. The same in TC017 and TC017-b.
    But "#print axioms" does not say whether the kernel checked the proof properly

  @CA-ALP11.2 @TC017 @cumple
  Scenario: The recomputed axioms match "#print axioms"
    When I recompute the axioms of the 5 theorems by walking their bodies
    Then they are the same as what "#print axioms" gives (0.9)
    # Observed (evidence/TC017-c/a2.json): recomputed = collectAxioms = #print axioms for all 5. Closure of each:
    # from 1,478,211 to 1,478,224 constants.

  @CA-ALP11.3 @TC017 @cumple
  Scenario: Nothing in the project declares an axiom or depends on a disallowed one
    When I walk the whole environment of Main
    Then there is no "axiom" constant in a project module (0.95)
    And no project constant depends on a disallowed axiom (0.85)
    And the axioms outside the project are the same as in the "import Statements" environment (0.85)
    # Observed (evidence/TC017-c/a2.json): 15 axioms in the environment, all from Init and the same 15 as in "import Statements";
    # 0 from the project. The only disallowed ones with dependents are lcProof (260: 198 from the core, 62 from libraries) and
    # Lean.trustCompiler (4, from the core): 0 from the project. sorryAx, Lean.ofReduceBool and Lean.ofReduceNat: 0 dependents.
    # No axiom with the pattern ".native_decide.ax_". The project's 1,905,921 constants use only subsets of the three.
    But in Lean itself there are constants that depend on lcProof and Lean.trustCompiler: that was already seen before registering

  @CA-ALP11.4 @TC017 @cumple
  Scenario: The lists each .olean stores do not hide a disallowed axiom
    When I compare the stored list of each imported constant with the recomputed one
    Then the ones that differ are all lists that lack allowed axioms (0.8)
    And none differs in a disallowed axiom
    # Observed: 2,602,348 lists compared, 2,207 different, all 2,207 because the stored one lacks allowed axioms;
    # 0 with an axiom that is not recomputed and 0 differing in a disallowed one. The first 200 are from Init (165) and Std (35).

  @CA-ALP11.5 @TC017 @cumple
  Scenario: The declarations that cpt_copy_thms creates are counted and use the three axioms
    Given that CutMainCpt.lean declares by hand 24 theorems ending in "Cpt" and on its last line calls "cpt_copy_thms"
    When I count the constants of CutMainCpt that end in "Cpt"
    Then they are 24 plus the N from the line "copied N declarations" in B1's log (0.7)
    And all use only the three axioms (0.9)
    And some are in the closure of the 5 theorems (0.85)
    # Observed: 45 = 24 + 21 ("copied 21 declarations" in the B1-b log). The module's 82 constants: 82 with propext,
    # 75 with Classical.choice and Quot.sound, none with another. 29 of the 45 are in the closure of the 5 theorems.

  @CA-ALP11.6 @TC017 @macmini @falla
  Scenario: The Mathlib cache and our own build give the same recomputed axioms
    Given TC018's copy (cache) and TC022a's (source), with "import Statements"
    When I recompute the axioms of each constant in both
    Then they agree in all common constants, including the 4 TC022a declarations with a different proof (0.9)
    # Observed (evidence/TC017-macmini-b/TC017-macmini.json): FAILS by the rule. Of 771,134 common constants, one has
    # different axioms: the private auxiliary lemma "MonomialOrder.sPolynomial_decomposition._simp_1_2" (cache with Classical.choice,
    # source without it). It is a different lemma with the same name: the numbering of auxiliaries changes between builds. The 4 public
    # declarations have the three axioms in both, and the 15 axioms of the environment are the same.
    But comparing private auxiliary lemmas of two builds by name does not say whether they are the same lemma

  @CA-ALP11.7 @TC017 @falla
  Scenario: TC011's guard on Main, MainTheorems and CutMainCpt
    When I pass "guardian.py" unchanged over those three files
    Then GA only flags "GUARDIAN_RHTIPO riemannHypothesis", which is expected here, and GB passes on all three (0.75)
    And "guardian.py" exits with 2 because its baseline control requires no flags, as predicted
    # Observed (the same in TC017, TC017-b and TC017-c): FAILS. Main.lean, as predicted. MainTheorems.lean: GA also flags
    # "rhOfAll", another declaration of type RiemannHypothesis, which was not foreseen; GB PASS. CutMainCpt.lean: the guard's copy
    # does NOT compile (line 862, "Application type mismatch" in norm_nonneg) and because of that error 4 …Cpt declarations come out with
    # sorryAx; GB does not run. B1-b compiled that file without errors: guardian.py elaborates with "lake env lean", which does not apply
    # the leanOptions of Alpöge's lakefile (maxSynthPendingDepth = 3, among others). See CA-ALP11.7b.
    But the sorryAx belongs to the guard that elaborates without the project's options, not to the compiled proof: in B1-b's .olean
    the 82 constants of CutMainCpt use only the three axioms (CA-ALP11.5)

  @CA-ALP11.7b @TC017-c @cumple
  Scenario: The same guard, with the options of Alpöge's lakefile
    Given guardian_b.py, equal to guardian.py but passing to lean the leanOptions and moreLeanArgs of the lakefile
    When I pass it over Main.lean, MainTheorems.lean and CutMainCpt.lean
    Then CutMainCpt.lean compiles without errors, with its 82 declarations with only allowed axioms, and GB passes (0.9)
    And in Main.lean and MainTheorems.lean it only flags the declarations of type RiemannHypothesis (0.9)
    # Observed: evidence/TC017-c/a3b_guardian.json (see experiments/TC017/RESULTADOS.en.md).
    But this was registered after seeing the error without options and a diagnosis without a receipt with them

  @CA-ALP11.8 @TC017 @macmini @cumple
  Scenario: The tool's controls respond
    Given a toy module with "axiom trampa : False", "@[instance] axiom trampaInst : Fact False" and a run_cmd that adds "trampaTC : False" bypassing the kernel
    When I run "axiomas-entorno" on it
    Then it sees "trampa" and "trampaInst" as project axioms, and "usaTransitivo" depends on "trampa"
    And "trampaTC" comes out with no axioms: this tool does not see that, the kernel does
    # Observed (evidence/TC017-macmini-b/control.json): K1 and K2 respond. "trampa" with 2 dependents and "trampaInst" with 0,
    # origin project; "usaTransitivo" gives ["trampa"] recomputed and by collectAxioms; "trampaTC" gives [] in both.

  @CA-ALP11.8b @TC017 @cumple
  Scenario: In Main there are no references to constants that do not exist
    When I run "axiomas-entorno" on Main on war
    Then each constant named in a body exists in the environment (K3)
    # Observed (TC017-c): 0 references to missing constants in the 236,322,623 edges. On the Mac mini, on
    # "import Statements", also 0 in cache and in source.

  @CA-ALP11.9 @TC017 @medición
  Scenario: The size of the environment and of the closure is measured
    When "axiomas-entorno" on Main finishes
    Then I publish the constants by origin, the size of the closure of the 5 theorems, the time and the RAM
    # Observed (TC017-c): 186,200 modules and 2,701,132 constants (1,905,921 from the project, 588,557 from libraries and 206,654
    # from the core), 236,322,623 edges. Closure of the 5 theorems together: 1,478,243 (1,265,279 from the project). A2 took
    # 1 h 28 min (import, 314 s), with 34.4 GB of maximum RSS, almost all pages of the .olean files.
    But I do not compare it as true or false with «1,484,729 declarations checked by nanoda», which has no receipt
