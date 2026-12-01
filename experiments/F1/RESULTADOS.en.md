Spanish original: [RESULTADOS.md](RESULTADOS.md). Translated with AI assistance; if they differ, the Spanish original prevails.

# Test F1 · Results

Pre-registration: [prereg/F1-fuentes-de-los-primos.md](../../prereg/F1-fuentes-de-los-primos.md), commit `48107a3`.
Run on 2026-11-25 at 19:22 UTC on Cristian's MacBook (Python 3.15.2, Poppler's `pdftotext`).
An AI assistant (Claude Code, Opus 5.5) ran it at Cristian Guerra's request.
Receipt: `evidence/F1/F1-b.run.json` (repo at `11356d9`, `cambios_sin_commit: false`).

## Declared

- **Three runs; the last one (F1-b) counts:**
  1. **F1** (`evidence/F1/F1.*`): it downloaded with Python's `urllib`, and OEIS and NIST answered 403. Since then the script downloads with `curl`, which did open them in the earlier check. The sources, the claims and the search strings did not change.
  2. **Intermediate run** (19:20 UTC, repo at `b255531`): already with `curl`, it gave the same as F1-b. It was committed in `6f712c1` under `evidence/F1/F1.*` after the first one had been moved to another folder, and the guard (check 2) warned that the first one's receipt no longer found its `F1.json`. Our mistake: a receipt is not moved.
  3. **F1-b**: the first one went back to its place and the good one was repeated under another name, like TC009-d and TC009-d2. It downloaded the same 5 files, byte for byte (same SHA-256), and gave the same verdicts.
- **AMS (Schoenfeld 1976 and Bach 1990)** answers 403 to a direct download. No attempt was made to get around that block.
- **From A5 to A7 the verdict is given by the assistant** reading the passages saved in `F1-b.json`, as registered beforehand. They are quoted below.

## Downloaded sources

| Id | Source | Bytes | SHA-256 |
|---|---|---|---|
| O1 | OEIS A006880 (b-file) | 521 | `8111c06f…02cd08a3` |
| O2 | OEIS A007053 (b-file) | 1572 | `6f4f5aac…9f7d8179b` |
| O3 | OEIS A014233 (b-file) | 285 | `88d59a5c…278944b72` |
| N1 | FIPS 186-5 (NIST, PDF) | 1,844,414 | `fbb9c7c2…9b619140c5` |
| X1 | arXiv 2109.02249v2 (Johnston, PDF) | 190,961 | `5bc9cafa…9e50f6367b` |

The PDFs are not committed (`experiments/F1/descargas/` is in `.gitignore`). Their full hashes are in `F1-b.json`.

## Verdicts

| Id | Claim | Source | Verdict | Predicted |
|---|---|---|---|---|
| A1 | π(10^k), k = 1…12, from TC006's from-memory table | O1 | **CONFIRMED**: 12 of 12, including π(10¹¹) = 4,118,054,813 and π(10¹²) = 37,607,912,018 | yes |
| A2 | π(2³²) = 203,280,221 (TC010) | O2 | **CONFIRMED** | yes |
| A3 | Terms 1–4 and 9–13 of A014233 (TC010) | O3 | **CONFIRMED**: 9 of 9 | yes |
| A4 | Largest smallest witness below 2³² = 11: A014233(4) < 2³² < A014233(5) | O3 | **CONFIRMED**: 3,215,031,751 < 4,294,967,296 < 2,152,302,898,747 | yes |
| A5 | FIPS 186-5, A.1.3: reject if \|p − q\| ≤ 2^(nlen/2 − 100) | N1 | **CONFIRMED**: A.1.3, step 5.5. The same condition appears in A.1.2 (step 8), A.1.4 (step 8), A.1.5 (step 7) and A.1.6 (step 6) | yes |
| A6 | A.1.3 requires nothing about the factorization of p − 1 | N1 | **CONFIRMED**: about p − 1 it only asks `GCD(p − 1, e) = 1` (step 4.5). That p − 1 has a prime factor p₁ belongs to case B, «Primes with Conditions» (A.1.4 to A.1.6), which is another method and is not mandatory | yes |
| A7 | Schoenfeld holds without RH for 2657 ≤ x ≤ 1.101·10²⁶ (arXiv 2109.02249) | X1 | **CONFIRMED**: abstract and corollary 3.3, with Platt and Trudgian's T = 3·10¹² | yes |

**7 of 7 confirmed, 0 refuted.**

### Quoted passages

- **A5 (N1, A.1.3):** «5.5 If (|p – q| ≤ 2^(nlen/2 – 100)), then go to step 5.2.»
  In the extracted text the exponent comes out without superscript: `2nlen/2 – 100`.
- **A6 (N1, A.1.3, step 4.5):** «If (GCD(p − 1, e) = 1), then 4.5.1 Test p for primality as specified in Appendix B.3 …».
  And in A.1.1: «B. Both p and q are randomly generated prime numbers that satisfy the following additional conditions (Primes with Conditions): (p–1) has a prime factor p1 …», which is an option alongside A («Both p and q are randomly generated prime numbers … Probable primes (see Appendix A.1.3)»).
- **A7 (X1, abstract):** «we get that |π(x) − li(x)| < √x log x/8π for 2657 ≤ x ≤ 1.101 · 10^26».
  Corollary 3.3: «The bounds (3.3)-(3.6) hold for x ≤ 1.101 · 10^26».

## Extra fact (not registered as a claim)

- X1's introduction says: «In 1976, Schoenfeld [Sch76, Corollary 1] proved that under assumption of the Riemann hypothesis, |π(x) − li(x)| < √x/(8π) · log x for x ≥ 2657».
  It matches what TC006's pre-registration cites («corollary 1, for x ≥ 2657»). It is a **second-hand** confirmation: Schoenfeld's paper was not opened.

## Still unconfirmed

- **Schoenfeld 1976 at the source:** the ψ bound, |ψ(x) − x| < √x·ln²x/(8π) for x ≥ 73.2 (TC009), with its theorem number. AMS gives 403.
- **Bach 1990:** the smallest witness is less than 2 ln² n under the extended Riemann hypothesis (TC010). AMS gives 403.
- That the FIPS 186-5 condition comes from FIPS 186-4 §B.3.3, as TC009's pre-registration says: FIPS 186-4 was not opened.
- Pollard 1974 and Cramér (TC009): not looked up.
- That the verification of RH up to 3·10¹² (Platt and Trudgian) is correct: X1 uses it and it is not reviewed here.

## What this does NOT show

- That OEIS, NIST or Johnston have no errors: they are used as references.
- No verdict of TC006, TC009 or TC010 changes. Here we only confirm the provenance of what came from memory, and everything matched.

> **Note of 2026-11-25 (G2):** the downloads were moved from `experiments/F1/descargas/` to `fuentes-externas/F1/`, which is also in `.gitignore` and stays outside the data covered by the Merkle root. No F1 receipt cites those files: their hashes are in `F1-b.json`.
