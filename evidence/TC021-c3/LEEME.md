# TC021-c3 (war): CMP acepta y CM1 rechaza

Recibo: `TC021-c3.run.json` (código 0). Registro previo: `prereg/TC021-c3-con-leche-comparar.md`. Resultados: [`experiments/TC021-c/RESULTADOS-c3.md`](../../experiments/TC021-c/RESULTADOS-c3.md).

- **Comprimidos**, sin cambiar su contenido: `TC021-c3.out` (1,7 GB; salida del recibo) como `TC021-c3.out.xz` (con gzip pasaba de 100 MB, el límite de GitHub; descomprimido da el SHA-256 del recibo; `TC021-c3.out` está en `.gitignore`), y los logs de pasos `al_dia.tsv`, `cmp_desafio.tsv`, `cm1_mutante.tsv` y `limpiar.tsv` como `.gz`. `sha256-crudos.txt` tiene los SHA-256 de todos los archivos tal como estaban en war.
- **`TC021-c3.vigia.tsv` y `TC021-c3.lanzador.log`:** copiados de `/home/nse/alpoge_piloto/` en war.
