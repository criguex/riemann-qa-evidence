Spanish original: [LEEME.md](LEEME.md). Translated with AI assistance; if they differ, the Spanish original prevails.

# Smoke tests of the build phase (Mac mini, 2026-11-25)

These are not registered runs: they are what was seen **before** registering TC017, TC019, TC020 and TC021, and it is declared in each pre-registration («Already seen before registering»). They were copied as they were from the Mac mini (`~/Projects/fase-build-humo/`), without a `tools/evidencia.py` receipt.

- `experiments/TC021/humo/`: `medidas.tsv` (time and RSS of each step of `humo_macmini.sh`; the `leankernel_*` rows are from the first version of `ReplayExport.lean`, which did not compile with v4.33.1, and the `leankernel2_*` rows from the adapted one), `tamanos.tsv` and `entorno.txt` (versions and SHA-256 of the tools).
- `experiments/TC019/humo/`: Comparator on the toy challenge (`config_ok.json`, accepted; `config_untercio.json`, rejected) and `precompilar.log` (the traps and challenges from `generar.py` compile).
- `experiments/TC017/humo/axiomas-entorno-juguete.json`: `axiomas-entorno` on the toy module `TrampaUsa` (controls K1 and K2).
- `experiments/TC020/dependientes-arbol-alpoge.json`: `dependientes.py` on the alpo.ge tree (depth and reverse closure of 304 candidates).
