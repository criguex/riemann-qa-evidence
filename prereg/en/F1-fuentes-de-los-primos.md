Translation of [prereg/F1-fuentes-de-los-primos.md](../F1-fuentes-de-los-primos.md), registered on 2026-11-25. Translated with AI assistance after registration; the Spanish original is the registered document and prevails.

# Test F1 · Sources for the prime tests (TC006, TC009 and TC010)

Registered on 2026-11-25, before downloading any source and before writing `experiments/F1/`.

AI use: written by an AI assistant (Claude Code on Cristian's Mac, Opus 5.5) at the request of Cristian Guerra. The predictions come from the assistant's memory.

## Why

TC006, TC009 and TC010 were run in a container whose proxy blocked OEIS, NIST, arXiv and AMS (HTTP 000 or 403).
The figures that could not be computed came from the assistant's memory and were left **unconfirmed** in `FINDINGS.md`.
From the Mac, OEIS, NIST and arXiv do open. AMS answers 403 to a direct download (checked before registering), so Schoenfeld 1976 and Bach 1990 are left out of this case.

## Sources

Each source is downloaded once and its SHA-256 is kept. The PDFs are not committed: their hash and the quoted passages are kept.

| Id | Source | URL |
|---|---|---|
| O1 | OEIS A006880, π(10^n) | https://oeis.org/A006880/b006880.txt |
| O2 | OEIS A007053, π(2^n) | https://oeis.org/A007053/b007053.txt |
| O3 | OEIS A014233, the smallest odd composite that is a strong pseudoprime to the first n prime bases | https://oeis.org/A014233/b014233.txt |
| N1 | FIPS 186-5 (NIST, 2023) | https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.186-5.pdf |
| X1 | arXiv 2109.02249 | https://arxiv.org/pdf/2109.02249 |

## Claims and predictions

| Id | Repo claim | Where | Against | Prediction |
|---|---|---|---|---|
| A1 | π(10^k) for k = 1…12 is `MEMORIA` in `verificar_tc006.py` (4 … 37,607,912,018) | TC006, H2 | O1 | **CONFIRMED** in all 12 values |
| A2 | π(2³²) = 203,280,221 | TC010, H3 | O2 | **CONFIRMED** |
| A3 | A014233 starts 2047, 1,373,653, 25,326,001, 3,215,031,751; terms 9, 10 and 11 are 3,825,123,056,546,413,051; term 12 is 318,665,857,834,031,151,167,461 and term 13 is 3,317,044,064,679,887,385,961,981 | TC010, H5 | O3 | **CONFIRMED** |
| A4 | The largest least witness below 2³² is 11, at 3,215,031,751 (measured in TC010). This is equivalent to A014233(4) = 3,215,031,751 being < 2³² and A014233(5) > 2³² | TC010, H2 | O3 | **CONFIRMED** |
| A5 | FIPS 186-5 rejects p and q when \|p − q\| ≤ 2^(nlen/2 − 100), in appendix A.1.3 | TC009, G1 | N1 | The text is in N1: **CONFIRMED**. The section number is what is most likely to be wrong (medium confidence) |
| A6 | For the "random" probable primes of A.1.3, FIPS 186-5 does not require any condition on the factorization of p − 1 | TC009, M5 | N1 | **CONFIRMED** (medium confidence) |
| A7 | Schoenfeld's bound \|π(x) − li(x)\| < √x·ln x/(8π) holds without RH for 2657 ≤ x ≤ 1.101·10²⁶, according to arXiv 2109.02249 | TC006, prereg | X1 | The paper says so: **CONFIRMED** (low confidence in the figure 1.101·10²⁶) |

## Rules

- **For OEIS:** the script compares number against number with the b-file. CONFIRMED if all match, REFUTED if any does not match, SIN_ACCESO (no access) if the download fails.
- **For the PDFs:** the script extracts the text with `pdftotext -layout` and keeps the passages that contain certain strings fixed here. The verdict is given by the assistant reading those passages and is quoted in `RESULTADOS.md`.
  - A5: `nlen/2` next to `100`.
  - A6: the text of A.1.3.
  - A7: `2657` and `1.101` (or `1,101`).
- If the text of a PDF cannot be extracted, the verdict is SIN_ACCESO, not CONFIRMED.
- The predictions are not corrected after seeing the sources. If one comes out REFUTED, it is published as such and the `RESULTADOS.md` of the original test is corrected with a dated note.

## What this does NOT show

- That the sources are right: OEIS and NIST are taken as reference, they are not audited.
- Nothing about Schoenfeld 1976 or Bach 1990, which did not open. They remain **unconfirmed**.
- It does not change any verdict of TC006, TC009 or TC010: those tests already computed their figures, and here only the provenance of what came from memory is confirmed.
