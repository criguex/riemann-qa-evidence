# TC020-b-T3 (war): el build de la copia se paró a las 15,4 h

Recibo: `TC020-b-T3.run.json` (código −15, 55 655 s; `resultados_faltantes`: `TC020-T3.json`). Registro previo: `prereg/TC020-b-war-vigilante-y-herramientas.md`. Se repitió como **TC020-c-T3** (`prereg/TC020-c-war-t3-sin-quitar-la-exclusion.md`; 7 de 7, ver `experiments/TC020/RESULTADOS.md`). Anotado en `experiments/G2/corridas-repetidas.tsv`.

- `entorno`, `original_al_dia`, `sembrar` y `diff` salieron con 0. R = 402 módulos.
- **`build` no terminó.** La trampa T3 reemplaza la línea `run_cmd` de `BuildAid/D1.lean`, y esa línea agregaba `CompanionTheory` a la lista de exclusión de las sugerencias de biblioteca de Lean. En la copia, `CompanionTheory.AutomorphicTheory.ProductFormulaTheory.CuspidalExhaustion.EquivTripleProductOfIso` llevaba 59 767 s compilando (en B1, 19 s), y el build había rehecho 9 de los 402 módulos de R (`build.log`: «vigilante: 9 líneas Built»).
- **Lo paré por decisión de Cristian** (2026-12-02): `kill -STOP` al `bash` de `correr_b.sh` (PID 325250) a las 14:01:17 UTC, `kill -TERM` a `lake` (330241) y a su `lean` (331124), y al cerrar `build.tsv` (código 241) `kill -TERM` y `kill -CONT` al 325250. No corrieron los guardianes ni K2. El lanzador borró la copia `T3` al salir. `codigos.txt` no tiene la línea de `build` (su código está en `build.tsv`).
- **Comprimidos**, sin cambiar su contenido: `TC020-b-T3.out` (su SHA-256 descomprimido es el del recibo), `original_al_dia.tsv`, `build.tsv` y `build.log`. Los originales siguen en war.
