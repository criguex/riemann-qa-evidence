# TC003 · Ceros de ζ con FLINT contra la tabla `zeros6` de Odlyzko (hasta el cero 10⁶)

Registrado el 2026-11-25, antes de descargar la tabla y antes de calcular cualquiera de los valores de abajo.

Uso de IA: el registro, las predicciones y los scripts los escribe un asistente de IA (Claude) a pedido de Cristian Guerra. Corrige el TC-003 del plan externo v1.0 según [REVISION.md](../plan-externo/v1.0/REVISION.md): DEF-03 (la parte real es ½ exacta, la incertidumbre está solo en la parte imaginaria), DEF-09 (se define por índice, no por «t ≤ 600 269,677», que deja fuera el cero 10⁶) y DEF-08 (FLINT es herramienta y guardia a la vez; aquí la otra fuente es la tabla de Odlyzko).

## Entradas fijadas

- Tabla: Andrew Odlyzko, `zeros6.gz` (2 001 052 ceros, ±4·10⁻⁹ declarado), https://www-users.cse.umn.edu/~odlyzko/zeta_tables/zeros6.gz. SHA-256 esperado del `.gz`: `6acacb4707c429bf368f32823a8eef0e0737b6318d3e144c78975a4986d155da` (de `docs/INVENTARIO.md`, líneas 138 y 192). **Si el hash no coincide, la prueba se detiene y se registra.** Se descarga con `curl --cacert "$(python -m certifi)"`. No se sube al repo (14 MB): se guardan hash y URL.
- Calculadora: python-flint 0.9.0 (FLINT 3.6.0), Python 3.13.18, Linux x86_64, `acb.zeta_zeros(n, num)` y `arb.zeta_nzeros`. Precisión 64 bits (como en la prueba A).
- Comparación en `decimal.Decimal` (40 cifras), no en flotante: es la lección de B → B2. FLINT guarda el punto medio como texto de 25 cifras significativas y el radio.

## Alcance: por qué no son los 10⁶ completos

Prueba de humo (rangos que no son de la prueba, valores no registrados; se declara que el asistente los vio): `zeta_zeros(500000, 2000)` 12,9 s; `zeta_zeros(900001, 2000)` 12,4 s; `zeta_zeros(300000, 20000)` 115 s, con otra carga en la máquina. Unos 6 ms por cero y por proceso: los 10⁶ ceros serían unos 100 min con un proceso y ~50 min con dos, por encima de los ~20 min fijados. Se registra un N menor **antes de correr**:

- **Bloque contiguo:** n = 1 … 300 000.
- **Siete ventanas** de 2000 ceros, k = 4 … 10: n = 10⁵·k − 999 … 10⁵·k + 1000. La última (k = 10) contiene el cero 999 001 … 1 001 000, es decir, el cero 10⁶ y el 10⁶ + 1, que son los que el plan externo tenía mal.
- Total: 314 000 ceros (≈ 31 % de 10⁶). **Los 10⁶ ceros completos no se verifican en esta prueba**: el resto (300 001 … 399 000, etc.) queda sin comprobar y así se dice en los resultados. Estimado: 314 000 · 6 ms / 2 procesos ≈ 16 min.
- Dos procesos (`multiprocessing.Pool(2)`), `nice -n 10`, bloques de 2000.

## Ya visto antes de registrar (se declara)

- Del humo: los ceros 500 000 (319 387,2193…), 900 001 (545 250,5361…) y 300 000 (201 090,1439…), y que los radios máximos de esos tramos fueron 2,9·10⁻¹⁴, 5,9·10⁻¹⁴ y 1,5·10⁻¹⁴ (con precisión 64). El cero 300 000 cae en el bloque contiguo; los otros dos no están en las ventanas.
- De R0: γ₁₀₀₀₀₀₀ = 600 269,6770124449555… y N(600 269,677) = 999 999 (exacto). De la tabla `zeros1` y de R0: los ceros 1000 primeros tienen parte real ½ exacta.
- No se ha visto ninguna línea de `zeros6.gz`.

## Hipótesis (sobre los 314 000 ceros del alcance)

- **H1 · valores.** Para todo n del alcance: |γₙ(Odlyzko) − punto medio de la bola de FLINT| ≤ 4·10⁻⁹ + radio de la bola. Predicción: 0 fallos. (La tolerancia es la precisión declarada por la tabla; en la prueba A la mayor diferencia fue 2,998·10⁻⁹ con tabla de 9 decimales.) Se reportan además el máximo, el histograma de |d| en cajas de 10⁻⁹ y los índices que fallan.
- **H2 · conteo exacto.** Para cada extremo e de bloque o ventana (e = 300 000 y e = 10⁵·k + 1000, k = 4…10), con T_e el punto medio entre γₑ y γₑ₊₁ de la tabla: `arb.zeta_nzeros(T_e)` es exactamente e, con radio 0. Para cada inicio s de ventana (s = 10⁵·k − 999), con T′ el punto medio entre γₛ₋₁ y γₛ: `zeta_nzeros(T′)` es exactamente s − 1. Además, con T = 600 269,678 (el valor que corrige el plan): N(T) = 10⁶. Predicción: todos exactos. Si algún N sale con radio no nulo, se reporta INDETERMINADO, no se redondea.
- **H3 · parte real.** En las 314 000 bolas, la parte real es exactamente ½ (radio 0 e igual a 0,5). Predicción: todas.
- **H4 · radio.** El radio de la parte imaginaria es ≤ 10⁻¹⁰ en todas las bolas. (La cota se fija 40 veces por debajo de la tolerancia de la tabla; lo visto en el humo es 10⁻¹⁴ y en R0 ≈ 10⁻³⁶ a 128 bits.) Predicción: todas bajo la cota. Se reporta el máximo.
- **H5 · tabla.** `zeros6.gz` tiene exactamente 2 001 052 líneas, todas estrictamente crecientes, y la línea 10⁶ es la que corresponde al cero 10⁶ (la H1 la cubre).

## Controles (si uno no responde como se indica, la parte que controla es INVÁLIDA)

Los controles reutilizan los valores de FLINT ya calculados (el cálculo no se repite) y cambian solo la tabla o la tolerancia.

- **C1.** Un solo valor de la tabla alterado en +10⁻⁶ (índice elegido con `random.Random(20261125).randrange` sobre los índices del alcance) debe fallar H1 exactamente en ese índice y en ningún otro.
- **C2.** Tabla con los índices corridos en uno (se descarta la primera línea, de modo que el valor del cero n pasa a ser el del n + 1): H1 debe fallar en al menos el 99 % de los índices comparados.
- **C3.** Con la tolerancia en 10⁻¹², H1 debe fallar en más del 50 % de los índices.
- **C4.** Con T = 600 269,677 (el límite del plan) `zeta_nzeros` debe dar 999 999, no 10⁶: el comparador de conteo distingue el criterio defectuoso del corregido.

## Qué se hace con el resultado

- Se publica tal cual, con el índice, los dos valores y la diferencia de cada fallo. La tolerancia (4·10⁻⁹), la cota del radio (10⁻¹⁰) y el alcance no se cambian después de ver los datos.
- Si el hash de la tabla no coincide, se detiene y se registra. Si un control no responde, esa parte es INVÁLIDA y se repite con un registro nuevo que declare lo ya visto.
- Resultado positivo = «la tabla y FLINT coinciden en estos 314 000 ceros» y «el cero 10⁶ es el 10⁶ y N(600 269,678) = 10⁶». No dice nada sobre la verdad de RH.

## Evidencia que se guarda

`evidence/TC003/`: recibos de `tools/evidencia.py` de las dos corridas (cálculo y comparación), `resumen.json` (máximos, histograma, índices que fallan, SHA-256 de la salida completa y del hash de la tabla), `.gitignore` que excluye la tabla y los archivos grandes. Salida completa de FLINT y de las diferencias: archivos ignorados cuyo SHA-256 queda en los recibos y en el resumen; se regeneran con los comandos del recibo.
