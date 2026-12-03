# TC017 (war): corrida con A2 parado

Recibo: `TC017.run.json` (código 0 de `correr.sh`; `resultados_faltantes`: `a2.json`). Resultados y veredictos: [`experiments/TC017/RESULTADOS.md`](../../experiments/TC017/RESULTADOS.md).

- **A1 terminó** y vale: `a1_print_axioms.tsv`.
- **A2 se paró a mano** (`kill -TERM`, 2026-11-30 05:57:56 UTC, código 143): la herramienta copiaba un arreglo de 2,7 millones de casillas en cada vuelta del paso 3 y no iba a terminar en un mes. Se repitió como `TC017-b` con `axiomas-entorno-b` (registro previo `prereg/TC017-b-war-axiomas-entorno-lineal.md`; anotado en `experiments/G2/corridas-repetidas.tsv`).
- **A3 terminó**: `a3_guardian.json`.
- **Dos archivos van comprimidos**, sin cambiar su contenido:
  - `TC017.out` (168 MB, salida del recibo) pasa el límite de GitHub. Va como `TC017.out.gz`; `gunzip -c TC017.out.gz | sha256sum` da el SHA-256 del recibo (`b29d0175…1da7`). `TC017.out` está en `.gitignore`, así que `verificar.py` lo cuenta como «no se versiona por diseño».
  - `b1_al_dia.tsv` (183 MB, el log del paso que repasa el build; no está en el recibo) va como `b1_al_dia.tsv.gz`.
- El vigía de memoria del lanzador escribió fuera del repo (`/home/nse/alpoge_piloto/TC017.vigia.tsv`, en war); las cifras que se citan están en el `RESULTADOS.md`.
