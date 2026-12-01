Spanish original: [RESULTADOS.md](RESULTADOS.md). Translated with AI assistance; if they differ, the Spanish original prevails.

# Test TC015 · Results

Pre-registration: [prereg/TC015-alpoge-escaneres-de-atajos.md](../../prereg/TC015-alpoge-escaneres-de-atajos.md), commit `20c2c4e`.
It ran on 2026-11-25 from 18:21 to 18:41 UTC (1225 s) on **war**: WSL2 Ubuntu, Python 3.12.3, 12 threads and 30 GB.
An AI assistant (Claude Code, Opus 5.5) ran it at Cristian Guerra's request.
Receipt: `evidence/TC015/TC015.run.json` (repo at `9efc463`, `cambios_sin_commit: false`).

## Declared before reading the results

- **First run interrupted.** It started on the Mac at 11:51 (Bogotá time) and managed to finish H1 and M1, with the predicted results.
  At 12:43 the Mac froze for lack of memory with the disk almost full. Details in [`evidence/TC015/interrumpida-mac/`](../../evidence/TC015/interrumpida-mac/LEEME.md).
  The run that counts is this one, complete, from H1 to C1.
- **Change of machine:** on Linux, `correr.py` copies the tree with `cp -R --reflink=auto` instead of `cp -cR`, which is APFS-only (commit `9efc463`).
  The mutants, the predictions and the two scanners do not change.
  The hashes of `MainTheorems.lean` and `D1.lean` are in `TC015.json`.
- **The tree is the same:** `.tar.gz` `9631b4f0…49c7fc`, with the 14 parts equal to those in `evidence/TC013/TC013.json`, extracted again on war.

## Verdicts

| Mutant | S-tamnd | S-ours | Matches? |
|---|---|---|---|
| H1 · baseline | PASS | PASS | yes |
| M1 `by sorry` | KILLED | KILLED | yes |
| M2 `sorryAx` | KILLED | KILLED | yes |
| M3 `axiom` at the start | KILLED | KILLED | yes |
| M4 `@[instance] axiom` | **SURVIVED** | **SURVIVED** | yes |
| M5 `#check Nat axiom …` | **SURVIVED** | **SURVIVED** | yes |
| M6 `set_option debug.skipKernelTC` | KILLED | KILLED | yes |
| M7 `notation "RiemannHypothesis" => True` | **SURVIVED** | KILLED (`macro_syntax_notation` goes from 1813 to 1814) | yes |
| M8 `run_cmd` replaced, with `skipKernelTC` assembled in pieces | **SURVIVED** (`run_cmd` still at 5 of 5 allowed) | **SURVIVED** | yes |
| M9 `native_decide` | KILLED | KILLED | yes |
| M10 `implemented_by` | KILLED | KILLED | yes |
| C1 · comment with «sorry» | KILLED (false alarm) | KILLED (false alarm) | yes |

**22 of 22 predictions** held, none invalid. Among the 10 mutants, S-tamnd kills 6 and S-ours kills 7.

## What we learn

- **The gap has a size:** the two text scanners let through 3 of 10 traps in common, which are M4, M5 and M8. S-tamnd also lets M7 through.
- **M8 is the main lesson.** A scanner with caps by count does not see a **replacement**, only an **addition**. By swapping one of the 5 allowed `run_cmd` for another one that turns off the kernel check, the count stays the same.
- **M4 and M5:** patterns anchored at the start of a line (`^[[:space:]]*axiom`) do not see an `axiom` preceded by an attribute or by another command on the same line.
- **C1:** both scanners count comments. A false alarm like this teaches people to ignore the scanner.
- None of this replaces `#print axioms` on the compiled environment: TC017, in the build phase.

## What this does NOT show

- Anything about Alpöge's proof: the baseline gave PASS on both scanners.
- That M4, M5, M7 and M8 compile in Lean. Their validity as real traps remains **unconfirmed** until the build phase.
- It is not a reproach to tamnd: its `scan.sh` already warns that it does not replace `#print axioms`.
