# language: en
# Spanish original: features/alpoge/01-piloto-build.feature. Translated with AI assistance; if they differ, the Spanish original prevails.
# Pre-registration: prereg/B0-piloto-build-alpoge-war.md
# Evidence: evidence/B0/

@HU-B0 @alpoge @war
Feature: Measure how much it costs to compile Alpöge's proof before compiling it in full
  As a reviewer of Alpöge's proof
  I want to measure on war the rate, the RAM and the disk of a short build
  So that I can estimate the full build with data, not from memory, and decide before spending hours

  Background:
    Given Alpöge's tree with SHA-256 "9631b4f0…49c7fc", in a separate copy
    And Lean version "v4.33.1" and Mathlib at commit "0df444a"
    And the machine war with WSL2, 12 threads and 30 GB of RAM

  @CA-B0.1 @cumple
  Scenario: The official Mathlib cache downloads
    When I run "lake exe cache get"
    Then it ends with exit code 0
    And the log is in "evidence/B0/cache.tsv.gz"
    # Measured: exit 0 in 290 s, 8,690 cache files

  @CA-B0.2 @cumple
  Scenario: The statement compiles with only Mathlib
    When I run "lake build Statements"
    Then it ends with exit code 0
    And the log is in "evidence/B0/statements.tsv.gz"
    # Measured: exit 0 in 9 s

  @CA-B0.3 @cumple
  Scenario: Thirty minutes of build with no errors and no out-of-memory
    When I run "lake build" and cut it at 30 minutes
    Then the cut is by time and not by an error
    And no "error:" line appears in the log
    And "dmesg" shows no process killed for lack of memory
    But this says nothing about whether the proof is correct
    # Measured: exit 124 (time cut), 0 "error:" lines in 35,263, oom_kill unchanged; video in evidence/B0/video/b0-build.mp4

  @CA-B0.4 @medición
  Scenario: The rate is measured to estimate the full build
    Given the build log with the time of each line
    When I count the modules finished per minute in the last 20 minutes
    Then I publish the rate, the total number of modules, the maximum RAM and the disk used in "evidence/B0/resumen.json"
    And I publish the estimate of the remaining time with its assumption
    And I ask Cristian before launching the full build
    # Measured: 2,014 modules in ~28 min, 62 to 68 per minute, maximum RAM 10.2 GB of 30
    # lake's total ("[k/N]") grows as it discovers modules: the real total is TC014's 175,187
    # Estimate: 42 to 47 h. The limit is the disk (see experiments/B0/RESULTADOS.en.md)
