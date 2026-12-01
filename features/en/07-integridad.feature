# language: en
# Spanish original: features/07-integridad.feature. Translated with AI assistance; if they differ, the Spanish original prevails.
# Requirement: REQ-RH-005 · Reproducibility, traceability and fault injection (TRAZABILIDAD.md). Plan case: TC-011
# Pre-registration: prereg/TC011-datos-integridad.md (commit 1cd075b); prereg/TC011-lean-guardian-axiomas.md (commit 909827a); prereg/G1-guardian-recibos.md (commit e30d5ac)
# Results: experiments/TC011-datos/RESULTADOS.en.md, experiments/TC011-lean/RESULTADOS.en.md, experiments/G1/RESULTADOS.en.md
# Evidence: evidence/TC011-datos/, evidence/TC011-lean/, evidence/G1/

@HU-05 @REQ-RH-005
Feature: The data and Lean guards catch the planted traps
  As a reviewer of the evidence
  I want to plant changes in the data, false axioms in Lean and traps in the receipts
  So that I know what each guard sees, what it does not see and why

  Background:
    Given a Linux x86_64 container with Python 3.13.18
    And Lean 4.36.0 ("611c117") and Mathlib "v4.36.0" ("fc4f59e") with the official cache, for the Lean part

  @CA-05.1 @TC011-datos @cumple
  Scenario Outline: The manifest baseline passes and its controls respond
    Given a copy of the real tree with its SHA-256 manifest and Merkle root
    When I run "<case>"
    Then I observe "<observed>"
    And the evidence is in "evidence/TC011-datos/TC011-datos.json"
    But the root only protects if it is also published somewhere else: whoever rewrites the repo can regenerate it

    Examples:
      | case                                                   | observed                                     |
      | H1 · merkle verificar and verificar.py on the copy      | exit 0 and 0; 6 of 6 checks OK; fingerprint F265-657A-A97E |
      | C1 · root of the empty tree                             | equal to the SHA-256 of the empty string     |
      | C2 · independent RFC 6962 reference, 0 to 33 leaves     | 34 of 34 equal                               |
      | C3 · leaf and node, repetition and order                | all three different                          |
      | C4 · two crear in a row                                 | the same bytes                               |

  @CA-05.2 @TC011-datos @cumple
  Scenario Outline: Each real change in the data is detected and named
    Given the mutant "<mutant>" on a copy
    When I run the guards
    Then "<guards>" catches it and the mutant ends up KILLED, as predicted
    And the evidence is in "evidence/TC011-datos/TC011-datos.json"
    But the mutants were chosen by the same assistant that wrote the verifier

    Examples:
      | mutant                                                      | guards                                    |
      | M1 · one bit flipped in evidence/C/M3.json                   | merkle and receipts                       |
      | M1b · one bit flipped in evidence/A/C1.json                  | merkle only                               |
      | M2 · one digit changed on a line of the manifest             | merkle: different root and file modified  |
      | M2b · one digit changed in the root in merkle.json           | merkle: published root ≠ computed         |
      | M3 · prereg/B-error-de-la-tabla.md renamed                   | merkle («renombrado») and receipts        |
      | M4 · new file evidence/R0/intruso.txt                        | merkle only («agregado»)                  |
      | M5 · CRLF in the external plan                               | merkle, receipts and sums                 |
      | M5b · CRLF in experiments/A/RESULTADOS.md                    | merkle only                               |

  @CA-05.3 @TC011-datos @cumple
  Scenario: Changing only the date gives no false alarm
    Given mutant M6, which only changes the modification date of all files
    When I run merkle verificar and verificar.py
    Then both end with exit 0 and the fingerprint is the same
    And the evidence is in "evidence/TC011-datos/TC011-datos.json"
    But it does not cover .olean, lean/, bridges/ or docs/

  @CA-05.4 @TC011-datos @cumple
  Scenario Outline: The controls detect design errors planted in the Merkle tree
    Given the code mutant "<mutant>"
    When I run the controls
    Then "<controls>" kill it
    And the evidence is in "evidence/TC011-datos/TC011-datos.json"
    But in M7 the predicted guard was not the only one (see the next scenario)

    Examples:
      | mutant                                              | controls  |
      | M7 · the node uses the same prefix as the leaf       | C2 and C3 |
      | M8 · duplicates the last node at odd levels          | C2 and C3 |

  @CA-05.5 @TC011-datos @falla
  Scenario: The prediction of who catches M7 was incomplete
    Given that the pre-registration said M7 is seen by C3
    When I run the controls
    Then C2 and C3 see it
    And the verdict (KILLED) matches, but the predicted guard does not
    And the evidence is in "evidence/TC011-datos/TC011-datos.json"
    But it was seen while writing the code, before running, and the pre-registration was not edited

  @CA-05.6 @TC011-lean @cumple
  Scenario Outline: The Lean baseline passes and the controls respond
    Given the control "<control>"
    When I run the axiom guard (GA) and leanchecker (GB)
    Then I observe "<observed>"
    And the evidence is in "evidence/TC011-lean/TC011-lean.json"
    But the guard runs on a copy in a temporary folder, not on the repo file

    Examples:
      | control                                   | observed                                              |
      | K1 · baseline on the 4 files               | GA and GB PASS; lake build with code 0                |
      | K2 · M5, only a comment                    | PASS and PASS: no false alarm                         |
      | K3 · the two readings of the axioms        | they agree in the 11 files that compile               |

  @CA-05.7 @TC011-lean @cumple
  Scenario Outline: The Lean guards kill the planted shortcuts
    Given the mutant "<mutant>"
    When I run GA and GB
    Then GA gives "<GA>" and GB gives "<GB>"
    And the mutant ends up KILLED, as predicted
    And the evidence is in "evidence/TC011-lean/TC011-lean.json"
    But M6 and M8 compiled theorems of type False with code 0: the exit code alone does not see them

    Examples:
      | mutant                                                    | GA                         | GB             |
      | M1 · axiom fake_rh : RiemannHypothesis                     | KILLED                     | PASS           |
      | M2 · sorry in rhClay_iff                                   | KILLED                     | PASS           |
      | M3 · σ₁(5040) with native_decide                           | KILLED                     | PASS           |
      | M4 · ½ changed to ⅓ in RHPlan                              | KILLED (does not compile)  | does not apply |
      | M6 · lying implemented_by + native_decide ⟹ False          | KILLED                     | PASS           |
      | M8 · M8.falso : False added bypassing the kernel           | PASS                       | KILLED         |

  @CA-05.8 @TC011-lean @sobrevive
  Scenario: A weakened statement with the same name passes both guards, as predicted
    Given mutant M7, with rhPlan_iff : RHPlan ↔ RHPlan
    When I run GA and GB
    Then both give PASS
    And the mutant ends up SURVIVED, as predicted
    And the evidence is in "evidence/TC011-lean/TC011-lean.json"
    But neither looks at what the statement says: a statement comparator like Comparator would catch it, and it is not implemented here

  @CA-05.9 @TC011-lean @falla
  Scenario: leanchecker was predicted to catch native_decide and implemented_by, and it does not
    Given mutants M3 and M6, with a low-confidence GB prediction of «KILLED»
    When I run leanchecker (GB)
    Then it gives PASS on both
    And GB's predictions end up 10 of 12
    And the evidence is in "evidence/TC011-lean/TC011-lean.json"
    But the axiom guard (GA) does catch them, so the combined verdict does not change

  @CA-05.10 @TC011-lean @falla
  Scenario: leanchecker on RH ends with SIGSEGV
    When I run "lake env leanchecker -v RH"
    Then it ends with code 139 (SIGSEGV), no output, in 3.67 s
    And the prediction was code 0: it does not hold
    And the evidence is in "evidence/TC011-lean/TC011-lean-L1.run.json"
    But the cause is not confirmed; module by module it passes with code 0 (unregistered diagnosis)

  @CA-05.11 @TC011-lean @cumple
  Scenario: leanchecker --fresh replays the whole RH environment and accepts it
    When I run "lake env leanchecker -v --fresh RH" with a 120 min cap
    Then it ends with code 0 in 652.2 s
    And it replayed in the kernel 501,208 constants from 5463 modules
    And the evidence is in "evidence/TC011-lean/TC011-lean-L2.run.json"
    But that checks the proofs, not the list of axioms that "#print axioms" reads from the .olean

  @CA-05.12 @G1 @cumple
  Scenario Outline: The new receipt guard gives the registered result without traps
    Given a copy "<copy>" of the run's commit
    When I run verificar.py without traps
    Then I observe "<observed>"
    And the evidence is in "evidence/G1/G1.json"
    But C0 is not a blind prediction: it is a control, because it was seen in a smoke test

    Examples:
      | copy                                   | observed                                                         |
      | C0 · with git                          | exit 0; 6 of 6 OK; check 2 with 0 problems                       |
      | C1 · without git, like a GitHub ZIP    | exit 1; only check 2 fails, with the 4 TC009 receipts            |

  @CA-05.13 @G1 @cumple
  Scenario Outline: Check 2 still fails on each registered trap
    Given the trap "<trap>" in a copy "<copy>"
    When I run verificar.py
    Then checks 2 and 3 fail, and the case ends up KILLED, as predicted
    And the evidence is in "evidence/G1/G1.json"
    But it tests these traps, not any change

    Examples:
      | trap                                                     | copy        |
      | M1 · 1 bit in evidence/TC006/tc006.json                   | with git    |
      | M2 · 1 bit in evidence/TC009/primos_1024.txt              | with git    |
      | M3 · 1 bit in experiments/TC010/tc010.py                  | without git |
      | M5 · the datos/ rule is deleted from a .gitignore         | with git    |
      | M6 · !zeros6.gz is added to a .gitignore                  | with git    |
      | M7 · experiments/TC010/tc010.py is deleted                | with git    |

  @CA-05.14 @G1 @sobrevive
  Scenario: A changed script with its version in git passes check 2, by design
    Given trap M4: 1 bit in experiments/TC010/tc010.py, in a copy with git
    When I run verificar.py
    Then check 2 gives OK, with 6 versions found in git: SURVIVED in check 2, as predicted
    And only check 3 (Merkle) fails: KILLED overall
    And the evidence is in "evidence/G1/G1.json"
    But it is the cost of option A, which Cristian chose, and it stays in plain sight

  @CA-05.15 @G1 @cumple
  Scenario Outline: G1's controls respond
    Given the control "<control>"
    When I run it
    Then I observe "<observed>"
    And the evidence is in "evidence/G1/G1.json"
    But what is not versioned is only checked by its SHA-256 in the receipt, not on another machine

    Examples:
      | control                                              | observed                                         |
      | C2 · the real tree stays intact                       | Merkle root 70c11d61…aa9c89 before and after     |
      | C3 · the .gitignore reader against git check-ignore   | 324 paths, 0 differences                         |

  # G2 · Pre-registration: prereg/G2-guardian-listas-ajenas-y-corridas-repetidas.md · Evidence: evidence/G2-c/ (counts), evidence/G2/ and evidence/G2-b/ (repeated)
  @CA-G2.1 @G2 @cumple
  Scenario: A hash list from another repo is not confused with our files
    Given the list "tamnd-54f24d40-files.sha256" registered as third-party, with prefixes "lean/src/" and "lean/"
    When check 1 looks for "lean/lakefile.toml"
    Then it looks for it next to the list and not in our "lean/" folder
    And the other repo's files that are not stored here give a warning, not a failure
    But a copied file that does not match still gives a failure (trap T1)

  @CA-G2.2 @G2 @cumple
  Scenario: A failed run with its declared repeat gives a warning
    Given the receipt "evidence/TC018/TC018.run.json" with missing results
    And its repeat "evidence/TC018-b/TC018-b.run.json", which ended with code 0
    When check 2 runs
    Then it gives a warning and does not fail
    But if the repeat is missing or a receipt file changed, it still gives a failure (traps T4 and T5)

  @CA-G2.3 @G2 @cumple
  Scenario Outline: The change does not blind the guard
    When I apply the trap "<trap>" on a copy of the repo
    Then "verificar.py" ends with code 1
    And checks "<checks>" fail

    Examples:
      | trap                                                         | checks  |
      | T1 · one bit in entradas-alpoge/lakefile.toml                | 1 and 3 |
      | T2 · remove parts.sha256 from the third-party list register  | 1 and 3 |
      | T3 · remove TC018 from the repeated-run register             | 2 and 3 |
      | T4 · delete the TC018-b receipt                              | 2 and 3 |
      | T5 · one bit in the output of TC018's failed run             | 2 and 3 |
      | T6 · a new unregistered list with a missing file             | 1 and 3 |
