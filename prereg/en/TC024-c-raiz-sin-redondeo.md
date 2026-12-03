Translation of [prereg/TC024-c-raiz-sin-redondeo.md](../TC024-c-raiz-sin-redondeo.md), registered on 2026-11-25. Translated with AI assistance after registration; the Spanish original is the registered document and prevails.

# TC024-c · H4 again: the page's square root without the harness's rounding

Registered on 2026-11-25, **after** seeing TC024-b and before running TC024-c. It complements [TC024-estres-de-candados.md](TC024-estres-de-candados.md) and [TC024-b-repeticion-h3-y-h4.md](TC024-b-repeticion-h3-y-h4.md), which are not edited.

AI use: written and run by an AI assistant (Claude Code, Opus 5.5) at the request of Cristian Guerra.

Translator's note on names: «guerra» in the Spanish original is the machine called "war" in other pre-registrations; this translation writes "war".

## What happened in TC024-b

TC024-b ended with code 0 and H3 complete. In H4, the R cases of 110, 120, 130, 140 and 150 bits came out "false", and 4 of them counted as failed predictions. Looking at `evidence/TC024-b/h4.json`, the cause is in the **harness**, not in the page: the case returned the root as text (`String(raiz(n))`), and `correr()` in `pagina_b.mjs` applies `JSON.parse` to every text that comes back, so the root arrived converted into a 53-bit Number (for example, 20801235657477230 instead of 20801235657477233) and the oracle compared it rounded. With roots of 2⁵³ or more (n of about 106 bits or more), the harness could not see a correct root. The error is mine.

## Already seen

All of TC024-b: H3 complete (29 of 29 cells with a prediction as predicted, and FLINT opened M4 in 39.9 s) and H4 complete, including the R times: from 110 to 140 bits the page finished in less than 14 ms, at 150 bits in 286 ms, and from 160 bits it hung.

## What is run

- `experiments/TC024/pagina_c.mjs`: a copy of `pagina_b.mjs` with **a single line changed** in the R cases: they return `JSON.stringify(String(raiz(n)))`, so that `JSON.parse` returns the text and the oracle compares with BigInt. Same predictions.
- All of H4 is run again (with the same TC024 oracle), so the H4 result comes out of a single run.
- `experiments/TC024/analizar_c.py`: `analizar.py` unchanged, with TC024's H1, H2 and C-VER, TC024-b's H3 and TC024-c's H4.
- Receipt: `tools/evidencia.py --id TC024-c`, on war, on a clean clone with the evidence of TC024 and TC024-b committed.

## Predictions

The same as in the TC024 pre-registration, unchanged: R from 40 to 140 bits, ok; 150 and 160 bits, no prediction; from 170 to 1024 bits, hangs; 2048 bits, exception. For the rest of H4 the same as in TC024-b is expected. H4 counts from TC024-c; TC024-b's stays in its `h4.json`.
