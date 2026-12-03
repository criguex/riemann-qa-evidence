# TC019-b (war): Comparator no llegó a correr

Recibo: `TC019-b.run.json` (código 0 de `correr_b.sh`, 176 s). Registro previo: `prereg/TC019-alpoge-comparator.md` (con su adenda del 30-nov). Se repitió como **TC019-b2** (`prereg/TC019-b2-war-path-de-systemd-run.md`; anotado en `experiments/G2/corridas-repetidas.tsv`).

- **Las 8 corridas (`base`, `M1` a `M5`, `C1`, `C2`) salieron con 2 en 0,00 s**, con `bash: -c: line 1: syntax error near unexpected token '('`. El prefijo de `systemd-run` de `correr_b.sh` lleva `-E PATH=$PATH` sin comillas, y el PATH de WSL trae `/mnt/c/Program Files (x86)/…`. Comparator no corrió: no hay veredictos. `TC019-b.json` las marca INFRA «sin clasificar». FINDINGS F25.
- `entorno`, `generar`, `al_dia_con_QA` (`lake build --no-build Main` con los archivos de `Supplements/QA`) y `limpiar` (borrarlos y `lake build --no-build Main` otra vez) salieron con 0: el árbol de B1 quedó como estaba.
- **Tres archivos van comprimidos**, sin cambiar su contenido: `TC019-b.out` (337 MB, salida del recibo) como `TC019-b.out.gz` (descomprimido da el SHA-256 del recibo, `4a697dd7…`), y los logs `al_dia_con_QA.tsv` y `limpiar.tsv` (183 y 182 MB, los avisos de Lake al repasar los 183 893 trabajos) como `.tsv.gz`. Los originales siguen en war.
