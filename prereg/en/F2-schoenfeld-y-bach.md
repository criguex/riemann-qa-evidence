Translation of [prereg/F2-schoenfeld-y-bach.md](../F2-schoenfeld-y-bach.md), registered on 2026-11-25. Translated with AI assistance after registration; the Spanish original is the registered document and prevails.

# Test F2 · Schoenfeld 1976 and Bach 1990 at the source

Registered on 2026-11-25, before having Schoenfeld's PDF. **Bach's was already read before this registration (declared below).**

AI use: written by an AI assistant (Claude Code on Cristian's Mac, Opus 5.5) at the request of Cristian Guerra.

## Why

In F1, AMS answered 403 to the direct download. Cristian downloaded the PDFs from his browser to `~/Downloads`.
The script copies them to `experiments/F2/fuentes/`, which is not committed for copyright reasons, and keeps their SHA-256 and the passages that contain the strings fixed here.

| Id | Source | Expected file |
|---|---|---|
| B1 | E. Bach, "Explicit bounds for primality testing and related problems", Math. Comp. 55 (1990), 355–380, DOI 10.1090/S0025-5718-1990-1023756-8 | `bach1990.pdf` |
| S1 | L. Schoenfeld, "Sharper bounds for the Chebyshev functions θ(x) and ψ(x). II", Math. Comp. 30 (1976), 337–360, DOI 10.1090/S0025-5718-1976-0457374-X | `schoenfeld1976.pdf` |

## Claims and predictions

| Id | Repo claim | Where | Prediction |
|---|---|---|---|
| B-A | Under GRH, every odd composite n has a strong witness a ≤ 2 ln² n | TC010, H1 | **CONFIRMED** (already seen, see below) |
| S-A | Under RH, \|π(x) − li(x)\| < √x·ln x/(8π) for x ≥ 2657, and it is **Corollary 1** | TC006 | **CONFIRMED** (already confirmed second-hand by Johnston in F1) |
| S-B | Under RH, \|ψ(x) − x\| < √x·ln²x/(8π) for x ≥ 73.2 | TC009, H6 and d2 | **CONFIRMED** for the bound and for the threshold 73.2 |
| S-C | The one for ψ is **Theorem 10** | TC009 | Low confidence. The number the paper gives is published |

## Rules

- Passages with: B1 `witness`, `2 log` and `Theorem 2`; S1 `2657`, `73.2`, `8` next to `pi` or `π`, `Corollary 1` and `Theorem 10`.
- If the extracted text loses exponents (the PDF is a scan with OCR), the exponent is read from the page image. `RESULTADOS.md` says which page.
- If the file for a source is missing, its claims stay SIN_ARCHIVO (no file), and it is repeated as F2-b when the file arrives.

## Seen before registering (declared)

- B1 has already been read. The consequence of Theorems 2 and 3 (pp. 372–373) says that, if ERH is true, every composite m has a witness "in the sense of [30 or 43]" (Miller, or Solovay–Strassen) that is "at most 2 log² m".
  In the extracted text the "²" is lost, and it was seen in the image of pages 18 and 19 of the PDF.
  The prediction for B-A is written after having seen it: **it does not count as a prediction**.
- S1 has not been opened. Of Corollary 1, only what Johnston quotes (F1) is known.
