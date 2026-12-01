Spanish original: [RESULTADOS.md](RESULTADOS.md). Translated with AI assistance; if they differ, the Spanish original prevails.

# Test F2 · Results

Pre-registration: [prereg/F2-schoenfeld-y-bach.md](../../prereg/F2-schoenfeld-y-bach.md).
Run on 2026-11-25 at 19:25 UTC on Cristian's MacBook, with Poppler's `pdftotext`.
An AI assistant (Claude Code, Opus 5.5) ran it at Cristian Guerra's request.
Receipts: `evidence/F2/F2.run.json` (Bach only). The one that counts is **`evidence/F2/F2-b.run.json`**, same day at 19:28 UTC, repo at `3259573`, `cambios_sin_commit: false`, with both sources. The first one: (repo at `3d99b48`, `cambios_sin_commit: false`).

## Sources

| Id | File | Origin | SHA-256 |
|---|---|---|---|
| B1 | `bach1990.pdf` (1,971,995 bytes) | Cristian downloaded it from ams.org to `~/Downloads/S0025-5718-1990-1023756-8.pdf`. The second copy, «(1)», is identical byte for byte | `a550983a9758ea38548a73ac33b4d45c9ffd7c900beda7a41cf706951b6fed30` |
| S1 | `schoenfeld1976.pdf` (1,795,864 bytes) | It was not there in the first run: `~/Downloads` only had Bach, twice. Cristian downloaded it from ams.org to `~/Downloads/S0025-5718-1976-0457374-X.pdf` and F2-b was run. Bach gave the same SHA-256 in both runs | `8c3cac1ee52eb05af05ec410adc587a18505a46aacdde41ae097038b0e7c3897` |

## Verdicts

| Id | Claim | Verdict |
|---|---|---|
| B-A | Under GRH, every odd composite n has a strong witness ≤ 2 ln² n (TC010) | **CONFIRMED, with nuances.** What Bach says is quoted below |
| S-A | Under RH, \|π(x) − li(x)\| < √x·ln x/(8π) for x ≥ 2657, and it is corollary 1 | **CONFIRMED** (predicted) |
| S-B | Under RH, \|ψ(x) − x\| < √x·ln²x/(8π) for x ≥ 73.2 | **CONFIRMED** (predicted) |
| S-C | The ψ bound is Theorem 10 | **CONFIRMED** (predicted with low confidence) |

### What Bach says (B1)

- **Theorem 2 (ERH)**, p. 372 (page 18 of the PDF): «Let G be a nontrivial subgroup of ℤ/(m)* such that n ∈ G for all positive n < x. Then x < 2(log m)².»
- **The consequence**, pp. 372–373: «if the ERH is true, then a composite number m has a witness for its compositeness (in the sense of [30 or 43]) that is at most 2 log² m». [30] is Miller 1976 and [43] is Solovay–Strassen 1977.
- **The exponent:** in the extracted text the «²» is lost (it comes out as «2 log m» or «2(log m)~»). It was read from the image of pages 18 and 19 of the PDF, rendered with `pdftoppm -r 110`.

### Nuances compared with how TC010 cites it

- Bach says **ERH** (extended Riemann hypothesis); TC010 says GRH. For Dirichlet characters, which is what this theorem uses, they are the same hypothesis.
- The «witness in Miller's sense» is the Miller–Rabin strong witness that TC010 measures. The bound holds for **every composite m**; TC010 only uses it with odd numbers.
- **The base of the logarithm:** in what was extracted the paper does not state it explicitly. From the context (li, ψ and ζ in the proofs) it is the natural one, but that is **inferred**. With log₂ the bound would be higher, so TC010's «0 violations» would still hold.
- **It is not a prediction:** the text had already been read before registering F2 (it is declared there).

### What Schoenfeld says (S1)

The extracted text is bad OCR (it gives «87T» instead of «8π» and «*» instead of «x»). So everything below was read from the image of pages 1 and 3 of the PDF (pp. 337 and 339), rendered with `pdftoppm -r 110`.

- **Theorem 10**, p. 337: «If the Riemann hypothesis holds, then … (6.2) |ψ(x) − x| < (1/8π) √x log²x if 73.2 ≤ x».
  The same theorem has (6.1) for x ≥ 23·10⁸, (6.3) for θ with x ≥ 599, and the one-sided bounds (6.4) and (6.5).
- **Corollary 1**, p. 339: «If the Riemann hypothesis holds, then (6.18) |π(x) − li(x)| < (√x log x)/(8π) if 2,657 ≤ x».
- **The threshold inequalities are «≤»**, as TC006 (x ≥ 2657) and TC009 (x ≥ 73.2) use them.
- **The logarithm:** the paper follows the notation of Rosser and Schoenfeld [11] («adhere to the same notations»). That it is the natural one is the convention of that series; **it was not checked in [11]**.

## What this does NOT show

- Anything about GRH or RH. It only confirms that the statements tested by TC006, TC009 and TC010 are the ones Schoenfeld and Bach published.
- It does not review the proofs.

> **Note of 2026-11-25 (G2):** the PDFs were moved from `experiments/F2/fuentes/` to `fuentes-externas/F2/`, which is also in `.gitignore` and stays outside the data covered by the Merkle root. No F2 receipt cites those files: their hashes are in `F2.json` and `F2-b.json`.
