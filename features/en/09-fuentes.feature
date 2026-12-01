# language: en
# Spanish original: features/09-fuentes.feature. Translated with AI assistance; if they differ, the Spanish original prevails.
# Pre-registration: prereg/F1-fuentes-de-los-primos.md (commit 48107a3); prereg/F2-schoenfeld-y-bach.md (commit 7d6e201, taken from git log: F2/RESULTADOS.md does not cite it)
# Results: experiments/F1/RESULTADOS.en.md, experiments/F2/RESULTADOS.en.md
# Evidence: evidence/F1/, evidence/F2/
# Supports TC006, TC009 and TC010 (features/en/05-consecuencias-conocidas.feature and features/en/06-primos-y-criptografia.feature). No verdict of those tests changes.

@HU-F
Feature: What came from memory is confirmed at the original source
  As a reviewer of the prime tests
  I want to check each figure and each quote that an assistant wrote from memory against OEIS, NIST, arXiv and the papers by Schoenfeld and Bach
  So that no conclusion rests on a fact that nobody opened

  Background:
    Given Cristian's MacBook with Poppler's pdftotext
    And that the verdict on the PDFs is given by the assistant reading the saved passages, as registered

  @CA-F.1 @F1 @cumple
  Scenario Outline: F1's seven claims are confirmed at the source
    Given the claim "<claim>"
    When I compare it with "<source>"
    Then it comes out CONFIRMED, as predicted: "<observed>"
    And the evidence is in "evidence/F1/F1-b.json"
    But OEIS, NIST and Johnston are taken as references: they are not audited

    Examples:
      | claim                                                        | source                        | observed                                          |
      | A1 · π(10^k), k = 1…12, from TC006's from-memory table        | OEIS A006880                  | 12 of 12                                          |
      | A2 · π(2³²) = 203,280,221 (TC010)                             | OEIS A007053                  | confirmed                                         |
      | A3 · terms 1–4 and 9–13 of A014233 (TC010)                    | OEIS A014233                  | 9 of 9                                            |
      | A4 · largest smallest witness below 2³² = 11                  | OEIS A014233                  | 3,215,031,751 < 4,294,967,296 < 2,152,302,898,747 |
      | A5 · FIPS 186-5 rejects if \|p − q\| ≤ 2^(nlen/2 − 100)         | FIPS 186-5, A.1.3             | step 5.5 of A.1.3                                 |
      | A6 · A.1.3 requires nothing about the factorization of p − 1  | FIPS 186-5, A.1.3             | it only asks GCD(p − 1, e) = 1 (step 4.5)         |
      | A7 · Schoenfeld without RH for 2657 ≤ x ≤ 1.101·10²⁶          | arXiv 2109.02249v2 (Johnston) | abstract and corollary 3.3                        |

  @CA-F.2 @F1 @falla
  Scenario: F1's first run could not download, and its receipt was moved by mistake
    When the first run downloads with Python's urllib
    Then OEIS and NIST answer 403
    And when archiving it, the orchestrator moved its files and its receipt ended up pointing to an F1.json from another run
    And the guard (check 2) detected it; the first run went back to its place and the good one was repeated as F1-b
    And the evidence is in "evidence/F1/F1.run.json"
    But F1-b downloaded the same 5 files, with the same SHA-256, and gave the same verdicts as the intermediate run

  @CA-F.3 @F2 @cumple
  Scenario Outline: Schoenfeld 1976 says what TC006 and TC009 cite
    Given Schoenfeld's PDF with SHA-256 "8c3cac1ee52eb05af05ec410adc587a18505a46aacdde41ae097038b0e7c3897"
    When I read "<where>" in the page image, because the OCR loses the exponents
    Then the claim "<claim>" comes out CONFIRMED, as predicted
    And the evidence is in "evidence/F2/F2-b.json"
    But that the logarithm is the natural one is Rosser and Schoenfeld's convention: it was not checked in that reference

    Examples:
      | claim                                                           | where                              |
      | S-A · \|π(x) − li(x)\| < √x·ln x/(8π) for x ≥ 2657, corollary 1   | corollary 1, p. 339                |
      | S-B · \|ψ(x) − x\| < √x·ln²x/(8π) for x ≥ 73.2                    | theorem 10, formula (6.2), p. 337  |
      | S-C · the ψ bound is theorem 10                                  | theorem 10, p. 337                 |

  @CA-F.4 @F2 @cumple
  Scenario: Bach 1990 confirms the bound TC010 uses, with nuances
    Given Bach's PDF with SHA-256 "a550983a9758ea38548a73ac33b4d45c9ffd7c900beda7a41cf706951b6fed30"
    When I read theorem 2 and its consequence, pp. 372–373, in the image of pages 18 and 19
    Then it says that, if the ERH is true, a composite m has a witness that it is composite (in the sense of Miller or of Solovay–Strassen) that is at most 2 log² m
    And claim B-A comes out CONFIRMED, with nuances: Bach says ERH and TC010 says GRH, and the base of the logarithm is inferred
    And the evidence is in "evidence/F2/F2-b.json"
    But it does not count as a prediction: the text had already been read before registering F2

  @CA-F.5 @pendiente
  Scenario: What remains unconfirmed at the source
    Given TC009's citations of FIPS 186-4 §B.3.3, Pollard 1974 and Cramér
    When they are looked up at the source
    Then we will know whether they say what is attributed to them
    But today there is no evidence of them: neither in evidence/F1/ nor in evidence/F2/
    # FINDINGS.md, «Sin confirmar» (unconfirmed). FIPS 186-4 was not opened; Pollard and Cramér were not looked up.
