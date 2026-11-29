# Prueba TC003B · Motor propio de Riemann–Siegel en Rust, contra FLINT y la tabla de Odlyzko

Registrado el 2026-11-25, antes de escribir el motor y los scripts, y antes de calcular cualquier valor con ellos.

Uso de IA: este registro, el motor, los scripts y las corridas los hace un asistente de IA (Claude) a pedido de Cristian Guerra.

## Por qué existe esta prueba

Es el segundo motor de TC-003 y responde a DEF-08 de la [revisión del plan externo](../plan-externo/v1.0/REVISION.md): el plan proponía «Rust + Arb» y «C++ + FLINT» como agentes independientes, pero Arb está dentro de FLINT 3. En este repo FLINT ya es herramienta y guardián a la vez (prueba C). Aquí se escribe un motor que **no usa FLINT, Arb, MPFR ni mpmath**: Rust con solo la biblioteca estándar, sin crates. FLINT queda solo como oráculo externo.

## El motor (lo que se va a escribir)

`experiments/TC003B/` (Rust, `cargo build --release`, sin dependencias, sin `target-cpu=native`).

- **Z(t) por Riemann–Siegel:** Z(t) = 2 Σ_{n≤N} n^{−1/2} cos(θ(t) − t ln n) + (−1)^{N−1} (t/2π)^{−1/4} Σ_{k=0}^{4} C_k(p) (t/2π)^{−k/2}, con N = ⌊√(t/2π)⌋ y p = √(t/2π) − N.
- **Coeficientes:** Ψ(p) = cos(2π(p² − p − 1/16)) / cos(2πp); C₀ = Ψ; C₁ = −Ψ⁽³⁾/(96π²); C₂ = Ψ⁽²⁾/(64π²) + Ψ⁽⁶⁾/(18432π⁴); C₃ = −Ψ⁽¹⁾/(64π²) − Ψ⁽⁵⁾/(3840π⁴) − Ψ⁽⁹⁾/(5308416π⁶); C₄ = Ψ/(128π²) + 19Ψ⁽⁴⁾/(24576π⁴) + 11Ψ⁽⁸⁾/(5898240π⁶) + Ψ⁽¹²⁾/(2038431744π⁸).
- **Cómo se evalúan:** Ψ es entera (los ceros de cos 2πp, p = ¼ + k/2, también anulan el numerador). El motor calcula su serie de Taylor alrededor de p = ½ con la fórmula integral de Cauchy (256 puntos en el círculo de radio 1, 100 coeficientes) y deriva término a término. Así no divide por cos 2πp cerca de p = ¼ y ¾.
- **θ(t):** desarrollo asintótico θ(t) = (t/2) ln(t/2π) − t/2 − π/8 + Σ_{k=1}^{5} (1 − 2^{1−2k}) |B_{2k}| / (4k(2k−1) t^{2k−1}), con los números de Bernoulli calculados en el programa como fracciones exactas (1/48, 7/5760, …). El primer término omitido (k = 6) vale menos de 10⁻³⁰ para t ≥ 100.
- **Precisión:** la fase θ(t) − t ln n se calcula en doble-doble (≈ 32 cifras) y se reduce módulo 2π; el coseno y la suma, en f64. Razón: en f64 puro, a t ≈ 7,5·10⁴ la fase vale ≈ 3,1·10⁵ y su ulp es 5,8·10⁻¹¹, o sea ~10⁻¹⁰ rad de error por término, del orden de la tolerancia de abajo. π (fórmula de Machin), ln 2 y ln n (serie de atanh) se calculan en doble-doble dentro del programa, no se copian.
- **Búsqueda de ceros:** puntos de Gram g_n (θ(g_n) = nπ, por Newton). Bloques entre puntos de Gram «buenos» ((−1)ⁿ Z(g_n) > 0); 4 subpasos por intervalo de Gram; si un bloque de m intervalos muestra menos de m cambios de signo (regla de Rosser, usada solo como heurística), se duplica la malla hasta 1024 subpasos y, si no alcanza, el bloque se informa como incompleto. Cada cambio de signo se refina por bisección hasta flotantes contiguos o ancho ≤ 2·10⁻¹². Salida con 12 decimales.
- **Autoprueba al arrancar:** π en doble-doble contra `f64::consts::PI` (parte alta igual; parte baja contra sin(PI) a ≤ 10⁻³¹); ln 6 = ln 2 + ln 3 en doble-doble a ≤ 10⁻³⁰; la serie de Ψ contra la fórmula directa en p = 0, 0,05, …, 1 (sin los puntos a menos de 0,05 de ¼ y ¾) a ≤ 10⁻¹³.

### Fuentes de las fórmulas y de la cota de error (lo que se pudo y no se pudo confirmar)

- Desde esta sesión no se pudo abrir ninguna fuente primaria: en.wikipedia.org y arxiv.org no resuelven, y ams.org, ediss.uni-goettingen.de y mit.edu no responden (red del contenedor). Solo hubo resúmenes de un buscador web (25-nov-2026).
- **C₀:** un resumen de arXiv:2610.03728 escribe C₀(p̂) = cos(A − B)/cos B con A = 2πp̂² − π/8 y B = 2πp̂: es el mismo Ψ. Confirmado solo por ese resumen.
- **C₁ a C₄:** fórmulas **de memoria** del asistente (forma estándar atribuida a Gabcke 1979 y Edwards 1974). Dos comprobaciones indirectas, sin la fuente: (a) un resumen de arXiv:1811.01130 dice que en C_m solo aparecen derivadas de orden ≡ 3m (mod 4), y las de arriba lo cumplen; (b) un resumen de arXiv:2503.09519 da para C₂ los denominadores 2⁵·3²·π⁴ y 2⁴·π², que coinciden con 18432π⁴ y 64π² si su variable es z = 2p. Además, el asistente contrastó a mano las fórmulas con los coeficientes de Taylor que recuerda de la tesis de G. Pugh (1992), que tampoco pudo abrir: C₁, C₂ y C₃ coinciden a 6 cifras; **C₄ no coincidía** con la constante que recordaba primero (5096079360) y sí coincide con 2038431744 = 24·96⁴ (el patrón 96^k·k! de C₁, C₂ y C₃). Se usa 24·96⁴. Todo esto queda **sin confirmar** en la fuente y lo pone a prueba el piloto (abajo).
- **Cota de error:** |R₄(t)| < 0,017·t^{−11/4} para t ≥ 200 (error al usar C₀…C₄), atribuida a W. Gabcke, *Neue Herleitung und explizite Restabschätzung der Riemann-Siegel-Formel*, tesis, Göttingen, 1979 (https://ediss.uni-goettingen.de/handle/11858/00-1735-0000-0022-6013-8). Fuente secundaria vista solo en resúmenes: arXiv:2503.09519 (Kuznetsov) y arXiv:1607.00709 (Bober y Hiary). **Sin confirmar** en la primaria. Vale 8,0·10⁻⁹ en t = 200 y 9,6·10⁻¹¹ en t = 1000.
- **θ(t):** desarrollo de memoria (sale de la serie de Stirling de ln Γ); sin confirmar en una fuente abierta en esta sesión. Lo pone a prueba H0 (Z contra FLINT).

## Altura inicial y rango (fijados aquí)

- **t₀ = 1000, T = 74 921.** T queda entre el cero 100 000 (74 920,83) y el 100 001 (74 921,93) (prueba A).
- Por qué t₀ = 1000: Riemann–Siegel es asintótico y pierde precisión abajo. La cota de Gabcke solo vale desde t = 200, y en t = 1000 ya baja a 9,6·10⁻¹¹ en Z. Si |Z′(γ)| ≥ 0,1 en el cero, el error de ubicación por truncación es ≤ 10⁻⁹. Entre 200 y 1000 la cota en Z llega a 8·10⁻⁹: ese tramo queda para el **piloto**, no para las hipótesis. Los ceros con t < 1000 (los primeros 649) no los cubre esta prueba; están cubiertos por A, contra FLINT.

## Entradas fijadas

| Entrada | Versión o SHA-256 |
|---|---|
| Tabla de Odlyzko `evidence/A/zeros1.gz` | `0d17d50f8b2a8bd128219ea03c8bce55d7d947ec8f27d7f56f30973c2e91bad0` |
| Ceros de FLINT archivados en B2, `evidence/B2/flint_ceros.txt` (python-flint 0.6.0, 64 bits, Mac; recibo `evidence/B2/flint.run.json`) | `5562bb2aa73505afd4fac8613ff4c9b50d9827bac04734ae3a44c6b16a5a7a21` |
| Rust | rustc 1.97.0 (2d8144b78 2026-07-07), cargo 1.97.0, x86_64-unknown-linux-gnu; sin crates |
| Oráculo | Python 3.13.18, python-flint 0.9.0 (FLINT 3.6.0), 128 bits. Solo para N(t) exacto, ceros y Z(t) de referencia |
| Código del motor y de los scripts | se escribe después de este registro; su SHA-256 y el del binario quedan en cada recibo |

El binario depende de la máquina (DEF-13): lo reproducible es el código fuente y las salidas.

## Hipótesis (rango [1000, 74 921])

| | Predicción | Regla de veredicto |
|---|---|---|
| **H0** · valor de Z | En t = 1000 + 250j (j = 0…295; 296 puntos), \|Z_motor(t) − Z_FLINT(t)\| ≤ 0,017·t^{−11/4} + 10⁻¹² | Se cumple si los 296 puntos cumplen. Z_FLINT = Re(e^{iθ} ζ(½ + it)) con θ = Im ln Γ(¼ + it/2) − (t/2) ln π, en bolas de 128 bits. El 10⁻¹² cubre el redondeo de la suma en f64 |
| **H1** · conteo | Cantidad de ceros del motor en [1000, 74 921] = N(74 921) − N(1000), con N exacto de FLINT | Igualdad exacta |
| **H2** · tabla | Para cada cero j del motor, \|γ̂_j − γ_Odlyzko(n₀ + j)\| ≤ 4·10⁻⁹, con n₀ = ceros de la tabla menores que 1000 | Se cumple si cumplen todos. 4·10⁻⁹ = 3·10⁻⁹ (precisión que declara la tabla; máximo medido en B2: 2,99311·10⁻⁹) + 10⁻⁹ (motor) |
| **H3** · FLINT en vivo | En el subconjunto S = {650…749} ∪ {1000k : k = 1…100} ∪ {6709, 6710} ∪ {99 901…100 000} (301 índices), \|γ̂ − γ_FLINT\| ≤ 10⁻⁹ + radio | Se cumple si cumplen todos |
| **H4** · FLINT archivado | Para todos los ceros del rango, \|γ̂ − γ_B2\| ≤ 10⁻⁹ + radio, contra `evidence/B2/flint_ceros.txt` | Se cumple si cumplen todos |

Todas las restas y comparaciones de ceros se hacen en `decimal.Decimal` (40 cifras), leyendo los números como texto: lección de la prueba B. El motor imprime cada cero con 12 decimales.

Por qué 10⁻⁹ para el motor: cota de Gabcke ≤ 9,6·10⁻¹¹ en Z (t ≥ 1000), dividida por |Z′(γ)| ≥ 0,1, más ≤ 1,5·10⁻¹¹ de la bisección. No es una cota rigurosa: supone |Z′(γ)| ≥ 0,1. El motor imprime una estimación de Z′(γ) por cero para poder revisar ese supuesto si un cero falla; el veredicto no cambia por eso.

## Piloto (rango NO registrado para las hipótesis; se corre antes que todo lo demás)

Valida las fórmulas de memoria y la cota de Gabcke donde más exigen: abajo.

| | Qué | Criterio |
|---|---|---|
| **P1** · cada término ayuda | En t = 100, 110, …, 990 (90 puntos), error e_K = \|Z_K − Z_FLINT\| usando C₀…C_K, K = 0…4 | Mediana de e_K / e_{K−1} ≤ 0,5 para K = 1…4, por separado en [100, 200) y en [200, 1000). Un coeficiente mal escrito (como 5096079360 en C₄) no reduce el error |
| **P2** · cota de Gabcke | Los 80 puntos de P1 con t ≥ 200, con C₀…C₄ | e₄ ≤ 0,017·t^{−11/4} + 10⁻¹² en todos |
| **P3** · ceros bajos | Ceros del motor en [200, 1000) | Cantidad = N(1000) − N(200) de FLINT, y cada uno a ≤ 10⁻⁷ + radio del archivo B2 |

Si P1 o P3 fallan por un error de código, se corrige, se declara y se repite el piloto antes de tocar el rango registrado. Si P2 falla (el error real supera la cota de Gabcke), H0 queda sin base: se detiene y se escribe un registro nuevo que declare lo visto.

## Controles (deben responder; si uno no responde, la parte que controla es INVÁLIDA)

| | Qué se rompe | Debe pasar |
|---|---|---|
| **C1** · comparador de la tabla | Copia de la salida del motor con un cero (índice elegido con semilla 20261125) corrido 10⁻⁷ | H2 y H4 fallan exactamente en ese índice y en ningún otro |
| **C2** · desfase | Copia sin el primer cero (índices corridos en uno) | H2 falla en más del 99 % de los ceros |
| **C3** · tolerancia | H2 con tolerancia 10⁻¹² (debajo del redondeo a 9 decimales de la tabla) | H2 falla en más de la mitad de los ceros |
| **C4** · conteo | Copia sin el cero de C1 | H1 falla (cuenta uno menos) |
| **C5** · referencia | Archivo B2 contra FLINT en vivo en S | Coinciden a ≤ radio B2 + radio vivo + 10⁻²⁰. Si no, H4 es inválida |
| **C6** · autoprueba del motor | — | Las tres comprobaciones de arranque pasan. Si no, todo es inválido |

## Mutantes del motor (uno por corrida, todo el rango registrado)

Guardianes del encargo: **G1** = H1 (conteo) y **G2** = H2 (tabla). Un mutante muere (KILLED) si falla G1 o G2; sobrevive (SURVIVED) si pasa los dos. Se informan también H0, H3 y H4, que no cuentan para el veredicto.

| | Qué se rompe | G1 conteo | G2 tabla | Predicción |
|---|---|---|---|---|
| **M1** · sin C₁ | Se omite el término C₁ | Pasa | Falla | **KILLED por G2.** El término C₁ es del orden de 10⁻²·(t/2π)^{−3/4} (orden de magnitud de memoria): ~10⁻⁵ arriba, ~10⁻⁴ en t = 1000. Corre los ceros muy por encima de 4·10⁻⁹, pero mucho menos que la separación entre ceros: el conteo no lo ve |
| **M2** · sin corrección | Se omiten C₀…C₄ (resto = 0) | Falla (confianza media) | Falla | **KILLED por G2**, y probablemente por G1: el resto vale ~10⁻¹ y puede borrar o crear pares de ceros cercanos |
| **M3** · θ con signo cambiado | La fase usa −θ(t) dentro de Z(t) (cos(−θ − t ln n)); los puntos de Gram no cambian | Falla | Falla | **KILLED por G1 y G2**: es otra función |
| **M4** · f32 en la suma principal | θ, t, ln n, la fase, el coseno y la suma en f32 | Falla (confianza media) | Falla | **KILLED por G2**: a t ≈ 7,5·10⁴ el ulp de la fase en f32 es 0,03 rad. Probablemente también G1, por signos espurios cerca de los ceros |
| **M5** · N = ⌊√(t/2π)⌋ − 1 | La suma principal llega hasta N − 1. p y el signo (−1)^{N−1} del resto siguen con el N correcto (si cambiaran, p saldría de [0, 1) y la serie de Ψ se evaluaría fuera de su rango validado: sería otra mutación) | Falla | Falla | **KILLED por G1 y G2**: falta un término de tamaño hasta 2/√N ≈ 0,2–0,6 |

Predicción global: 5 de 5 KILLED. Si un mutante sobrevive, se publica y se clasifica (bug real, punto ciego o equivalente).

## Qué se hace con el resultado

- Cada hipótesis, control y mutante se publica tal cual en `experiments/TC003B/RESULTADOS.md`, con índices, valores y diferencias de lo que falle.
- Las tolerancias, el rango y las predicciones no se cambian después de ver datos. Si el diseño resulta mal, la prueba se declara INVÁLIDA y se repite con un registro nuevo que declara lo visto (como B → B2).
- Si una corrida tarda más de 20 min, se detiene y se declara; el rango no se achica en silencio.

## Evidencia que se guarda

`evidence/TC003B/`: recibo de `tools/evidencia.py` por corrida (compilación, oráculo, piloto, corrida real, M1…M5), con prereg, commit, SHA-256 de entradas (código, binario, tablas) y salidas, entorno y código de salida; `oraculo.json` (valores de FLINT); un JSON por corrida con cada veredicto; la lista de ceros del motor comprimida. La versión de rustc y el SHA-256 del binario quedan en el recibo de compilación.

## Ya visto antes de registrar (se declara)

- Resultados publicados de A, B, B2, C y R0: N(74 921) = 100 000 y N(1000) = 649, así que la predicción de H1 es 99 351; el error máximo de la tabla contra FLINT es 2,99311·10⁻⁹ (B2); el par de Lehmer 6709–6710 está separado por 0,0377 (R0).
- La documentación de python-flint 0.9.0 (al revisar su API) muestra los ceros 1000 a 1009 con 10 cifras y N(100) = 29.
- Resúmenes del buscador web citados arriba (25-nov-2026).
- Cuentas a mano o con aritmética simple, sin el motor: la cota de Gabcke en t = 100, 200, 500, 1000, 7005 y 74 921; N = ⌊√(t/2π)⌋ en esas alturas; θ(74 921) ≈ 3,1·10⁵ y su ulp en f64 (5,8·10⁻¹¹) y en f32 (0,031); 24·96⁴ = 2038431744; largo del intervalo de Gram en 1000 (1,24) y en 74 921 (0,67).
- No se ha escrito ni corrido ninguna línea del motor ni de los scripts de esta prueba.

## Qué NO dice

Nada sobre la verdad de la hipótesis de Riemann: ubicar ceros de Z(t) en la recta crítica hasta una altura es evidencia, no prueba, y sin el método de Turing completo este motor ni siquiera certifica que no haya ceros fuera de la recta. No es un cálculo riguroso (f64 y doble-doble sin intervalos, cota de error con un supuesto sobre Z′). Tampoco es una reproducción independiente por otra persona: lo escribe y lo corre un asistente de IA.
