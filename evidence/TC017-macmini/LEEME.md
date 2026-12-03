# TC017-macmini · corrida parada (Mac mini, 26-nov-2026 03:44 a 03:45 UTC)

Empezó a las 03:44:04 UTC desde `experiments/TC017/lanzadores-macmini/cadena.sh` (commit `7e81258`). A los 40 s, mirando esta carpeta por ssh, vi que `experiments/TC017/correr_macmini.sh` manda el volcado de `axiomas-entorno` (`--volcar $OUT/h6_cache.tsv`) al mismo archivo donde `sellar.py` escribe el log del paso `h6_cache`, y que pasa lo mismo con `h6_fuente` y con `h6_diferencias`. Es el error F15 de TC022a, repetido (FINDINGS F20).

La paré con `kill -TERM` a las 03:45:21 UTC, antes de que `axiomas-entorno` escribiera el volcado. `tools/evidencia.py` murió con ella: **no hay recibo** (`TC017-macmini.run.json`). Quedan como estaban:

- `entorno.tsv` (código 0) y `codigos.txt`.
- `h6_cache.tsv`: el log sellado del primer paso pesado, hasta «771134 constantes».
- `video/TC017-macmini.cast`: la grabación hasta la parada.
- `TC017-macmini.out` y `.err`, vacíos.

No se había creado `~/Projects/tc017-control`. La parte de la Mac mini se repitió como `TC017-macmini-b`, con `correr_macmini_b.sh` (solo cambian los nombres de los archivos) y su registro previo `prereg/TC017-b-macmini-nombres-de-archivo.md`. Cuenta esa corrida.
