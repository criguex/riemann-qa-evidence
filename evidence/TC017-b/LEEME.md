# TC017-b (war): segunda corrida, con A2 parado otra vez

Recibo: `TC017-b.run.json` (código 0 de `correr_b.sh`; `resultados_faltantes`: `a2.json`). Registro previo: `prereg/TC017-b-war-axiomas-entorno-lineal.md`. Resultados: [`experiments/TC017/RESULTADOS.md`](../../experiments/TC017/RESULTADOS.md).

- **A1 terminó** y vale (`a1_print_axioms.tsv`), igual que en TC017.
- **A2 se paró a mano** el 2026-11-30 a las 08:29:31 UTC: `EnvironmentHeader.moduleNames` arma el arreglo de los 186 200 módulos en cada llamada y el paso no iba a terminar en días. Se repitió como `TC017-c` (`prereg/TC017-c-war-nombres-de-modulo.md`; anotado en `experiments/G2/corridas-repetidas.tsv`).
  - **Error al pararlo:** `kill -TERM` les llegó también a `/usr/bin/time`, `sellar.py` y `lake env` (el `pgrep -f` los encontró por su línea de comandos). Por eso `a2_entorno.tsv` no tiene las líneas `# fin_s` y `# codigo_salida`, y `a2_entorno.time` está vacío. `codigos.txt` dice 143.
- **A3 terminó**: `a3_guardian.json`, igual que en TC017.
- **Dos archivos van comprimidos**, sin cambiar su contenido: `TC017-b.out` (169 MB, salida del recibo) como `TC017-b.out.gz` (descomprimido da el SHA-256 del recibo; `TC017-b.out` está en `.gitignore`) y `b1_al_dia.tsv` (183 MB, log de un paso, fuera del recibo) como `b1_al_dia.tsv.gz`.
