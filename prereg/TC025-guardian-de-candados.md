# TC025 · Un guardián que ve los candados débiles («G3 de candados»)

Registrado el 2026-11-25, antes de la corrida con recibo. El script (`experiments/TC025/tc025.py`), el que lo corre (`correr.sh`) y el lanzador de guerra (`lanzar_guerra.sh`) se commitean junto con este registro y no se cambian después de correr.
La versión legible está en [`features/11-guardian-de-candados.feature`](../features/11-guardian-de-candados.feature).

Uso de IA: lo escribe y lo corre un asistente de IA (Claude Code, Opus 5.5) a pedido de Cristian Guerra. **No es una reproducción independiente.**

## Por qué

- **TC009** probó el guardián **G1** (|p − q| > 2^(nlen/2 − 100), FIPS 186-5 A.1.3, confirmado en F1). Su mutante M5 (p − 1 liso) sobrevivió a G1: punto ciego por diseño.
- **TC024-b** midió que G1 deja pasar dos candados mal hechos de 2048 bits: **M3** (p − 1 liso), que Pollard p − 1 abre en 4,4 s, y **M4** (un primo de 20 bits escondido), que ρ abre en 3,3 ms (`evidence/TC024-b/h3.json`; FINDINGS, estación 6).

Aquí se diseña un guardián que mira más cosas y se le ponen trampas, a él también.

**Nombre:** «G3 de candados». No es G1 ni G2 de `verificar.py` (esos son guardianes de recibos y de listas). Tampoco es G2 de TC009 (Pollard como guardián).

## El texto de FIPS 186-5 que se usa

Fuente: `fuentes-externas/F1/N1.pdf` (FIPS 186-5, NIST, 2023), SHA-256 `fbb9c7c2ba442f03c57b63b43c888311903c9d0f29f89b06efdebd9b619140c5` (el mismo de F1-b). Texto sacado con `pdftotext` 26.07.0 (Poppler) en la MacBook, antes de este registro. **El texto extraído pierde el signo de raíz y los superíndices**; el signo √ se comprobó en la imagen de la página (pdftoppm, página 35 impresa = 44 del PDF) y en el apéndice B.9, donde el texto sí lo trae.

- **A.1.1, criterio 2 (p. 35):**
  - «(a) (p – 1) and (q – 1) shall be relatively prime to the public exponent e.»
  - «(b) The private prime factor p shall be selected randomly and shall satisfy ( 2 )(2(nlen / 2) – 1) ≤ p ≤ (2nlen / 2– 1), where nlen is the appropriate length for the desired security_strength.» En la imagen: (√2)(2^((nlen/2) − 1)) ≤ p ≤ (2^(nlen/2) − 1).
  - «(c)» lo mismo para q.
  - «(d) |p – q| > 2(nlen / 2) – 100.» En la imagen: |p − q| > 2^((nlen/2) − 100).
- **A.1.1, criterio 1(b) (p. 35):** «The exponent e shall be an odd positive integer such that: 216 < e < 2256.» (2^16 < e < 2^256).
- **A.1.1, caso A (p. 33):** «Using methods 1 and 2, p and q with lengths equal to one half the length of the modulus are generated.»
- **A.1.3 (pp. 37–38):**
  - Paso 2: «If ((e ≤ 216) OR (e ≥ 2256) OR (e is not odd)), then return (FAILURE, 0, 0).»
  - Paso 4.2: «Obtain a string p of (nlen/2) bits from a DRBG that supports the security_strength.» 4.2.1: «(Optional) The two most significant bits in p may be set arbitrarily.»
  - Paso 4.4: «If ((p < ( 2 )(2(nlen / 2) – 1)), then go to step 4.2.»
  - Paso 4.5: «If (GCD(p − 1, e) = 1), then 4.5.1 Test p for primality as specified in Appendix B.3 …»
  - Paso 5.4 (q): igual que 4.4. Paso 5.5: «If (|p – q| ≤ 2nlen/2 – 100), then go to step 5.2.» Paso 5.6: «If (GCD(q−1, e) = 1) then …»
- **B.9, paso 3 (donde el texto conserva la raíz):** «Generate a random number X … such that √2(2^(nlen/2−1)) ≤ X ≤ (2^(nlen/2) − 1).»
- **Sobre la lisura de p − 1:** F1 (afirmación A6, confirmada) leyó que A.1.3 solo pide `GCD(p − 1, e) = 1`; la condición «(p–1) has a prime factor p1» es del caso B de A.1.1 («Primes with Conditions», A.1.4 a A.1.6), que es otro método, no obligatorio. La tabla A.1 pide en ese caso B factores auxiliares de más de 140 bits para 2048 ≤ nlen ≤ 3071.

## El guardián

G3 recibe p, q, e y nlen (aquí siempre nlen = 2048, el tamaño declarado, no el de n). Acepta la clave solo si pasan las cuatro partes:

| Parte | Qué mira | De dónde sale |
|---|---|---|
| **G3a** | √2·2^(nlen/2 − 1) ≤ x ≤ 2^(nlen/2) − 1, para x = p y para x = q. En enteros exactos: x² ≥ 2^(nlen − 1) y x ≤ 2^(nlen/2) − 1 (nada de coma flotante) | FIPS 186-5 A.1.1 2(b) y 2(c); A.1.3 pasos 4.4 y 5.4 |
| **G3b** | p − 1 y q − 1 **no son B-lisos**: a cada uno le queda un factor primo > B después de quitarle todos los primos ≤ B. **B = 2²⁰**, fijada aquí. Se calcula con mcd repetido contra ∏ primos ≤ 2²⁰ (82 025 primos) | **Más allá de FIPS**: A.1.3 no lo pide (F1, A6) |
| **G3c** | \|p − q\| > 2^(nlen/2 − 100) | A.1.1 2(d); A.1.3 paso 5.5. Es G1 de TC009 |
| **G3d** | mcd(p − 1, e) = 1 y mcd(q − 1, e) = 1 | A.1.1 2(a); A.1.3 pasos 4.5 y 5.6 |

**Por qué B = 2²⁰:** es la cota del ataque Pollard p − 1 de TC009 (su G2) y de TC024. G3b rechaza exactamente lo que ese ataque, con esa cota, podría abrir por el lado de la lisura de p − 1 (y algo más: también los p − 1 lisos con una potencia de primo mayor que B). **Su punto ciego es, por construcción, un p − 1 con un solo factor un poco mayor que B**: se predice abajo (T1).

**Lo que G3 no mira (a propósito, y se dice):** que p y q sean primos; el rango de e (A.1.1 1(b), paso 2 de A.1.3); que d > 2^(nlen/2) (A.1.1 3(a)); p + 1 (el ataque p + 1 de Williams); la calidad del DRBG. G3 es para claves que generamos nosotros: no certifica claves de nadie.

### Variantes y controles del guardián

- **G3b′ (Pollard):** la misma pregunta hecha como la hace el atacante: rechaza si 2^M ≡ 1 (mod p) o (mod q), con M = ∏ r^⌊log_r B⌋ para r primo ≤ B = 2²⁰ (el M de `a_pm1` de TC024). Solo para medir su costo y comparar.
- **C-G3b:** el mcd repetido da el mismo cofactor que dividir de a un primo (en los 13 candados y trampas y en las primeras 500 claves buenas).
- **C-G3c:** G3c da lo mismo que `g1` de TC024 con nlen = 2048.
- **MG-float, un mutante del guardián:** G3a con la cota en coma flotante, `x >= math.sqrt(2) * 2.0**1023`. `math.sqrt(2)` redondea hacia arriba (≈ 1,4142135623730951 > √2): la cota queda ≈ 2^969,8 más arriba que la verdadera. Es el mismo tipo de error que tumbó a TC024-b (F18).
- **Informativos (no son parte de G3):** «e en rango» (2^16 < e < 2^256, e impar) y «d existe» (e invertible módulo mcm(p − 1, q − 1)).

## Entradas fijadas

- **Generador:** el `Flujo` de TC024 (SHAKE-256 en contador), con semilla `TC025/<parte>/v1`. **No es un DRBG aprobado** y la prueba de primalidad es `gmpy2.is_prime(·, 30)`, no la del apéndice B.3: el generador imita los pasos de A.1.3, no es un generador FIPS.
- **Claves buenas:** N = **5000** claves de nlen = 2048 y e = 65537, semilla `TC025/buena/<i>/v1`, i = 0…4999, con los pasos 4.2 a 4.7 y 5.2 a 5.8 de A.1.3 (sin el 4.2.1 opcional: los dos bits altos no se fuerzan, así que el paso 4.4 descarta de verdad). La cota del generador se calcula aparte de la de G3a (⌈√2·2^1023⌉ = isqrt(2^2047) + 1), así cada una controla a la otra. Cada primo se prueba también con BPSW de FLINT. **Por construcción, el generador ya cumple G3a, G3c y G3d**: en las claves buenas lo que se mide de verdad es G3b (que el generador no impone) y el costo.
- **Candados de TC024:** CONTROL, M1, M2, M3 y M4, regenerados con `tc024.candados("TC024")` (la misma semilla) y comparados con `evidence/TC024-b/h3.json` (control C-REPRO). Para G3 se les pone e = 65537 (TC024 no fijaba e).
- **Trampas** (cada una con su semilla; el otro primo sale del generador A.1.3):

| Id | Qué es |
|---|---|
| T0 | p − 1 = 2·∏ primos impares distintos < 2¹⁶ (2¹⁶-liso), con p de 1024 bits y p ≥ √2·2^1023 (a diferencia de M3, que medía 1013 bits) |
| T0q | lo mismo en q (¿mira G3b los dos primos?) |
| T1 | **casi liso**: p − 1 = 2·r·∏ primos < 2¹⁶, con r primo entre 2²⁰ y 1,5·2²⁰ (un solo factor un poco por encima de B); p del tamaño correcto |
| T2a | p = el mayor primo menor que √2·2^1023 (con mcd(p − 1, e) = 1): tiene 1024 bits y está justo debajo de la cota |
| T2b | p de 1024 bits al azar, menor que √2·2^1023 |
| T2c | control de frontera: p = el menor primo mayor o igual que √2·2^1023 |
| T3 | e = 3 y p ≡ 1 (mod 3), es decir mcd(p − 1, 3) = 3; q con mcd(q − 1, 3) = 1 |
| T3c | control: e = 3 con mcd(p − 1, 3) = mcd(q − 1, 3) = 1 |

- **Ataques sobre n de las trampas** (con el arnés de TC024: un hijo con tope de 120 s y 1 GB): Pollard p − 1 etapa 1, base 2, B = 2²⁰ (`a_pm1` de TC024) sobre las 8 trampas, y con B = 2²¹ sobre T1.
- **Máquina:** guerra, WSL2 Ubuntu 24.04 (usuario `cris`), el venv de TC024 (`~/tc024/venv`: Python 3.12.3, python-flint 0.9.0 con FLINT 3.6.0, gmpy2 2.3.2). Máquina compartida: otro agente hace pruebas de navegador al mismo tiempo.
- **Recibo:** `tools/evidencia.py --id TC025` sobre un clon limpio pasado con `git bundle`; el log sellado con `experiments/B0/sellar.py`. Se lanza como **tarea programada de Windows** (`Register-ScheduledTask`, `conhost.exe --headless wsl.exe … lanzar_guerra.sh`, `ExecutionTimeLimit` 0) para no depender del ssh desde la Mac. Si la corrida sale mal, se repite con otro id (`TC025-b`), con registro propio, y se declara. Nunca se mueven archivos de un recibo.
- **Presupuesto:** 1 hora de cómputo y menos de 1,5 GB de RAM. Estimado con el humo: ≈ 25 min y ≈ 100 MB (más un hijo de ataque a la vez, con tope de 1 GB).

## Ya visto antes de este registro

- De TC024 (en sus RESULTADOS): los tamaños de p y q de los cinco candados (M3: 1013 y 1035 bits; M4: 20 y 2028 bits; los demás, 1024 y 1024), G1 en cada uno, y que M3 y M4 abren con p − 1. Por eso las predicciones de G3a en M3 y M4 no son una apuesta: los tamaños ya se conocían. **No se calculó G3 sobre los candados de TC024** (ni mcd(p − 1, 65537) ni el cofactor).
- Dos pruebas de humo en guerra con semillas ajenas (`humo` y `humo2`; candados regenerados con esas semillas, no con `TC024`), con el script final salvo los valores por defecto de N y los dos umbrales de costo (corregidos después de la primera; la segunda corrió con el archivo final, SHA-256 `2990d155…`):
  - las 178 celdas de predicción de candados y trampas salieron como aquí se predice, en las dos;
  - G3: 1 a 4 ms por clave; G3b′: 0,9 a 1,6 s por clave; generar una clave buena: 0,05 a 0,08 s; división ingenua: ≈ 16 ms por clave; Pollard B = 2²⁰ sobre n: ≈ 2,3 s; B = 2²¹ sobre T1: 4,6 a 4,7 s; RSS ≈ 100 MB;
  - en 6 + 4 claves buenas, 0 rechazos; la parte lisa de p − 1 (lo que es ≤ B) tuvo mediana 17 bits y máximo 50 bits (12 primos);
  - **T2a y T2c no dependen de la semilla**: ya los vi (T2a está 1074 por debajo de la cota; T2c, 36 por encima) y vi lo que G3 y MG-float dicen de ellos.
  - Con eso se fijaron N = 5000 y N′ = 1000 (G3b′), y los umbrales de costo.

## Predicciones

### P1 · Candados de TC024 y trampas (cada celda)

«pasa» = P, «rechaza» = R. G3 = el veredicto del guardián entero. G1 = el de TC009 (con nlen = bits de n).

| Clave | G3a p | G3a q | G3b p | G3b q | G3c | G3d p | G3d q | **G3** | G1 | G3b′ | MG-float | e en rango | d existe |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CONTROL | P | P | P | P | P | P | P | **acepta** | P | P | P | P | sí |
| M1 p = q | P | P | P | P | R | P | P | **rechaza** | R | P | P | P | sí |
| M2 \|p − q\| ≈ 2⁵⁰⁰ | P | P | P | P | R | P | P | **rechaza** | R | P | P | P | sí |
| M3 p − 1 liso | R | R | R | P | P | P | P | **rechaza** | P | R | R | P | sí |
| M4 primo de 20 bits | R | R | R | P | P | P | P | **rechaza** | P | R | R | P | sí |
| T0 | P | P | R | P | P | P | P | **rechaza** | P | R | P | P | sí |
| T0q | P | P | P | R | P | P | P | **rechaza** | P | R | P | P | sí |
| T1 casi liso | P | P | P | P | P | P | P | **acepta** (punto ciego) | P | P | P | P | sí |
| T2a | R | P | P | P | P | P | P | **rechaza** | P | P | R | P | sí |
| T2b | R | P | P | P | P | P | P | **rechaza** | P | P | R | P | sí |
| T2c | P | P | P | P | P | P | P | **acepta** | P | P | **R (falsa alarma del mutante)** | P | sí |
| T3 e = 3 | P | P | P | P | P | R | P | **rechaza** | P | P | P | R | **no** |
| T3c e = 3 | P | P | P | P | P | P | P | **acepta** (hueco: G3 no mira el rango de e) | P | P | P | R | sí |

Notas: en CONTROL, M1, M2 y M4 la predicción de G3d tiene un riesgo de ≈ 1/65 536 por primo (que 65 537 divida a p − 1 por azar); en M3, T0, T0q y T1 es segura (los factores de p − 1 son < 2¹⁶ o r > 2²⁰). En M1 el «d existe» se calcula con mcm(p − 1, p − 1); no es una clave RSA válida.

**Ataques sobre n** (abre = devuelve un factor verificado; el tiempo, en el intervalo):

| Trampa | Pollard B = 2²⁰ | Pollard B = 2²¹ |
|---|---|---|
| T0, T0q | **abre**, 0,1 a 60 s | — |
| T1 | **no** | **abre**, 0,1 a 120 s |
| T2a, T2b, T2c, T3, T3c | no | — |

Por qué T1 con B = 2²⁰ no abre: haría falta que r no divida el orden de 2 módulo p, con probabilidad ≈ 1/r ≈ 2⁻²⁰.

Regla de P1: cada celda cumple si lo observado es lo predicho. Se cuentan todas y se publican las que no.

### P2 · Las claves buenas

| Id | Predicción |
|---|---|
| H-BUENAS | G3 acepta las 5000 |
| H-FA | **0 falsas alarmas de G3b** en 5000 claves (10 000 primos). Se publica el intervalo de Clopper–Pearson al 95 %: con 0 de 5000 es [0; 0,074 %]. Ese intervalo dice cuánto pudimos ver con N = 5000, no cuánto vale la tasa: la heurística de Dickman da, para un p − 1 de 1023 bits, ρ(1023/20) ≤ 1/Γ(52,15) ≈ 4·10⁻⁶⁷ por primo (cálculo, no medición) |
| H-COSTO-G3 | mediana del costo de G3 entero (las cuatro partes) entre 0,5 y 20 ms por clave. Se publica también el p95 y el máximo |
| H-COSTO-G3b′ | mediana de G3b′ (Pollard sobre p y q) entre 0,5 y 5 s por clave, en las primeras 1000 |
| H-G3b′ | G3b′ y G3b dan lo mismo en esas 1000 (todas pasan) |
| H-MGf | el mutante MG-float acepta las 5000 (para caer entre √2·2^1023 y la cota redondeada, un primo al azar tiene probabilidad ≈ 2⁻⁵²) |
| Sin predicción | la parte lisa de p − 1 (mediana y máximo, en bits); el costo de generar una clave |

### Controles (si uno falla, lo que controla no vale)

| Control | Predicción |
|---|---|
| C-REPRO | los cinco candados regenerados son idénticos a `evidence/TC024-b/h3.json` (p, q y n) |
| C-PRIMOS | p y q de candados y trampas son primos según FLINT (prueba hasta 1100 bits; BPSW arriba); en las claves buenas, BPSW de FLINT |
| C-G3b | mcd repetido = división ingenua en todas las revisadas |
| C-G3c | G3c = G1 (nlen = 2048) en todas |

Los veredictos los calcula el mismo `tc025.py` (`veredictos.json`), con estas predicciones copiadas en el código (`PRED`, `PRED_EXTRA` y los umbrales de `pred_buenas`). Las diferencias con lo predicho son resultados: el script sale con 0 igual.

## Evidencia que deja

`evidence/TC025/`: `TC025.run.json` (recibo), `TC025.log.tsv` (log sellado), `TC025.out`, `TC025.err`, `entorno.txt`, `recursos.csv`, `g3.json` (candados y trampas con p, q, n, cada parte de G3, variantes y ataques), `buenas.tsv` (una fila por clave buena, con p y q en hexadecimal), `costos.json` y `veredictos.json`.

## Qué NO dice

- **No certifica claves reales.** G3 se prueba con claves fabricadas aquí con un generador de pruebas; no se corrió sobre ninguna clave de nadie, y pasar G3 no hace segura a una clave.
- **G3b va más allá de FIPS 186-5:** A.1.3 no pide nada sobre la lisura de p − 1. Una clave que G3b rechaza puede cumplir FIPS. Y al revés: pasar G3b no protege de un Pollard con una cota mayor, ni de la etapa 2, ni de p + 1, ni de ECM.
- G3a y G3d son condiciones de forma: rechazar T2 no quiere decir que haya un ataque conocido contra esa clave.
- Nada sobre la hipótesis de Riemann.
- No es una reproducción independiente: el mismo autor escribió el generador, el guardián, las trampas y las predicciones, y gmpy2 y FLINT son herramienta y verificador a la vez.
