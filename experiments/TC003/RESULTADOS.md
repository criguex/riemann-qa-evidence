# TC003 · Resultados: ceros de ζ con FLINT contra `zeros6` de Odlyzko (314 000 de los 10⁶)

Registro previo: [prereg/TC003-millon-de-ceros-odlyzko.md](../../prereg/TC003-millon-de-ceros-odlyzko.md), commit `7b47a14`, hecho antes de descargar la tabla. Scripts: [calcular.py](calcular.py) y [comparar.py](comparar.py), commit `1f43383`, hechos antes de correr.
Ejecutada el 2026-11-25 en un contenedor Linux x86_64 en la nube (4 vCPU, compartido con otros procesos), Python 3.13.18, python-flint 0.9.0 (FLINT 3.6.0), precisión 64 bits. Corrió un asistente de IA (Claude) a pedido de Cristian Guerra, con `tools/evidencia.py`; recibos en `evidence/TC003/` (`TC003-calculo.run.json`: 1116,9 s, código 0; `TC003-comparacion.run.json`: 6,3 s, código 0; ambos con `cambios_sin_commit: false`).

## Entradas

- `zeros6.gz`: SHA-256 `6acacb4707c429bf368f32823a8eef0e0737b6318d3e144c78975a4986d155da`, **igual al registrado**; 2 001 052 líneas. No se sube (14 MB); URL en el registro.
- Salida completa de FLINT (`evidence/TC003/cache/flint.tsv`, ignorada por tamaño): SHA-256 `5f0fc1b9e7fc35fdb17cefdeb93594ebf0864c57dd3d45b30d7083915a49ca65`, 314 000 filas. Todas las diferencias (`difs.tsv`, ignorada): SHA-256 `d28830c6d16ca55b939f9ef3f99d4cc6171a6053a151efe6207b25cc5d001f14`. Resumen: [evidence/TC003/resumen.json](../../evidence/TC003/resumen.json), SHA-256 `94009fb4…755c`. Se regeneran con los comandos de los recibos.

## Declaraciones

- **Alcance menor que el del plan.** No se verificaron los 10⁶ ceros: se registró antes de correr un alcance de 314 000 (n = 1…300 000 y siete ventanas de 2000 ceros, la última con los ceros 999 001…1 001 000). **Los ceros 300 001…398 999, 401 001…498 999 y así hasta 998 999 no se comprobaron.** Motivo: ~6 ms por cero y por proceso, unos 50 min para 10⁶ con dos procesos, sobre los ~20 min fijados.
- **Prueba de humo** (antes de registrar, en rangos que no son los de la prueba): 2000 ceros desde 500 000 (12,9 s), 2000 desde 900 001 (12,4 s) y 20 000 desde 300 000 (115 s). Se vieron el primer cero de cada tramo y los radios máximos; el cero 300 000 está en el bloque contiguo. Declarado en el registro.
- **Desviación de proceso:** el `.gitignore` de `evidence/TC003/` entró en el mismo commit que el registro (`7b47a14`), no en uno aparte. No cambia ninguna predicción.
- Corrieron dos procesos de cálculo con `nice -n 10`; la duración (18,6 min) incluye la competencia con otros agentes por la CPU.

## Hipótesis

| | Predicción registrada | Observado | Veredicto |
|---|---|---|---|
| H1 · valores | 0 fallos con \|tabla − FLINT\| ≤ 4·10⁻⁹ + radio, en los 314 000 ceros | 0 fallos; mayor diferencia **3,0336·10⁻⁹** (n = 999 569); media 4,88·10⁻¹⁰; histograma por cajas de 10⁻⁹: [0,1) 271 512, [1,2) 30 265, [2,3) 12 222, [3,4) 1, ≥ 4: 0 | ✓ se cumple |
| H2 · conteo exacto | N(T) exacto en los 15 extremos de bloque y ventana, y N(600 269,678) = 10⁶ | los 15 extremos dan exactamente el índice esperado (radio 0); N(600 269,678) = 1 000 000 exacto | ✓ se cumple |
| H3 · parte real | ½ exacta (radio 0) en las 314 000 bolas | 314 000 de 314 000 | ✓ se cumple |
| H4 · radio | radio de la parte imaginaria ≤ 10⁻¹⁰ | máximo 5,86·10⁻¹⁴; 0 sobre la cota | ✓ se cumple |
| H5 · tabla | 2 001 052 líneas, estrictamente crecientes | 2 001 052, crecientes | ✓ se cumple |

El cero 10⁶: FLINT 600 269,6770124449554941748 (± 5,7·10⁻¹⁴); tabla 600 269,677012445. El cero 10⁶ + 1: FLINT 600 270,30109071170; tabla 600 270,301090712.

## Controles

| | Qué se rompió | Predicción | Observado | Veredicto |
|---|---|---|---|---|
| C1 | un valor de la tabla +10⁻⁶ (índice 4987, semilla 20261125) | falla solo en ese índice | 1 fallo, en 4987 | ✓ el comparador lo detecta |
| C2 | índices corridos en uno | ≥ 99 % fallan | 314 000 de 314 000 (100 %); diferencia máxima 6,887 | ✓ |
| C3 | tolerancia 10⁻¹² | más del 50 % falla | 313 481 de 314 000 (99,83 %) | ✓ |
| C4 | T = 600 269,677 (el límite del plan) | N = 999 999, no 10⁶ | `999999.000000000000` | ✓ el contador distingue el criterio defectuoso del corregido |

Los cuatro controles respondieron, así que el comparador no está dormido.

## Observaciones no previstas (sin interpretar)

- La mayor diferencia (3,03·10⁻⁹) está a 1·10⁻⁹ de la tolerancia, igual que en la prueba A con `zeros1` (2,998·10⁻⁹); la media (4,9·10⁻¹⁰) es casi la de B2 para `zeros1` (4,9·10⁻¹⁰, medida distinta: aquí la diferencia absoluta media, allá la de las cajas por altura). La tabla `zeros6` en estos tramos se comporta como `zeros1`.
- Las diferencias por encima de 2·10⁻⁹ son 12 223 de 314 000 (3,9 %); el redondeo a 9 decimales solo explicaría hasta 5·10⁻¹⁰. Como en B2, la tabla tiene un error real mayor que el redondeo pero dentro de lo declarado. No se investigó el origen.

## Qué dice y qué no dice

- **Dice:** en 314 000 ceros (los primeros 300 000 y siete ventanas de 2000 hasta el cero 1 001 000), la tabla `zeros6` de Odlyzko y FLINT coinciden dentro de 4·10⁻⁹ + radio; la parte real de todas las bolas es ½ exacta; N(T) es exacto en los extremos; el cero 10⁶ es el 10⁶ y N(600 269,678) = 10⁶, mientras que el límite del plan (600 269,677) da 999 999 (DEF-09 confirmado).
- **No dice:** nada sobre la verdad de la hipótesis de Riemann. No cubre los 10⁶ ceros (69 % sin comprobar). La segunda fuente es una tabla, pero FLINT es herramienta y guardia a la vez: un error compartido por FLINT no se vería. No es una reproducción independiente: la corrió su autor con ayuda de IA.
