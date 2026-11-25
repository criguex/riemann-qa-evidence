# TC003C · Resultados: los 687 000 ceros que faltaban, contra `zeros6`

Registro previo: [prereg/TC003C-millon-de-ceros-completo.md](../../prereg/TC003C-millon-de-ceros-completo.md), commit `11c3022`, hecho antes de escribir cualquier script. Scripts nuevos ([calcular.py](calcular.py), [comparar.py](comparar.py)): commit `ff08a21`, posterior al registro y anterior a correr; no se tocó ningún archivo de TC003, TC004 o TC005.
Ejecutada el 2026-11-25 en un contenedor Linux x86_64 en la nube (4 vCPU, compartido con otros agentes), Python 3.13.18, python-flint 0.9.0 (FLINT 3.6.0), 64 bits. Corrió un asistente de IA (Claude) a pedido de Cristian Guerra, con `tools/evidencia.py`; recibos en `evidence/TC003C/` (`TC003C-calculo.run.json`: 2039,1 s, código 0; `TC003C-comparacion.run.json`: 12,0 s, código 0; ambos con `cambios_sin_commit: false`).

## Entradas

- `zeros6.gz`: SHA-256 `6acacb4707c429bf368f32823a8eef0e0737b6318d3e144c78975a4986d155da`, verificado de nuevo antes de usarla (igual al registrado).
- Salida de FLINT (`evidence/TC003C/cache/flint.tsv`, ignorada): SHA-256 `13e55846b051e6f48ffefb17b243d4ae2138f1168925888f3d3efa932f3c23f5`, 687 000 filas. Diferencias (`difs.tsv`, ignorada): `0b7ced0680fecd2af3f7596eccaa49133905abc6123f4d172c494cc03ab3b9a4`. Resumen: [evidence/TC003C/resumen.json](../../evidence/TC003C/resumen.json), `3a7ccc45…baba`.

## Declaraciones

- Todo lo visto en TC003 está declarado en el registro (0 fallos, máxima 3,0336·10⁻⁹ en n = 999 569, etc.). Las predicciones eran la continuación de eso.
- El cálculo tardó 34 min con 2 procesos y `nice -n 10`, con otros agentes usando la CPU.
- La comparación recibe también la salida de FLINT de TC003 (`--previo`) solo para H5 (cobertura).
- `cero_1e6` en el resumen dice `None` para FLINT: el cero 10⁶ no está en este alcance (está en TC003).

## Hipótesis

| | Predicción registrada | Observado | Veredicto |
|---|---|---|---|
| H1 · valores | 0 fallos con \|tabla − FLINT\| ≤ 4·10⁻⁹ + radio en 687 000 | 0 fallos; mayor diferencia **3,0194·10⁻⁹** (n = 969 646); media 4,91·10⁻¹⁰; cajas de 10⁻⁹: [0,1) 592 907, [1,2) 66 654, [2,3) 27 433, [3,4) 6, ≥ 4: 0 | ✓ se cumple |
| H2 · conteo exacto | N(T) exacto en los 14 extremos; N(600 269,678) = 10⁶ | los 14 extremos dan el índice esperado con radio 0; N(600 269,678) = 1 000 000 | ✓ se cumple |
| H3 · parte real | ½ exacta en los 687 000 | 687 000 de 687 000 | ✓ se cumple |
| H4 · radio | ≤ 10⁻¹⁰ | máximo 5,862·10⁻¹⁴; 0 sobre la cota | ✓ se cumple |
| H5 · cobertura | TC003 (n ≤ 10⁶) y TC003C disjuntos, unión = {1…10⁶} | 313 000 + 687 000, intersección 0, unión 1 000 000 = {1…10⁶} | ✓ se cumple |

## Controles

| | Qué se rompió | Predicción | Observado | Veredicto |
|---|---|---|---|---|
| C1 | un valor +10⁻⁶ (índice 309 973, semilla 20261125) | falla solo ahí | 1 fallo, en 309 973 | ✓ |
| C2 | índices corridos en uno | ≥ 99 % fallan | 687 000 de 687 000 (100 %); diferencia máxima 1,798 | ✓ |
| C3 | tolerancia 10⁻¹² | más del 50 % | 685 874 de 687 000 (99,84 %) | ✓ |
| C4 | T = 600 269,677 | N = 999 999 | `999999.000000000000` | ✓ |

## Cobertura entre TC003 y TC003C

Con TC003 (313 000 ceros con n ≤ 10⁶; sus ventanas llegan hasta n = 1 001 000, 1000 ceros más, fuera del millón) y TC003C (687 000), quedan cubiertos **los 10⁶ ceros, n = 1…1 000 000** (H5), cada uno contra `zeros6` en 4·10⁻⁹ + radio, con parte real ½ exacta en cada bola.

## Observaciones no previstas (sin interpretar)

- Igual que en TC003: la mayor diferencia queda a 1·10⁻⁹ de la tolerancia y hay 27 439 casos (4,0 %) por encima de 2·10⁻⁹; la media es casi idéntica (4,91·10⁻¹⁰ frente a 4,88·10⁻¹⁰). La mayor diferencia de los 10⁶ ceros es la de TC003 (3,0336·10⁻⁹, n = 999 569).

## Qué dice y qué no dice

- **Dice:** los primeros 10⁶ ceros de `zeros6` coinciden con FLINT (bolas de 64 bits) dentro de 4·10⁻⁹ + radio, todos con parte real ½ exacta, y el conteo exacto N(T) coincide en los extremos de cada tramo y en 600 269,678 (= 10⁶).
- **No dice:** nada sobre la verdad de la hipótesis de Riemann. El conteo exacto se comprobó en los extremos de tramo, no en cada cero; la completitud entre extremos descansa en el orden de la tabla y en N. FLINT es herramienta y guardia a la vez. No es una reproducción independiente: la corrió su autor con ayuda de IA.
