# TC021-c2 (war): X2 acepta; CMP y CM1 frenados por disco

Recibo: `TC021-c2.run.json` (código 0). Registro previo: `prereg/TC021-c2-con-leche-un-proceso.md` (con su adenda 1). Resultados: [`experiments/TC021-c/RESULTADOS-c2.md`](../../experiments/TC021-c/RESULTADOS-c2.md).

- **`cmp_desafio` y `cm1_mutante` salieron con 75:** los paró el freno de disco (`freno_c.py`, C: bajo 8 GB libres). No son rechazos. `TC021-c2.json` los marca `FRENADO`.
- **Comprimidos**, sin cambiar su contenido: `TC021-c2.out` (1,17 GB; salida del recibo) como `TC021-c2.out.gz` (descomprimido da el SHA-256 del recibo; `TC021-c2.out` está en `.gitignore`), y los logs de pasos `al_dia.tsv`, `c0_statements.tsv`, `x2_cinco.tsv`, `cmp_desafio.tsv` y `limpiar.tsv` como `.gz`. `sha256-crudos.txt` tiene los SHA-256 de todos los archivos tal como estaban en war.
- **`TC021-c2.vigia.tsv` y `TC021-c2.lanzador.log`:** copiados de `/home/nse/alpoge_piloto/` en war. El vigía tiene la columna nueva `c_libre_gb`.
