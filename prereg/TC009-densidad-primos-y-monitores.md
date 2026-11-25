# TC009 · Densidad local de primos, monitores de sesgo, claves débiles y modelo contrafactual

Registrado el 2026-11-25, antes de escribir el script y de calcular nada de lo registrado aquí. Es la versión reformulada de TC-009 del plan externo (defectos DEF-06, DEF-07 y DEF-10 de [REVISION.md](../plan-externo/v1.0/REVISION.md)). Lo hace un asistente de IA (Claude) a pedido de Cristian Guerra.

**Regla de oro.** Nada de esto demuestra ni afirma nada sobre la verdad de la hipótesis de Riemann (RH), que sigue abierta. Los primos reales no se pueden «perturbar»: la distribución de los primos es la que es. La seguridad de RSA no depende de RH. Todo lo contrafactual (parte d) es un **MODELO** y se rotula así.

## Entradas fijadas

- Python 3.13.18 con `/home/user/venv-rh/bin/python -I` (Linux x86_64). gmpy2 2.2.1 (`is_bpsw_prp`, `is_strong_prp`, `powmod`, `isqrt`, `is_square`, `next_prime`), python-flint 0.9.0 (FLINT 3.6.0; `fmpz.is_probable_prime`), numpy 2.5.5, sympy 1.14.0, mpmath 1.3.0 (no 1.4.1, la versión que dijo el encargo; es la que está instalada). No se instala nada.
- Tabla de ceros: `evidence/A/zeros1.gz` (Odlyzko, 100 000 ceros), SHA-256 `0d17d50f8b2a8bd128219ea03c8bce55d7d947ec8f27d7f56f30973c2e91bad0` (verificado antes de registrar con `sha256sum`). Si el hash no coincide, la parte (d) se detiene.
- **Generador de candidatos G(semilla, bits, i):** SHAKE-256 (FIPS 202; `hashlib.shake_256`) en modo contador. Entrada: `semilla (ASCII) || 0x00 || bits (4 bytes, big-endian) || i (8 bytes, big-endian)`. Salida: `bits/8` bytes, leídos como entero big-endian; se fuerza el bit alto en 1 y el bit bajo en 1 (candidato impar de exactamente `bits` bits). Es un generador de pruebas, no de claves: no se usa para nada que deba ser secreto.
- Semillas (ASCII): `TC009/a/1024/v1`, `TC009/a/2048/v1`, `TC009/b/base/v1` (línea base y mutantes de la parte b), `TC009/mr/v1` (bases de Miller–Rabin), `TC009/c/v1` (partes c).
- Tamaños (fijados tras una prueba de humo NO registrada de tiempos: BPSW de 1024 bits ≈ 0,34 ms por candidato y de 2048 bits ≈ 2,0 ms, en 3000 y 1000 candidatos con otra semilla):
  - Parte (a): N = 100 000 candidatos de 1024 bits y N = 50 000 de 2048 bits.
  - Parte (b): N = 20 000 candidatos de 1024 bits (línea base y cada mutante).
  - Parte (c): claves RSA de nlen = 2048 (p y q de 1024 bits) construidas con primos hallados en (a).
- Rango (d): ceros de Odlyzko 1…100 000; x entre 100 y 10¹²; ψ verdadero por criba (numpy) hasta 10⁶.
- Fuentes citadas (todas **sin confirmar en esta sesión**: oeis.org, csrc.nist.gov, nvlpubs.nist.gov, arxiv.org y ams.org dan HTTP 403 del proxy del contenedor; se citan por URL):
  - Teorema de los números primos y densidad 2/ln n de los impares: resultado clásico; no se cita número de teorema.
  - FIPS 186-5 (NIST, 2023), apéndice A.1.3 (generación de primos para RSA; condición |p − q| > 2^(nlen/2 − 100), heredada de FIPS 186-4 §B.3.3): https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.186-5.pdf. **Sin confirmar** el número exacto de apartado ni el texto.
  - Schoenfeld, «Sharper bounds for the Chebyshev functions θ(x) y ψ(x). II», Math. Comp. 30 (1976), 337–360: bajo RH, |ψ(x) − x| < √x · ln²x / (8π) para x ≥ 73,2. **Sin confirmar** el número del teorema (se cree Teorema 10). La cota de π(x) − li(x) de DEF-16 es otra cosa (x ≥ 2657, √x ln x / 8π): no se usa aquí.
  - Fórmula explícita de von Mangoldt: ψ(x) = x − Σ_ρ x^ρ/ρ − ln 2π − ½ ln(1 − x⁻²).
  - Pollard (1974), «Theorems on factorization and primality testing», factorización p − 1. Fermat: factorización por diferencia de cuadrados (clásica).

## Parte (a) · densidad real de primos de 1024 y 2048 bits

Para cada tamaño: se toman los candidatos G(semilla, bits, i), i = 0…N−1. Para cada candidato n_i, pᵢ = 2 / ln nᵢ (densidad de primos entre los impares, del teorema de los números primos; la corrección de li(x) es del orden de 1/ln x ≈ 0,14 %, despreciable frente a 3σ ≈ 6 %). Se cuentan los primos con BPSW de gmpy2 y cada primo se confirma con Miller–Rabin de 25 rondas (bases a = 2 + (SHAKE-256(`TC009/mr/v1` || n || ronda) mod (n − 3))).

- **E** = Σ pᵢ; **V** = Σ pᵢ(1 − pᵢ) (binomial de Poisson, probabilidades distintas); **z** = (K − E)/√V con K = número de primos.
- **H1 (1024 bits, N = 100 000).** |z| < 3. Se espera E ≈ 282 y σ ≈ 17.
- **H2 (2048 bits, N = 50 000).** |z| < 3. Se espera E ≈ 70 y σ ≈ 8,4.
- **H3 (dos implementaciones).** En todos los candidatos de ambos tamaños, `gmpy2.is_bpsw_prp` coincide con `flint.fmpz.is_probable_prime` (0 discrepancias) y todo primo BPSW pasa las 25 rondas de Miller–Rabin (0 fallos).
- **H4 (duplicados).** 0 candidatos repetidos en cada conjunto (colisión de enteros de 1023 bits aleatorios: probabilidad despreciable).

La regla de 3σ no se cambia después de ver los datos. La probabilidad de que un generador sano falle H1 o H2 por azar es ≈ 0,27 % cada una; si ocurre se publica tal cual.

## Parte (b) · monitor `CRYPTO_PRIME_BIAS_ALERT` y mutantes de generador

**Monitor.** Entrada: lista de candidatos, cota de criba declarada B (por defecto B = 1, sin criba) y los resultados BPSW. E(B) = F(B) · Σ 2/ln nᵢ con F(B) = Π_{3 ≤ p ≤ B, p primo} p/(p − 1) (F = 1 si B < 3); pᵢ = min(1, F(B) · 2/ln nᵢ); V = Σ pᵢ(1 − pᵢ); z = (K − E)/√V. **Alerta si |z| > 3.** Detector de duplicados: **alerta si hay algún candidato repetido.** Los umbrales (3 y «algún duplicado») quedan fijos aquí.

- **C-b1 (línea base).** N = 20 000 candidatos de 1024 bits de `TC009/b/base/v1`, B = 1: sin alerta de ninguno de los dos monitores (PASS). Se espera E ≈ 56 y σ ≈ 7,5.
- **C-b2 (monitor despierto).** Si el monitor no alerta en M1 (todo múltiplo de 3), el monitor está dormido y toda la parte (b) es INVÁLIDA.

| Mutante | Qué se rompe | Predicción | Quién lo atrapa |
|---|---|---|---|
| M1 | todos los candidatos múltiplos de 3: c′ = c − (c mod 3), y si c′ es par, c′ + 3 | K = 0 (ningún múltiplo de 3 es primo); z ≈ −7,5; **KILLED** | monitor z |
| M2 | candidatos cribados: se descarta c si gcd(c, Π primos impares ≤ 1000) ≠ 1, y se redibuja con el contador siguiente hasta aceptar 20 000 | es un generador **sano** que no es uniforme. Con B = 1 (monitor ingenuo) → **alerta (falsa alarma)**: K ≈ F(1000) · 56 ≈ 6 · 56 ≈ 350 (F(1000) ≈ e^γ ln 1000 / 2 ≈ 6,1 por Mertens, sin calcular) y z ≫ 3. Con B = 1000 (monitor ajustado) → **sin alerta** (|z| < 3). Con el monitor ajustado a B = 1000 sobre la línea base (sin cribar) → alerta (z ≪ −3): el ajuste debe coincidir con el generador | monitor z con B declarado |
| M3 | poca entropía: el candidato i usa el contador i mod 500 (500 candidatos distintos, 40 copias de cada uno) | detector de duplicados: **KILLED** (19 500 repetidos). El monitor z **no tiene predicción firme**: K es 40 × (primos entre 500 distintos), con probabilidad ≈ 0,65 de que |z| > 3 y ≈ 0,35 de que no; la lotería no es un guardián. Se publica lo que salga | detector de duplicados |

Clasificación de M2 con el monitor ingenuo: no es un fallo del generador sino una **falsa alarma del monitor**; el hallazgo es que el monitor necesita saber qué criba aplica el generador (B), y no se puede usar sin ese dato.

## Parte (c) · claves débiles con ataques reales y baratos

Claves RSA de nlen = 2048: N = p·q con p, q primos de 1024 bits tomados, de dos en dos y en orden, de la lista de primos BPSW hallada en (a) (≈ 141 claves «aleatorias»). No se implementan las demás condiciones de FIPS (p, q ≥ √2 · 2^(nlen/2 − 1), mcd(p − 1, e) = 1, etc.): solo las dos que se miden.

- **Guardián G1 (FIPS 186-5, A.1.3, sin confirmar):** |p − q| > 2^(nlen/2 − 100) = 2⁹²⁴.
- **Ataque de Fermat:** a = ⌈√N⌉; se prueba si a² − N es cuadrado perfecto con a, a + 1, …; presupuesto de 2²⁰ = 1 048 576 iteraciones. Recupera p y q si (p − q)²/(8√N) ≲ 2²⁰, es decir |p − q| ≲ 2^523,4 (cálculo a mano con N ≈ 2^2047: aproximado).
- **Ataque de Pollard p − 1 (etapa 1):** base 2, M = Π_{r primo ≤ B} r^⌊log_r B⌋ con B = 2²⁰ = 1 048 576; a = 2^M mod N; g = mcd(a − 1, N); éxito si 1 < g < N. Presupuesto fijado: B = 2²⁰, solo etapa 1.

Controles de la parte (c) (deben responder; si no, esa parte es INVÁLIDA):

- **C-c1 (guardián deja pasar lo bueno).** Las ≈ 141 claves aleatorias pasan G1 (todas). Se espera 141 de 141 (la probabilidad de |p − q| ≤ 2⁹²⁴ por azar es ≈ 2⁻⁹⁹ por clave).
- **C-c2 (Fermat funciona y puede fallar).** N = 10007 · 10009: recupera 10007 y 10009 en 1 iteración. N = 1009 · 99991 con presupuesto de 10 iteraciones: **no** lo recupera.
- **C-c3 (Pollard funciona y puede fallar).** N = 2311 · 1019 (2311 − 1 = 2·3·5·7·11, 1019 − 1 = 2·509) con B = 11: recupera 2311 (g = 2311). N = 1019 · 1031 con B = 11 (1019 − 1 = 2·509; 1031 − 1 = 2·5·103): **no** lo factoriza (g = 1).
- **C-c4 (claves aleatorias no caen con el mismo presupuesto).** Para las primeras 20 claves aleatorias: Fermat con 2²⁰ iteraciones no recupera ninguna y Pollard con B = 2²⁰ no factoriza ninguna (0 de 20 en ambos). Se prueba solo en 20 claves por tiempo; se declara.

| Mutante | Qué se rompe | Predicción | Quién lo atrapa |
|---|---|---|---|
| M4 | q = `next_prime`(p + 2⁶⁴) con p aleatorio de la lista (|p − q| ≈ 2⁶⁴); 20 claves | G1 los rechaza (|p − q| ≈ 2⁶⁴ ≤ 2⁹²⁴): **KILLED**; Fermat recupera p y q en ≤ 10 iteraciones en 20 de 20 claves | guardián G1 |
| M4-frontera | igual con q = `next_prime`(p + 2^k), k ∈ {500, 520, 530, 540, 560}; 1 clave por k | G1 los rechaza **todos** (k < 924). Fermat con 2²⁰ iteraciones recupera k = 500 y 520 (iteraciones ≈ 2^(2k − 1027) ≈ 2^−27 y 2^13) y **no** recupera k = 530, 540 y 560 (≈ 2^33, 2^53, 2^93). Observación esperada: G1 es mucho más estricto que el ataque barato (margen de seguridad, no ajuste) | G1 (por diseño estricto) |
| M5 | p − 1 muy liso: p − 1 = 2 · Π de primos distintos ≤ 2²⁰ elegidos al azar, con p primo de entre 1000 y 1024 bits; q aleatorio de la lista; 5 claves | G1 **no** los atrapa (|p − q| es enorme): **SURVIVED por G1**. Pollard con B = 2²⁰ factoriza 5 de 5. Clasificación esperada: **punto ciego por diseño**: G1 solo cubre el ataque de Fermat; la prueba de factorización de p − 1 no es parte de G1 (la norma, hasta donde se recuerda, no exige condiciones de lisura para primos «aleatorios probables»: **sin confirmar**). El ataque Pollard con presupuesto fijo es el segundo guardián (G2) y lo mata | G2 (Pollard, B = 2²⁰); G1 no |

M5: se registra qué pasa con cada guardián por separado; el veredicto del mutante frente al guardián G1 es SURVIVED por predicción.

## Parte (d) · MODELO contrafactual con la fórmula explícita (los primos reales no cambian)

**Rótulo obligatorio: modelo; los primos reales no cambian.** Se trabaja con sumas finitas de la fórmula explícita, no con primos.

ψ_K(x) = x − Σ_{n=1..K} 2·Re(x^{ρₙ}/ρₙ) − ln 2π − ½·ln(1 − x⁻²), con ρₙ = ½ + iγₙ, γₙ de la tabla de Odlyzko (n ≤ K). ψ(x) = Σ_{p^k ≤ x} ln p por criba hasta 10⁶ (numpy).

- **C-d1 (criba).** π(10⁶) de la criba = 78 498 y coincide con `sympy.primepi(10**6)`. Si no, la parte (d) es INVÁLIDA.
- **H5 (convergencia).** Para K ∈ {10, 100, 1 000, 10 000, 100 000} y 1000 puntos x_j no enteros, log-espaciados entre 100 y 10⁶ (x_j = ⌊10^(2 + 4j/999)⌋ + 0,5): E_K = raíz de la media de ((ψ_K(x) − ψ(x))/√x)². **Predicción:** E_K estrictamente decreciente en K, y E_100000 ≤ E_10 / 10.
- **H6 (envolvente sobre el ψ verdadero).** Para todo entero n con 74 ≤ n < 10⁶ (ψ es constante en [n, n + 1)) y en x = 73,2: |ψ − x| < √x · ln²x/(8π) en los dos extremos del intervalo (x = n y x → (n + 1)⁻). **Predicción:** 0 violaciones. Se reporta el cociente máximo y dónde ocurre. (El teorema es condicional a RH; aquí solo se comprueba en un rango finito.)
- **H7 (monitor de envolvente sobre el modelo sano).** Rejilla de 4000 puntos log-espaciados, x_j = 10^(2 + 10·j/3999) (de 100 a 10¹²). R(x) = |ψ_K(x) − x| / (√x · ln²x/(8π)) con K = 100 000. **Predicción:** máx R < 1 (sin alerta).
- **Mutante M6 (modelo, par falso).** Se suman cuatro ceros falsos {0,75 ± iγ′, 0,25 ± iγ′} con γ′ = γ₁ (14,134725…, primer valor de la tabla), con la simetría de la ecuación funcional; al modelo se le resta Σ x^ρ/ρ de esos cuatro ceros, igual que a los reales. **Predicción:** R > 1 en algún punto de la rejilla (**KILLED** por el monitor de envolvente); máx R ≥ 3; el primer x de alerta queda entre 10⁶ y 10¹⁰. Razón: la amplitud del par es ≈ 0,141·x^0,75 y la envolvente √x ln²x/(8π); el cociente supera 1 solo cuando 3,55·x^0,25 > ln²x, es decir x ≳ 7·10⁷ (cálculo a mano). Esto dice que **con x ≤ 10⁷ el monitor no puede ver este par**: no es un fallo del monitor, es la escala del efecto.
- **C-d2 (control del monitor, par sobre la recta).** Se suma el mismo par pero con β = 0,5 (cuatro ceros: 0,5 ± iγ₁ dos veces, es decir, el primer cero contado doble). **Predicción:** máx R < 1 (sin alerta). Si alerta, el monitor está confundiendo magnitud con posición del cero y se publica así.

DEF-10: la cota (ln p)² de Cramér no se usa; la heurística de Cramér se menciona solo como lo que es (conjetura). Bajo RH, Cramér probó O(√p ln p) para los huecos entre primos (Wikipedia, «Cramér's conjecture», sin confirmar en esta sesión).

## Qué se hace con el resultado

- Los resultados se publican tal cual con la cifra y el archivo. Las tolerancias (3σ, |z| > 3, 2²⁰, B = 2²⁰, cociente 1) **no se cambian** después de ver datos.
- Si un control no responde, esa parte es INVÁLIDA y se repite con un registro nuevo que declara lo ya visto (como B → B2).
- Los mutantes que sobreviven se publican tal cual y se clasifican en bug real o punto ciego (con fuente o «sin confirmar»).
- Esta prueba solo dice cómo se comportan generadores de primos, monitores y sumas finitas en estos rangos. No dice nada sobre la verdad de RH, y no es reproducción independiente (gmpy2 y FLINT son herramienta y guardián a la vez).

## Evidencia que se guarda

`evidence/TC009/`: para cada corrida (`TC009-a`, `TC009-b`, `TC009-c`, `TC009-d`) el recibo de `tools/evidencia.py` (`.run.json`), `.out`, `.err` y el JSON del resultado. Código en `experiments/TC009/` con su hash en el recibo.

## Ya visto antes de registrar

- Pruebas de humo de tiempo de BPSW (1024 y 2048 bits) y de FLINT `is_probable_prime`, con semilla ajena a las registradas, sin guardar. De ahí salen N y los tamaños.
- REVISION.md (DEF-06, DEF-07, DEF-10): 3,8·10¹⁵⁵ como valor de (1/8π)√x ln x en 2¹⁰²⁴, que es la razón de usar el intervalo binomial.
- Nada de las partes (b), (c) y (d) se ha calculado. Las cifras «se espera» salen de fórmulas a mano, no de corridas.
