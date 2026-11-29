# TC-007 · Desigualdad de Robin para 5041 ≤ n ≤ 10⁹ (parte numérica)

Registrado el 2026-11-25, antes de escribir el programa en Rust, el script de comparación y de calcular cualquier valor de abajo.

Uso de IA: este registro, las predicciones, el código y el análisis los hace un asistente de IA (Claude, sesión en la nube) a pedido de Cristian Guerra. Corrige TC-007 del plan externo v1.0 según `plan-externo/v1.0/REVISION.md` (DEF-02, DEF-11).

## Alcance y lo que NO se afirma

- Robin (1984): RH es equivalente a σ(n) < e^γ·n·ln ln n para todo n > 5040. **Ninguna prueba finita lo establece** (DEF-11). Lo que se mide es «se cumple en [5041, N] para el N probado»: evidencia, no prueba. La parte formal (RH ⇒ Robin, o σ(5040) = 19 344 en Lean) está BLOQUEADA aquí (DEF-02).
- No se repite lo de R0: 5040 falla por 106,94 y los 27 fallos ≤ 5040 coinciden con MathWorld (https://mathworld.wolfram.com/RobinsTheorem.html), medido en `experiments/R0/RESULTADOS.md`. Aquí solo se usa la lista de 27 como control del programa (C2).

## Entradas fijadas

- Rango: **N = 10⁹** (n = 1…N se criban; la desigualdad se decide para n ≥ 5041). Regla de reducción: si la prueba de humo a 10⁷ estima más de 20 min para 10⁹, N baja a 10⁸ y se declara en RESULTADOS **antes** de la corrida registrada.
- Rust 1.97.0 (rustc 2d8144b78 2026-07-07), solo biblioteca estándar. Criba segmentada de σ: segmentos de 2^17 enteros, 2 hilos; cada segmento factoriza con los primos ≤ √N y acumula σ multiplicativamente. Código: `experiments/TC007/robin/`.
- e^γ = 1,7810724179901979852… (constante de Euler–Mascheroni, γ = 0,5772156649015328606…). En Rust: literal f64 `1.781072417990198`. En Python: `arb.const_euler().exp()` a 256 bits.
- Decisión en f64 con margen relativo registrado **ε = 10⁻⁹**: sea d = σ(n) − e^γ·n·ln ln n (en f64). Viola si d > ε·σ(n); cumple si d < −ε·σ(n); si |d| ≤ ε·σ(n) queda «dudoso» y se re-decide con bolas de FLINT a 256 bits (e^γ y ln ln n). Se registra que el error de f64 (~10⁻¹⁵ relativo) es varios órdenes menor que ε.
- Python 3.13.18, python-flint 0.9.0, sympy 1.14.0 (`divisor_sigma`).
- Oráculos independientes: (a) `sympy.divisor_sigma(n)` para todo n ≤ 10⁵ y para una muestra de 10⁴ n del rango [5041, N], con `random.Random(20261125).sample(range(5041, N+1), 10000)`; (b) la suma global Σ_{n≤N} σ(n) = Σ_{k≤N} k·⌊N/k⌋, calculada en Python con enteros exactos por bloques de ⌊N/k⌋ constante (no usa criba).

## Ya visto antes de registrar (se declara)

- R0 midió la desigualdad con bolas hasta 100 000 (observación no registrada allí: ningún n en 5041…100 000 la viola). No se sabe nada de [100 001, N].
- Por cálculo a mano del asistente (sin correr nada): σ(10080) = 39 312 y σ(10080)/(10080·ln ln 10080) ≈ 1,7558, el mayor de los n altamente compuestos que probé a mano en (5040, 60 000]. Origen de la idea: memoria del asistente; **sin confirmar**.

## Hipótesis

| | Predicción registrada | Regla de veredicto |
|---|---|---|
| **H1** · Robin en el rango | 0 violaciones en 5041 ≤ n ≤ N (f64 decisivo más bolas para los dudosos) | PASS si 0 violaciones y 0 indeterminados tras las bolas; si hay violaciones se publican (n, σ(n), d) |
| **H2** · el máximo | El máximo de σ(n)/(n·ln ln n) en [5041, N] vale entre 1,7550 y 1,7570 y se alcanza en n = 10080 | PASS si ambas; se publica el n y el valor con 15 cifras |
| **H3** · oráculo sympy | σ de Rust = `sympy.divisor_sigma` en todo n ≤ 10⁵ y en las 10⁴ muestras: 0 discrepancias | PASS si 0 |
| **H4** · suma global | Σσ(n) de Rust sobre [1, N] = suma exacta de Python | PASS si iguales |

## Controles (si uno no responde, la parte que controla es INVÁLIDA)

- **C1 · ruta de bolas ejercitada.** Con N = 10⁸ y ε = 0,02 (en vez de 10⁻⁹) debe haber al menos un caso dudoso (se esperan n ≈ 10080, 55440 y otros); las bolas los deben decidir todos «cumple», y el resultado final (0 violaciones, mismo máximo y mismo n) debe coincidir con el de ε = 10⁻⁹. Si no hay dudosos, la ruta de bolas no se ejercitó y la parte «dudosos» es INVÁLIDA.
- **C2 · el comparador detecta fallos reales.** Con N = 10⁵ y el chequeo desde n = 2, el conjunto de violaciones debe ser **exactamente** los 27 de MathWorld (2, 3, 4, 5, 6, 8, 9, 10, 12, 16, 18, 20, 24, 30, 36, 48, 60, 72, 84, 120, 180, 240, 360, 720, 840, 2520, 5040) y ninguno más. Si no, el comparador (o σ) está mal y H1 es INVÁLIDA.

## Mutantes (WAR). Corren con N = 10⁷, muestra de 10⁴ de [5041, 10⁷] con la misma semilla, y el mismo script

| Mutante | Qué se rompe | Predicción | Guardián que lo atrapa |
|---|---|---|---|
| M1 | e^γ cambiado por 1,70 | KILLED | H1 (aparecen violaciones, p. ej. n = 10080 con cociente ≈ 1,7558 > 1,70) y H2 |
| M2 | σ sin n: suma de divisores propios | KILLED | H3 (sympy en n ≤ 10⁵) y H4; H1 **no** lo ve (menos violaciones, no más) |
| M3 | error de uno en el borde de segmento: σ(n) − 1 para el primer entero de cada segmento salvo el primero | KILLED **solo** por H4 (suma global); H3 SURVIVED en la muestra (la probabilidad de caer en un borde con 10⁴ muestras en 10⁷ es ~1 %, y ≤ 10⁵ cabe en el primer segmento) | H4 |
| M4 | se omite el factor del primo grande restante (rem > 1) | KILLED | H3 y H4 |

KILLED = algún guardián (H1–H4, C1, C2) falla. Los sobrevivientes se publican tal cual y se clasifican: bug real o punto ciego.

## Qué se hace con el resultado

- Todo se publica tal cual, también las predicciones fallidas. ε, N, semilla y rangos no se cambian después de ver datos.
- Si un control no responde, esa parte es INVÁLIDA y se repite con registro nuevo.
- Esta prueba no dice nada sobre la verdad de RH.

## Evidencia que se guarda

`evidence/TC007/`: recibos de cada corrida (principal, C1, C2, mutantes) con hashes de código y salidas, `tc007.json` con el máximo, su n, conteos, dudosos y veredictos.
