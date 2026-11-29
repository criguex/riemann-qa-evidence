# Prueba TC003D · El motor propio de Riemann–Siegel hasta el cero 10⁶, contra zeros6 de Odlyzko

Registrado el 2026-11-25, antes de escribir el código nuevo y antes de abrir el contenido de `zeros6.gz` o de calcular cualquier valor de esta prueba.

Uso de IA: este registro, el código y las corridas los hace un asistente de IA (Claude) a pedido de Cristian Guerra.

## Qué cambia respecto de TC003B

TC003B validó un motor propio (Rust, solo std, sin FLINT/Arb/MPFR/mpmath) en [1000, 74 921] contra `zeros1`. TC003D lleva el **mismo motor** hasta el cero 10⁶ y lo compara con `zeros6` (primeros 2 001 052 ceros, ±4·10⁻⁹ según Odlyzko, inventario §3.2).

Ningún archivo usado por los recibos de TC003B se modifica. El motor de TC003D es una copia nueva, `experiments/TC003D/src/main.rs`, de `experiments/TC003B/src/main.rs` (SHA-256 `13287606d6180f3eadd083d84c79b701b7af169a51d0b94e985b8db0ada902ae`) con solo estos cambios:

1. La tabla de ln n y n^{−1/2} pasa de 200 a 400 términos: TC003B solo llegaba a t ≈ 2,5·10⁵; en t = 600 270, N = ⌊√(t/2π)⌋ = 309.
2. Los ceros se guardan en el intervalo semiabierto [t₀, t₁), para poder partir el rango en tramos sin duplicar un cero.
3. Dos mutantes nuevos por bandera (abajo, M6 y M7). Sin bandera, el cálculo es el mismo.

El resto (fórmula, C₀…C₄, θ, doble-doble, búsqueda por bloques de Gram, bisección, autoprueba) no cambia; las fuentes y lo no confirmado son los de TC003B. El diff contra TC003B se publica en los resultados.

## Rango, bloques y tabla (fijados aquí)

- **Rango:** [1000, 600 270). t₀ = 1000 por la misma razón que en TC003B (cota de Gabcke ≤ 9,6·10⁻¹¹ en Z). T = 600 270 queda arriba del cero 10⁶ (γ₁₀₆ = 600 269,677012…, prueba R0); si el cero 1 000 001 cae antes de 600 270 también entra (no se sabe: está a más de 0,32 del cero 10⁶ con probabilidad alta, la separación media allí es 0,548).
- **Bloques de conteo:** fronteras 1000, 6000, 12 000, …, 600 000 (cada 6000) y 600 270: 101 bloques [b_k, b_{k+1}). FLINT calcula N(t) exacto solo en esas 102 fronteras (oráculo).
- **Corrida:** el motor corre en dos procesos en paralelo (`nice -n 10`), [1000, 378 000) y [378 000, 600 270); la frontera 378 000 reparte el costo en mitades (el costo crece como t^{3/2}).
- **Tabla:** `zeros6.gz` copiada de `/home/user/wt/ceros/evidence/TC003/zeros6.gz` a `experiments/TC003D/datos/` (ignorada en git). SHA-256 esperado `6acacb4707c429bf368f32823a8eef0e0737b6318d3e144c78975a4986d155da` (C7). Si no coincide, la prueba se detiene.

## Entradas fijadas

| Entrada | Versión o SHA-256 |
|---|---|
| `zeros6.gz` (Odlyzko) | `6acacb4707c429bf368f32823a8eef0e0737b6318d3e144c78975a4986d155da` |
| Lista de ceros de TC003B, `evidence/TC003B/real.ceros.gz` (para la regresión) | `f096a1ddd69a13030b592259e82eb51dbc95918efdbcc376060dfcc8eee7a143` (igual al de `evidence/TC003B/TC003B-real.run.json`) |
| Oráculo de TC003B, `evidence/TC003B/oraculo.json` (Z de FLINT en t = 100, 110, …, 990) | `77fd3d430e6ab73aa9f8047ee1a9ad29a467b3c4b4b258ece95cbbcf2a5d519d` |
| Rust | rustc 1.97.0 (2d8144b78 2026-07-07), cargo 1.97.0, sin crates |
| Oráculo | Python 3.13.18, python-flint 0.9.0 (FLINT 3.6.0), 128 bits |
| Código nuevo (motor, oráculo, comparador) | se escribe después de este registro; su SHA-256 y el del binario quedan en los recibos |

## Regresión (antes de las corridas registradas)

**P · mismo motor.** El binario nuevo, corrido sobre [1000, 74 921), debe reproducir **texto idéntico** (γ y pendiente) en las 99 351 líneas de `evidence/TC003B/real.ceros.gz`. Si hay diferencias pero todas ≤ 10⁻¹⁰, se sigue y se declara; si alguna supera 10⁻¹⁰ o cambia el conteo, se detiene: el binario nuevo no es el motor validado.

## Hipótesis (rango [1000, 600 270))

| | Predicción | Regla de veredicto |
|---|---|---|
| **H0** · valor de Z | En t = 6000k − 3000, k = 1…100 (3000, 9000, …, 597 000), \|Z_motor − Z_FLINT\| ≤ 0,017·t^{−11/4} + 10⁻¹² + radio | Los 100 puntos cumplen |
| **H1** · conteo por bloques | En cada uno de los 101 bloques, ceros del motor = N(b_{k+1}) − N(b_k) de FLINT | Los 101 coinciden. Total esperado 999 351 si N(600 270) = 10⁶ |
| **H2** · zeros6 | Para cada cero j del motor, \|γ̂_j − γ_zeros6(n₀ + j)\| ≤ **5·10⁻⁹**, con n₀ = ceros de la tabla menores que 1000 | Todos cumplen |
| **H3** · FLINT en vivo | En S = {10⁴·k : k = 1…100} ∪ {999 901…1 000 000} (199 índices), \|γ̂ − γ_FLINT\| ≤ 10⁻⁹ + radio | Todos cumplen |

**Tolerancia de H2:** 5·10⁻⁹ = 4·10⁻⁹ (precisión que declara `zeros6`) + 10⁻⁹ (cota del motor). La cota del motor es la de TC003B: truncación de Gabcke ≤ 9,6·10⁻¹¹ en Z para t ≥ 1000, dividida por |Z′(γ)| ≥ 0,1 (supuesto; en [1000, 74 921] la menor pendiente fue 0,148), más la resolución de f64 en la bisección, ≤ 1,2·10⁻¹⁰ para t < 2²⁰. Arriba de 74 921 la truncación es ≤ 7·10⁻¹⁶ en Z y el redondeo de la suma (≈ 300 términos) se estima en ~10⁻¹⁴: la cota sigue siendo 10⁻⁹. TC003B midió como máximo 6,4·10⁻¹¹.

**Aritmética:** las comparaciones de H2 se hacen con **enteros escalados** (unidades de 10⁻¹²: el motor imprime 12 decimales; la tabla se lee como texto). H0 y H3 en `decimal.Decimal` (40 cifras). Nada en float (lección de la prueba B).

## Guardianes de baja altura (los de TC003B, repetidos con el binario nuevo en cada corrida)

Con los valores de Z de FLINT que ya están en `evidence/TC003B/oraculo.json` (t = 100, 110, …, 990):

- **B1** = P1 de TC003B: mediana de e_K/e_{K−1} ≤ 0,5 para K = 1…4, en [100, 200) y en [200, 1000).
- **B2** = P2 de TC003B: e₄ ≤ 0,017·t^{−11/4} + 10⁻¹² + radio en los 80 puntos con t ≥ 200.

En la línea base deben dar lo mismo que en TC003B (pasan).

## Controles (si uno no responde, la parte que controla es INVÁLIDA)

| | Qué se rompe | Debe pasar |
|---|---|---|
| **C1** | un cero del motor corrido 10⁻⁷ (semilla 20261125) | H2 falla solo en ese índice |
| **C2** | lista sin el primer cero | H2 falla en más del 99 % |
| **C3** | H2 con tolerancia 10⁻¹² | H2 falla en más de la mitad |
| **C4** | lista sin el cero de C1 | H1 falla solo en el bloque que lo contiene |
| **C5** | — | `zeros6` está a ≤ 4·10⁻⁹ + radio de FLINT en los 199 índices de S (premisa de la tolerancia de H2). Si no, H2 es inválida |
| **C6** | — | la autoprueba del motor pasa |
| **C7** | — | SHA-256 de `zeros6.gz` igual al esperado |

## Mutantes (uno por corrida, todo el rango)

Guardianes del veredicto, como en TC003B: **G1** = H1 (conteo por bloques) y **G2** = H2 (`zeros6`). KILLED si falla G1 o G2. Se informan también H0, H3, B1 y B2.

| | Qué se rompe | Predicción |
|---|---|---|
| **M6** · constante de C₄ mal escrita (pendiente de TC003B) | En C₄, Ψ⁽¹²⁾/(5096079360π⁸) en vez de Ψ⁽¹²⁾/(2038431744π⁸): ese término queda en 40 % | **SURVIVED.** Cuenta a mano: cambia C₄ en ~1,8·10⁻⁵ cerca de p = ½ (4 %); en Z, ΔZ ≈ ΔC₄·(t/2π)^{−9/4} ≈ 2·10⁻¹⁰ en t = 1000 y < 10⁻¹⁵ arriba de 75 000. Corre los ceros ≲ 1,4·10⁻⁹ (con \|Z′\| ≥ 0,148), muy por debajo de la separación (G1 pasa) y por debajo de la tolerancia de 5·10⁻⁹ (G2 pasa). H3 pasa (S empieza en t ≈ 9900). **B1 pasa** (no lo ve, como corrigió TC003B). **B2 falla** en al menos un punto (ΔZ ≈ 9,5·10⁻¹⁰ en t = 500 contra una cota de 6,4·10⁻¹⁰; confianza media). **H0 falla** en t = 3000 (ΔZ ≈ 1,7·10⁻¹¹ contra 5,7·10⁻¹²; confianza baja, depende de p en ese punto) y no más arriba de t = 15 000. Sería un punto ciego de conteo y tabla: solo lo ve un guardián del valor de Z a baja altura |
| **M7** · fase en f64 | θ − t ln n se calcula en f64 (θ y ln n redondeados a f64) y se reduce módulo 2π en f64, sin doble-doble | **KILLED por G2 (confianza baja).** En t ≈ 6·10⁵, θ ≈ 3,1·10⁶ y su ulp es 4,7·10⁻¹⁰: error de ~2·10⁻¹⁰ rad por término, ~10⁻⁹ en Z. Los ceros se corren ~10⁻¹⁰–10⁻⁹ y más donde \|Z′\| es chico; G2 fallaría en pocos ceros (< 1 %), todos con t > 10⁵. G1 pasa. H0 falla en los puntos altos. B1 y B2 pasan (abajo la fase es chica). Mide si el doble-doble era necesario, como afirmó TC003B sin probarlo |

## Qué se hace con el resultado

- Todo se publica tal cual en `experiments/TC003D/RESULTADOS.md`. Las tolerancias, bloques y predicciones no se cambian después de ver datos; si el diseño resulta mal, la prueba se declara INVÁLIDA y se repite con un registro nuevo.
- Si una corrida pasa de 20 min, se detiene y se declara.

## Evidencia que se guarda

`evidence/TC003D/`: recibo de `tools/evidencia.py` por paso (compilación, oráculo, regresión, corrida real, M6, M7) y un JSON por corrida con cada veredicto, los conteos por bloque y los primeros fallos. Las listas de ceros (~10⁶ líneas, más de 5 MB) quedan en `experiments/TC003D/salidas/`, ignoradas en git, con su SHA-256 en el recibo.

## Ya visto antes de registrar (se declara)

- Todo TC003B: registro, código, corridas y resultados (`experiments/TC003B/RESULTADOS.md`), incluidos los valores de su oráculo y de su piloto, y la corrección que propuso este mutante M6.
- Lo que informó el coordinador: el agente de FLINT encontró 0 fallos en 314 000 ceros de `zeros6`, con diferencia máxima 3,0336·10⁻⁹. Ese dato no lo midió este asistente.
- R0: γ₁₀₆ = 600 269,6770124449555 y N(600 269,677) = 999 999.
- El listado de `/home/user/wt/ceros/evidence/TC003/` (nombres y tamaños; `zeros6.gz` pesa 14 369 780 bytes). No se abrió su contenido.
- Cuentas a mano, sin el motor: θ(600 270) ≈ 3,14·10⁶ y su ulp 4,66·10⁻¹⁰; N = 309 y largo del intervalo de Gram 0,548 en t = 600 270; ulp(600 270) = 1,16·10⁻¹⁰; (t/2π)^{−9/4} y la cota de Gabcke en t = 200, 300, 500, 1000, 3000, 9000, 15 000 y 74 921; el cambio relativo del término Ψ⁽¹²⁾ de C₄ en M6 (−60 %) y su valor en p = ½ estimado con los coeficientes recordados de Pugh (sin fuente).

## Qué NO dice

Nada sobre la verdad de la hipótesis de Riemann: ubicar ceros hasta una altura es evidencia, no prueba. El motor no es riguroso (f64 y doble-doble sin intervalos). Que no haya ceros fuera de la recta lo dice el conteo de FLINT, no el motor. No es una reproducción independiente por otra persona.
