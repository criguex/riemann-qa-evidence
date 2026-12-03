# language: en
# Spanish original: features/alpoge/08-build-completo.feature. Translated with AI assistance; if they differ, the Spanish original prevails.
# Pre-registration: prereg/B1-build-completo-alpoge-war.md
# Evidence: evidence/B1/B1/ (B1, cut), evidence/B1/B1-b/ (B1-b, with a receipt). Results: experiments/B1/RESULTADOS.en.md

@HU-B1 @alpoge @war
Feature: Alpöge's proof compiles in full on war
  As a reviewer of Alpöge's proof
  I want to compile the 175,187 modules with the Lean and Mathlib versions the author pinned
  So that I have the base on which the axioms, the traps and the independent kernels are measured

  Background:
    Given Alpöge's tree with SHA-256 "9631b4f0…49c7fc"
    And Lean "v4.33.1" with Mathlib "0df444a" and its official cache
    And the working directory of the B0 pilot, with 2,014 modules already compiled
    And a sweeper that deletes the "setup.json" files of modules already compiled
    And a brake that stops the build if C: drops below 30 GB free

  # B1 was cut on Nov 28 (wsl --shutdown, with WSL at its 30.8 GB cap): no receipt and no resumen.json.
  # Its scenarios are decided with what it left in evidence/B1/B1/ up to the cut; B1-b finished the full build.
  @CA-B1.1 @falla @cortada
  Scenario: The build ends without errors
    When I run "lake build" with the 11 default targets
    Then it ends with exit code 0
    And no "error:" line appears in "evidence/B1/B1/build.tsv.gz"
    But B1 did not finish: it was cut without an exit code, with 0 "error:" lines in 158,810 compiled modules
    And that it compiles does not say which axioms it uses: that is TC017

  @CA-B1.2 @falla @cortada
  Scenario: Each module leaves its .olean
    Given the 175,187 ".lean" files that TC014 counted
    When I count the project's ".olean" files at the end
    Then there are exactly 175,187
    But B1 was cut at 160,830 (last sample of "evidence/B1/B1/recursos.csv"); B1-b compiled the missing ones

  @CA-B1.3 @cumple
  Scenario: The disk is enough
    When the sweeper deletes the "setup.json" files of modules already compiled
    Then C: never drops below 30 GB free
    And the brake does not trip
    But it holds up to the cut: C: dropped at least to 129.2 GB free and there is no "freno.txt"

  @CA-B1.4 @cumple
  Scenario: Deleting the setup.json files does not force recompilation
    Given the build log with each compiled module
    When I look for modules that appear twice as "Built"
    Then there are none
    But it holds up to the cut: 158,810 "Built" modules in B1, 0 repeated, and none appears again in B1-b

  @CA-B1.5 @falla @cortada
  Scenario: The memory is enough
    When I compare the kernel's "oom_kill" counter before and after
    Then it did not change
    But B1 did not leave the final "oom_kill" reading ("oom.txt" only has the initial one) and WSL stopped responding at its 30.8 GB cap

  @CA-B1.6 @medición
  Scenario: The real cost of the full build is measured
    When the build ends
    Then I publish the duration, the hourly rate, the maximum RAM, the minimum free space on C: and the bytes the sweeper deleted in "experiments/B1/RESULTADOS.md"
    And I compare with B0's estimate: 42 to 47 h and about 160 GB
    But B1 was cut without "resumen.json": its figures come from "evidence/B1/B1/recursos.csv" and B1-b's from "evidence/B1/B1-b/resumen.json" (in total, about 81 h and about 109 GB)

  # B1-b · Pre-registration: prereg/B1-b-build-completo-con-48gb.md · Evidence: evidence/B1/B1-b/
  # B1 was cut on Nov 28: WSL reached its 30.8 GB cap and stopped responding (142,401 .olean and 0 errors in the pre-registration's last reading; 160,830 in the last sample of recursos.csv).
  # Receipt: evidence/B1/B1-b/B1-b.run.json (exit 0, 38,717 s). H1 to H5 PASS in resumen.json; H5b (memoria.txt does not exist) PASS.
  @CA-B1b.1 @B1-b @cumple
  Scenario: The build resumed with 48 GB ends without errors
    Given the .olean files that B1 managed to write
    And WSL with 48 GB of memory and LEAN_NUM_THREADS at 6
    When I run "lake build" again
    Then it ends with exit code 0 and without "error:" lines
    And there are 175,187 project .olean files
    But compiling is not proving: whether it uses hidden «trust me»s is decided by TC017 to TC021

  @CA-B1b.2 @B1-b @cumple
  Scenario: The memory is enough at the end of the build
    When the modules that import almost the whole tree are compiled
    Then the available memory never drops below 2 GB
    And "oom_kill" does not change
    But if it drops, it is noted in "memoria.txt" and nothing is cut (it did not drop: the minimum was 36.2 GB and "memoria.txt" does not exist)

  # B1-c · Pre-registration: prereg/B1-c-build-con-40gb-y-9-hilos.md · Evidence: evidence/B1/B1-c/
  # B1-b was at 164,376 .olean and 0 errors, at 8 per minute, and left Windows with 4.3 GB free (ssh was dropping connections).
  # In the end WSL was not restarted in time: B1-b finished on its own, and B1-c was launched on Nov 29, afterwards, on the already compiled tree.
  # It stands as a confirmation. H6 (rate) and H7 (Windows with 8 GB free while compiling) do not apply: there was nothing left to compile.
  @CA-B1c.1 @B1-c @pendiente
  Scenario: The build ends with 40 GB and 9 threads without choking Windows
    Given WSL with 40 GB that returns its cache to Windows
    When I run "lake build" with LEAN_NUM_THREADS at 9
    Then it ends with exit code 0, without "error:" lines and with 175,187 .olean files
    And it goes faster than B1-b's 8 modules per minute
    And Windows does not drop below 8 GB free
    But the last two lines (H6 and H7) do not apply, because there was nothing left to compile; its evidence is not in the repo yet
