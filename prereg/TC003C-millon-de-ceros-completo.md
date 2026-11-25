# TC003C · Los ceros 300 001…1 000 000 que TC003 no cubrió, contra `zeros6`

Registrado el 2026-11-25, antes de escribir ningún script de esta prueba y de calcular nada de ella.

Uso de IA: el registro, las predicciones y los scripts los escribe un asistente de IA (Claude) a pedido de Cristian Guerra. Completa [TC003](TC003-millon-de-ceros-odlyzko.md) con el mismo método, las mismas tolerancias y los mismos controles. No modifica ningún archivo que usaron los recibos de TC003, TC004 o TC005.

## Alcance

Todos los n de 1 a 10⁶ que las siete ventanas y el bloque de TC003 no comprobaron (TC003 cubrió n = 1…300 000, 399 001…401 000, 499 001…501 000, …, 899 001…901 000, y 999 001…1 001 000):

| Tramo | n | cantidad |
|---|---|---|
| 1 | 300 001 … 399 000 | 99 000 |
| 2 | 401 001 … 499 000 | 98 000 |
| 3 | 501 001 … 599 000 | 98 000 |
| 4 | 601 001 … 699 000 | 98 000 |
| 5 | 701 001 … 799 000 | 98 000 |
| 6 | 801 001 … 899 000 | 98 000 |
| 7 | 901 001 … 999 000 | 98 000 |

Total: 687 000 ceros. Con los 313 000 de TC003 que están en n ≤ 10⁶ (300 000 + 6·2000 + 1000), se cubren los 10⁶ completos. Estimado: ~6 ms por cero y proceso (TC003: 314 000 ceros en 1116,9 s con 2 procesos y CPU compartida) ⇒ ~35 min con 2 procesos si hay CPU libre; con otros agentes corriendo, más.

## Entradas fijadas

- Tabla: `zeros6.gz` de Odlyzko (https://www-users.cse.umn.edu/~odlyzko/zeta_tables/zeros6.gz), la ya descargada en `evidence/TC003/zeros6.gz`. SHA-256 esperado: `6acacb4707c429bf368f32823a8eef0e0737b6318d3e144c78975a4986d155da`; se vuelve a verificar antes de usarla (verificado el 2026-11-25: coincide). Si no coincide, la prueba se detiene.
- Calculadora: python-flint 0.9.0 (FLINT 3.6.0), Python 3.13.18, Linux x86_64, `acb.zeta_zeros`, precisión 64 bits, bloques de 2000, `multiprocessing.Pool(2)`, `nice -n 10`. Comparación en `decimal.Decimal` (40 cifras).

## Ya visto antes de registrar (se declara)

De TC003 (314 000 ceros: 1…300 000 y siete ventanas de 2000): 0 fallos de H1; mayor diferencia 3,0336·10⁻⁹ (n = 999 569, que está en una ventana de TC003, no en este alcance); media 4,88·10⁻¹⁰; histograma por cajas de 10⁻⁹: 271 512 / 30 265 / 12 222 / 1 / 0; radio máximo 5,86·10⁻¹⁴; parte real ½ exacta en los 314 000; N(T) exacto en los 15 extremos; N(600 269,678) = 10⁶ y N(600 269,677) = 999 999; controles C1 a C4 respondieron. De la prueba de humo de TC003, el tiempo por cero. No se ha visto ninguna línea de la tabla ni ningún cero de FLINT dentro de los siete tramos de arriba, salvo el humo de TC003: el primer cero de los tramos que empiezan en 300 000 (el 300 000 mismo no está en el alcance; el humo tomó 20 000 ceros desde 300 000, o sea n = 300 000…319 999, de los que 300 001…319 999 están en el tramo 1: se vieron el primer cero del humo y el radio máximo del humo, no los valores).

## Hipótesis (sobre los 687 000 ceros del alcance; las mismas de TC003)

- **H1 · valores.** |γₙ(Odlyzko) − punto medio de FLINT| ≤ 4·10⁻⁹ + radio. Predicción: 0 fallos. Se reportan máximo, media, histograma por cajas de 10⁻⁹ y los índices que fallan.
- **H2 · conteo exacto.** Para el final e de cada tramo, con T_e el punto medio de γₑ y γₑ₊₁ de la tabla, `zeta_nzeros(T_e)` = e exacto (radio 0); para el inicio s de cada tramo, con T′ el punto medio de γₛ₋₁ y γₛ, `zeta_nzeros(T′)` = s − 1. Predicción: los 14 extremos exactos. Además se repite N(600 269,678) = 10⁶.
- **H3 · parte real** exactamente ½ (radio 0) en los 687 000. Predicción: todos.
- **H4 · radio** de la parte imaginaria ≤ 10⁻¹⁰. Predicción: todos.
- **H5 · cobertura.** Los índices de TC003 (en n ≤ 10⁶) y los de TC003C son disjuntos y su unión es exactamente {1, …, 10⁶}. Predicción: así (se comprueba con los dos archivos de FLINT).

## Controles (las mismas reglas de TC003; si uno no responde, esa parte es INVÁLIDA)

- **C1.** Un valor de la tabla +10⁻⁶ en un índice elegido con `random.Random(20261125).randrange` sobre los índices de este alcance: falla solo ahí.
- **C2.** Índices corridos en uno: falla ≥ 99 %.
- **C3.** Tolerancia 10⁻¹²: falla más del 50 %.
- **C4.** T = 600 269,677 da N = 999 999, no 10⁶.

## Qué se hace con el resultado

Igual que TC003: se publica tal cual, incluso los fallos con índice, los dos valores y la diferencia. No se cambian tolerancia (4·10⁻⁹), cota (10⁻¹⁰), alcance ni controles. Si un fallo aparece, se publica y se clasifica (error de la tabla o error de FLINT: no se decide aquí). Dice algo solo sobre la coincidencia entre una tabla y FLINT; nada sobre la verdad de RH.

## Evidencia que se guarda

`evidence/TC003C/`: recibos de `tools/evidencia.py` (cálculo y comparación), `resumen.json`, y `.gitignore` (archivos grandes con su SHA-256 en recibo y resultados). Scripts nuevos en `experiments/TC003C/`.
