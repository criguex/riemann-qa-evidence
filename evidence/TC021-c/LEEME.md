# TC021-c (war): corrida cortada por un pánico del kernel de WSL

Registro previo: `prereg/TC021-c-con-leche.md`. Resultados: [`experiments/TC021-c/RESULTADOS.md`](../../experiments/TC021-c/RESULTADOS.md). Repetición: `TC021-c2`.

- **No hay recibo `TC021-c.run.json`** ni `TC021-c.json`: `tools/evidencia.py` y `correr.sh` murieron con WSL el 2026-12-03 a las 02:13:45 UTC, durante el paso `x_main`. Lo que hay es lo que los pasos alcanzaron a escribir.
- **Pasos completos** (con `# codigo_salida` en su `.tsv`; códigos en `codigos.txt`): `entorno`, `al_dia`, `c0_statements`, `k0_base`, `k0_mut`, `k1_build`, `k1_bueno`, `k1_trampa`.
- **`x_main.tsv` está cortado:** la última línea es de los 1 562,72 s y no tiene `# fin_s` ni `# codigo_salida`; `x_main.time` está vacío. No corrieron `generar`, `cmp_desafio`, `cm1_mutante`, `limpiar` ni `resumen`. El árbol de B1 no se tocó (X solo lee y `generar` no corrió).
- **`infra-kernel-panic.txt`:** el informe que WSL dejó en `%LOCALAPPDATA%\Temp\wsl-crashes\kernel-panic-1796264025-{92529016-dff1-4561-bf0e-a52568228964}.txt` (21:13:45 hora de Colombia), copiado sin cambios salvo una primera línea con su nombre, hora y tamaño.
- **`TC021-c.vigia.tsv` y `TC021-c.lanzador.log`:** copiados de `/home/nse/alpoge_piloto/` en war. El lanzador no tiene la línea `fin`.
- **Comprimidos**, sin cambiar su contenido: `TC021-c.out` (309 MB), `al_dia.tsv` (183 MB) y `c0_statements.tsv` (144 MB), como `.gz`. `sha256-crudos.txt` tiene los SHA-256 de todos los archivos tal como estaban en war, antes de comprimir.
