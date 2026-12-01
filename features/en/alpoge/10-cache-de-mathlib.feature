# language: en
# Spanish original: features/alpoge/10-cache-de-mathlib.feature. Translated with AI assistance; if they differ, the Spanish original prevails.
# Pre-registration: prereg/TC022a-cache-de-mathlib-contra-fuente.md (commit 0734965)
# Exploratory runs, registered after seeing TC022a: prereg/TC022a-x-reelaborar-modulos.md and prereg/TC022a-y-hilos.md
# Pre-registration: prereg/TC022a-L-linux.md (TC022a-L: the same modules elaborated on Linux x86_64, on guerra)
# Results: experiments/TC022a/RESULTADOS.en.md and experiments/TC022a-L/RESULTADOS.en.md
# Evidence: evidence/TC022a/, evidence/TC022a-x/, evidence/TC022a-x-b/, evidence/TC022a-y/ and evidence/TC022a-L/

@HU-ALP-10 @alpoge @macmini @guerra
Feature: The official Mathlib cache is what comes out of compiling Mathlib from source
  As a reviewer of Alpöge's proof
  I want to compare the .olean files that "lake exe cache get" downloads with those that come out of compiling Mathlib on my machine
  So that I know whether what "#print axioms" and the kernel read in TC018 and TC023 depends on trusting Mathlib's CI

  Background:
    Given Lean "v4.33.1" and Mathlib at commit "0df444a", with the 9 packages of TC018's manifest
    And Cristian's Mac mini (Apple M2 Pro, 10 cores, 16 GB, macOS 26.2, arm64)
    And a copy A that downloads the official cache into an empty folder
    And a copy B that compiles Mathlib from source with "lake build --no-cache" and all caches turned off
    And that both copies come from the same git checkouts, at their commit and without a single build artifact
    And a brake that stops the build if the disk drops below 10 GB free

  @CA-ALP10.1 @TC022a @cumple
  Scenario: Both copies start clean and compile
    When I check the sources of A and of B before starting
    Then each package is at the manifest's commit, without changes or ignored files, and there is no .olean
    And "lake exe cache get" and "lake build Statements" end with 0 in A
    And "lake build --no-cache Statements" ends with 0 in B, with 8,691 modules compiled in 58.7 minutes
    But that it compiles does not say what is inside the .olean files

  @CA-ALP10.2 @TC022a @cumple
  Scenario: B did not download anything
    Given the start time of B's build
    When I check the date of each artifact of B and B's cache folder
    Then none of the 139,048 artifacts is earlier than the start of the build
    And B's cache folder is still empty and "B/.lake/cache" does not exist

  @CA-ALP10.3 @TC022a @cumple
  Scenario: Both builds have the same modules
    When I compare the set of .olean files of A and of B, without the "Cache.*" modules of the cache executable
    Then both have the same 8,691 and none is only in A or only in B

  @CA-ALP10.4 @TC022a @falla
  Scenario Outline: The cache's artifacts are those from source, byte for byte
    When I compare by SHA-256 each "<type>" file of A with B's
    Then «identical» was predicted with confidence <confidence>
    But I observe "<observed>"

    Examples:
      | type                                     | confidence | observed                                                                                          |
      | .olean, .olean.server and .olean.private | 0.55       | .olean 8,691/8,691 and .olean.server 8,690/8,690 equal; 10 of 8,690 .olean.private differ          |
      | .ilean, .c, .ir, .ir.sig and .hash       | 0.50       | .c, .ir and .ir.sig equal; 11 of 8,691 .ilean differ, and the .hash files of the differing files   |

  @CA-ALP10.5 @TC022a @cumple
  Scenario: The axioms are the same
    When I run "#print axioms" of the 4 statements of Statements and of 8 Mathlib theorems in A and in B
    Then the output is identical: all 12 give propext, Classical.choice and Quot.sound
    But "#print axioms" does not check that the proofs are correct

  @CA-ALP10.6 @TC022a @falla
  Scenario: The fingerprint of the environment is the same
    When I take the fingerprint of each constant of the "import Mathlib" environment in A and in B
    Then the same fingerprint was predicted with confidence 0.90
    But A has 771,134 constants and B 771,140, and 20 lines differ
    And all the differences are private auxiliary lemmas ("_simp_1_N", "_abel_1_N") and the value of the 4 declarations that use them
    And no type of a public declaration changes

  @CA-ALP10.7 @TC022a @cumple
  Scenario: The comparator sees a changed byte
    Given a clone of A with one byte changed in "RiemannZeta.olean" and without "HurwitzZeta.ilean"
    When I compare it with A
    Then it flags exactly that .olean, with one byte different at position 29,224, and that .ilean
    And comparing A against itself gives 0 differences

  @CA-ALP10.8 @TC022a @medición
  Scenario: How much it costs to compile Mathlib on the Mac mini
    When I compile Mathlib from source in B
    Then it takes 3,523.6 s and takes up 12.5 GB of artifacts (A takes up 7.1 GB)
    And free memory does not drop below 46 % and swap does not grow
    But the pilot had estimated 2 to 4 h and 9 to 11 GB

  @CA-ALP10.9 @TC022a-x @TC022a-y @falla
  Scenario: The differences are not machine or thread randomness
    Given the 11 modules with a differing .olean.private or .ilean
    When I elaborate them again 6 times with the default threads and once each with 1, 2, 4, 16 and 64 threads
    Then it was predicted that some repetition would come out different (0.6) and that some thread count would give the cache's result (0.45)
    But the 11 elaborations of each module give exactly B's result, and none A's
    And the 4 control modules give the same in A, in B and in each repetition
    But this does not say where the difference comes from: the CI's platform (Linux x86_64) was not tested

  @CA-ALP10.10 @TC022a-x @falla
  Scenario: The first exploratory run came out with code 1
    Given the run "TC022a-x"
    When the "entorno" step runs "lean --version" outside a project with "lean-toolchain"
    Then elan fails with «no default toolchain configured» and the receipt ends up with code 1
    And the run is repeated as "TC022a-x-b" with a new script, without touching the first one, and gives the same

  # TC022a-L (guerra, Linux x86_64). The Background above is about the Mac mini; in these scenarios the machine is
  # guerra (WSL Ubuntu 24.04, i7-12650H) and there is no copy B: the cache of the 12 modules and their imports is downloaded, and each
  # module is elaborated again with "lake build -v" on top of the cache, 2 times, with LEAN_NUM_THREADS=2.

  @CA-ALP10.11 @TC022a-L @cumple
  Scenario: On Linux the cache is the same and the method compiles only the module
    Given the official cache of the 12 modules downloaded on guerra with "lake exe cache get" (2,376 files)
    When I compare it with the one the Mac mini downloaded and elaborate each module again 2 times
    Then the 6 extensions of the 12 modules are the same as the ones the Mac mini downloaded, as predicted (0.95)
    And each of the 24 repetitions exits with 0, compiles only its module, downloads nothing and the cache is restored (0.9)
    And the control "Algebra/Homology/Bifunctor" comes out equal to the cache and to the Mac mini, 2 of 2 times (0.9)

  @CA-ALP10.12 @TC022a-L @cumple
  Scenario: What was equal stays equal, and Linux is deterministic
    When I compare the 2 repetitions of each module with each other, with the cache and with the Mac mini
    Then .olean, .olean.server, .c and .ir (and the .olean.private of "NormNum/Ineq") come out equal to both, as predicted (0.9)
    And the 2 repetitions of each module give the same in the 6 extensions (0.85)
    And the depHash of Lake's trace is the cache's in all 12 (0.85): Lake sees the same inputs as where the cache was built

  @CA-ALP10.13 @TC022a-L @falla
  Scenario: The 11 modules elaborated on Linux come out equal to the Mac mini, not to the cache
    Given the 10 .olean.private and the 11 .ilean files that in TC022a differ between the cache and the Mac mini
    When I elaborate them again on Linux x86_64
    Then it was predicted that the 11 would come out equal to the cache with confidence 0.55
    But the 11 come out equal to the Mac mini, in 42 of 42 comparisons (21 extensions × 2 repetitions), and different from the cache
    And by the pre-registration's rule, the difference is not about platform: it is something about how the cache was built, which does not enter Lake's trace
    But it does not say what Mathlib's CI does differently, or whether the cache is right or wrong

  @CA-ALP10.14 @TC022a-L @medición
  Scenario: How much it costs on guerra
    When I run TC022a-L as a Windows scheduled task
    Then it takes 524.8 s: 243 s to download the partial cache and 247 s for the 24 elaborations
    And C: does not drop below 9.63 GB free (it was predicted not to drop below 8 GB, with 0.8), and available memory does not drop below 6.5 GB
    But the WSL disk does not shrink: C: was left with 10.27 GB free, 5 GB less than before the work
