Translation of [prereg/TC017-b-macmini-nombres-de-archivo.md](../TC017-b-macmini-nombres-de-archivo.md), registered on 2026-11-25. Translated with AI assistance after registration; the Spanish original is the registered document and prevails.

# TC017-b · The Mac mini part again, with the file names fixed

Registered on 2026-11-25 (Colombia time; 2026-11-26 03:5x UTC), **after** stopping the first run `TC017-macmini` and before running `TC017-macmini-b`. It complements [TC017-alpoge-axiomas.md](TC017-alpoge-axiomas.md), which is not edited.

AI use: written and run by an AI assistant (Claude Code, Opus 5.5, subagent on Cristian's MacBook, with ssh to the Mac mini) at the request of Cristian Guerra. **It is not an independent reproduction.**

## What happened in TC017-macmini

`experiments/TC017/correr_macmini.sh` has two steps where the command writes to the **same file** as the sealed log of its step (`sellar.py` writes to `$OUT/<paso>.tsv`):

- `paso h6_cache … --volcar $OUT/h6_cache.tsv` (and the same with `h6_fuente`): `axiomas-entorno` opens that file with `IO.FS.Handle.mk f .write` (which truncates it) and writes the 771,134-line dump, while `sellar.py` keeps writing the time and the output of `/usr/bin/time -l` at its own position. The dump and the log end up mixed: it is error F15 of TC022a, repeated.
- `paso h6_diferencias … > $OUT/h6_diferencias.tsv`: the same clash with the output of `comm`.

I saw it 40 s into the run, looking at the folder over ssh (the first heavy step had not yet written the dump), and stopped it with `kill -TERM` (at 03:45:21 UTC). `tools/evidencia.py` died with it: **there is no receipt** (`TC017-macmini.run.json` does not exist). The folder `evidence/TC017-macmini/` stays as it was, with a note. `~/Projects/tc017-control` had not been created.

The error is mine: the TC017 smoke test ran `axiomas-entorno` on its own on the toy, never the whole `correr_macmini.sh`, and I did not check the names when launching.

## Seen before this pre-registration

Only two lines of the first heavy step, on the cache copy: `importado Statements: 10499 módulos en 37 s` and `771134 constantes`. The `entorno` step (versions and SHA-256). Nothing about axioms, the source, or the controls.

## What is run

- `experiments/TC017/correr_macmini_b.sh`: a copy of `correr_macmini.sh` with **three name changes**, nothing else: the dumps go to `h6_cache_volcado.tsv` and `h6_fuente_volcado.tsv`, and the comparing step is called `h6_comm` (its output is still `h6_diferencias.tsv`, which is what `resumen.py` reads). The steps `h6_cache` and `h6_fuente` keep their names because `resumen.py` looks at their codes. `correr_macmini.sh` and `resumen.py` are not touched.
- Same copies (TC018 with cache and TC022a/B from source, read-only), same tool (`axiomas-entorno`, the same binary), same `--extra` constants, same `LEAN_NUM_THREADS=4` and the controls folder in the same place (`~/Projects/tc017-control`, which never came to exist).
- Receipt: `tools/evidencia.py --id TC017-macmini-b`, with the terminal recorded by asciinema, from `experiments/TC017/lanzadores-macmini/tc017-macmini-b-lanzar.sh`, on the Mac mini, on the clone `~/Projects/riemann-qa-evidence-macmini` with this pre-registration already committed.

## Predictions

Those for H6, K1 and K2 in [TC017-alpoge-axiomas.md](TC017-alpoge-axiomas.md), **unchanged**: H6, recomputed axioms equal in all constants common to cache and source, also in the 4 TC022a declarations with a different proof (0.9); K1 and K2 respond. The rest of TC017 (H1 to H5, H7, K3, M) belongs to war.
