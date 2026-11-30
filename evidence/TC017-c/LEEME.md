# TC017-c (war): la corrida que cuenta

Recibo: `TC017-c.run.json` (código 0, sin resultados faltantes). Registro previo: `prereg/TC017-c-war-nombres-de-modulo.md` (y los de TC017 y TC017-b). Resultados: [`experiments/TC017/RESULTADOS.md`](../../experiments/TC017/RESULTADOS.md).

- `TC017.json`: los veredictos de `resumen.py` (H1 a H5, H7, K3 y M).
- `a2.json`: lo que recalculó `axiomas-entorno-c` sobre el entorno de `Main`. `a2_volcado.tsv.gz`: una línea por cada una de las 2 701 132 constantes (nombre, axiomas recalculados y módulo).
- `a3_guardian.json`: el guardián de TC011 sin cambios (H7). `a3b_guardian.json`: el mismo guardián con las opciones del lakefile de Alpöge (paso nuevo de TC017-c).
- **Dos archivos van comprimidos**, sin cambiar su contenido: `TC017-c.out` (169 MB, salida del recibo) como `TC017-c.out.gz` (descomprimido da el SHA-256 del recibo; `TC017-c.out` está en `.gitignore`) y `b1_al_dia.tsv` (183 MB, log de un paso, fuera del recibo) como `b1_al_dia.tsv.gz`.
