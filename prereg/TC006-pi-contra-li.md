# TC-006 · π(x) exacto contra li(x) y la cota de Schoenfeld (parte numérica)

Registrado el 2026-11-25, antes de escribir el programa en Rust, el script de comparación y de calcular cualquier valor de abajo.

Uso de IA: este registro, las predicciones, el código y el análisis los hace un asistente de IA (Claude, sesión en la nube) a pedido de Cristian Guerra. Parte del plan externo v1.0 (TC-006), corregido según `plan-externo/v1.0/REVISION.md` (DEF-02, DEF-16).

## Alcance y lo que NO se afirma

- La parte formal de TC-006 (demostrar en Lean que RH implica la cota de von Koch) está **BLOQUEADA (DEF-02)**: no está en Mathlib. Aquí solo hay comprobación numérica en un rango finito. Es evidencia, no prueba.
- La cota de Schoenfeld |π(x) − li(x)| < √x·ln x/(8π) se **demostró bajo RH** (Schoenfeld 1976, *Math. Comp.* 30, 337–360, corolario 1, para x ≥ 2657). Según https://arxiv.org/pdf/2109.02249 es **incondicional** para 2657 ≤ x ≤ 1,101·10²⁶ (ceros verificados hasta esa altura). **Sin confirmar en esta sesión:** el contenedor no abre arxiv.org (HTTP 000). Si todos los x probados cumplen la cota, eso es consistente con el teorema, no lo prueba más allá de lo que ya se sabe, y no dice nada sobre RH.
- La forma del plan, «O(√x ln x) para x ≥ 2,01» (DEF-16), no es un enunciado verificable (mezcla O con umbral). Se prueba la versión explícita |π(x) − li(x)| < √x·ln x (sin 1/(8π)) en los x enteros probados, como pide la tarea; es una cota más débil.

## Entradas fijadas

- Rust: rustc 1.97.0 (2d8144b78 2026-07-07), cargo 1.97.0, solo biblioteca estándar (sin crates). Código: `experiments/TC006/pi/` (su hash va en el recibo).
- Python 3.13.18 (`/home/user/venv-rh/bin/python -I`), python-flint 0.9.0 (FLINT 3.6.0; `arb.li`, bolas), mpmath 1.3.0 (el encargo decía 1.4.1; la versión instalada es 1.3.0), numpy 2.5.5, sympy 1.14.0.
- li(x) = integral logarítmica, `arb(x).li()` de FLINT (comprobado el 25-nov que existe, sin evaluarla); precisión 128 bits; las comparaciones se deciden con bolas. Contraste independiente: `mpmath.li` a 60 dígitos (control C3).
- Puntos P (enteros, fijados aquí; el archivo se genera por esta regla): 10^k (k = 1…12); 10^k − 1 (k = 2…12); 2·10^k y 5·10^k (k = 1…11); 2^k (k = 4…39); 2652…2662 (2657 y cinco vecinos a cada lado); 2, 3, 5, 7. Sin duplicados, ordenados.
- Rango del primer algoritmo (criba segmentada de Eratóstenes, solo impares, segmentos de 2^19 números, 2 hilos): **10¹¹**. Regla de reducción: si la prueba de humo a 10⁹ estima más de 20 min para 10¹¹, el tope baja a 10¹⁰ y se declara en RESULTADOS **antes** de la corrida registrada.
- Segundo algoritmo: Lucy_Hedgehog, O(x^{3/4}), enteros de 64 bits, un cálculo por punto, para todos los puntos de P hasta 10¹².
- Tabla de memoria del asistente para π(10^k), **sin confirmar** (OEIS A006880 no accesible desde el contenedor): 4; 25; 168; 1229; 9592; 78498; 664579; 5761455; 50847534; 455052511; 4118054813; 37607912018 (k = 1…12).

## Ya visto antes de registrar (se declara)

- Solo comprobé que `arb.li` existe, que `mpmath.li(10**6)` devuelve 78627.549…, que `oeis.org` y `arxiv.org` no responden (HTTP 000) y las versiones de arriba. No se ha calculado ningún π(x), ninguna diferencia ni ninguna cota.
- Los valores de la tabla de memoria y el umbral 2657 vienen de la memoria del asistente y del encargo; se ponen a prueba.

## Hipótesis (predicción y regla de veredicto)

| | Predicción registrada | Regla de veredicto |
|---|---|---|
| **H1** · dos algoritmos | La criba y Lucy dan el mismo π(x) en todo x de P con x ≤ tope de la criba | PASS si 0 discrepancias; si no, se publica cada x con los dos valores |
| **H2** · tabla de memoria | π(10^k) de Lucy coincide con la tabla de arriba para k = 1…12 (y con la criba para los k que alcance) | PASS si 12 de 12; una discrepancia se publica como error de la memoria del asistente o del programa (H1 y C4 ayudan a decidir cuál) |
| **H3** · Schoenfeld en P | Para todo x de P con x ≥ 2657: |π(x) − li(x)| < √x·ln x/(8π), decidido con bolas (cota superior del lado izquierdo < cota inferior del derecho) | PASS si 0 violaciones y 0 indeterminados |
| **H4** · Schoenfeld denso | Lo mismo para todos los enteros 2657 ≤ x ≤ 10⁶ (π por criba de numpy, tercera implementación) | PASS si 0 violaciones y 0 indeterminados |
| **H5** · el umbral 2657 | El mayor entero x < 2657 (con x ≥ 2) que viola la cota es **2656** (confianza baja) | Se publica el x medido; PASS solo si es 2656 |
| **H6** · forma del plan | Para todo x de P y todo entero 3 ≤ x ≤ 10⁶: |π(x) − li(x)| < √x·ln x | PASS si 0 violaciones y 0 indeterminados |

## Controles (si uno no responde, la parte que controla es INVÁLIDA)

- **C1 · envolvente apretada.** Con la envolvente x^0,3 en lugar de la cota, el comparador debe encontrar al menos una violación en P (se espera desde x ≈ 10⁴). Si no, el comparador está dormido: H3, H4 y H6 inválidas.
- **C2 · comparador sintético.** Con una diferencia fija a 1,0001 × la cota debe decir «viola»; a 0,9999 × la cota, «cumple»; con una bola que contiene la cota, «indeterminado».
- **C3 · li contra otra herramienta.** `arb.li(x)` y `mpmath.li(x)` (60 dígitos) coinciden dentro de 10⁻³⁰·li(x) + radio de la bola en todo x de P. Si no, li inválida: H3–H6 inválidas.
- **C4 · π de una tercera implementación.** La criba de numpy da el mismo π(x) que la criba de Rust y que Lucy en todo x de P con x ≤ 10⁸. Si no, H1 inválida.

## Mutantes (WAR). Corren con puntos ≤ 10⁹ y el mismo script de comparación

| Mutante | Qué se rompe | Predicción | Guardián que lo atrapa |
|---|---|---|---|
| MS1 | criba: no cuenta el primer impar de cada segmento (salvo el primero) | KILLED | H1 (criba ≠ Lucy), H2 y C4 |
| ML1 | Lucy: inicializa S(v) = v en vez de v − 1 en la parte grande (cuenta el 1 como primo) | KILLED | H1, H2 y C4 |
| MB1 | la constante 1/(8π) de la cota se cambia por 1/(80π) | KILLED | H3 (aparecen violaciones) |
| ML2 | li(x) se cambia por Li(x) = li(x) − li(2) (mutante en la herramienta li de FLINT, no en mpmath) | KILLED, pero **no** por H3: la cota no ve un desfase de 1,045 | C3 (li de FLINT ≠ mpmath); H3, H4, H6 sobreviven |

Un mutante es KILLED si algún guardián (H1–H6 o C1–C4) falla. Los sobrevivientes se publican tal cual y se clasifican: bug real o punto ciego.

## Qué se hace con el resultado

- Todo se publica tal cual, incluidas las predicciones que fallen. Las tolerancias, los puntos y los umbrales no se cambian después de ver datos.
- Si un control no responde, esa parte es INVÁLIDA y se repite con registro nuevo (como B → B2).
- TC-008 usa los π(x) y li(x) de esta corrida (cita su recibo).

## Evidencia que se guarda

`evidence/TC006/`: recibo (`.run.json`) de cada corrida (criba, Lucy, comparación y mutantes) con hashes de código, entradas y salidas; salidas completas; `tc006.json` con π(x), li(x), diferencia, cota y veredictos por punto.
