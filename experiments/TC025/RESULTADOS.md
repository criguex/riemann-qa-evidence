# TC025 · Un guardián que ve los candados débiles. Resultados

Registro previo: [prereg/TC025-guardian-de-candados.md](../../prereg/TC025-guardian-de-candados.md) (commit `5d3a1b8`, antes de correr).
Versión legible: [features/11-guardian-de-candados.feature](../../features/11-guardian-de-candados.feature).

- **Dónde:** guerra, WSL2 Ubuntu 24.04 (Intel i7-12650H, 16 hilos, sin fijar), Python 3.12.3, python-flint 0.9.0 (FLINT 3.6.0, 1 hilo), gmpy2 2.3.2 (GMP 6.3.0). La máquina es compartida: otro agente hacía pruebas de navegador al mismo tiempo.
- **Quién:** un asistente de IA (Claude Code, Opus 5.5), a pedido de Cristian Guerra. **No es una reproducción independiente.**
- **Solo claves generadas aquí** con semilla fija. Ninguna llave real de nadie.
- **«G3 de candados»** no es G1 ni G2 de `verificar.py`: es un guardián de claves RSA (p, q, e, nlen).

## La corrida

| Corrida | Recibo | Commit | Duración | Código | Árbol limpio |
|---|---|---|---|---|---|
| TC025 | `evidence/TC025/TC025.run.json` | `5d3a1b8` | 1456 s (24,3 min) | 0 | sí (`cambios_sin_commit: false`) |

Una sola corrida, sin repeticiones. Se lanzó como tarea programada de Windows en guerra (`TC025-guardian`: `conhost.exe --headless wsl.exe -u cris -e bash -l ~/tc025/lanzar_guerra.sh TC025 tc025-guardian`, `ExecutionTimeLimit` 0, sesión interactiva de criguex) sobre un clon del `git bundle` de la rama. El avance se revisó por ssh y la tarea se borró al terminar. Antes hubo dos pruebas de humo con semillas ajenas (`humo` y `humo2`), declaradas en el registro previo.

## El guardián y el texto de FIPS

| Parte | Regla | Fuente |
|---|---|---|
| G3a | √2·2^1023 ≤ p, q ≤ 2^1024 − 1, con enteros exactos (x² ≥ 2^2047) | FIPS 186-5 A.1.1 2(b) y 2(c); A.1.3 pasos 4.4 y 5.4 |
| G3b | p − 1 y q − 1 no son 2²⁰-lisos | **más allá de FIPS** (A.1.3 no lo pide; F1, A6) |
| G3c | \|p − q\| > 2⁹²⁴ | A.1.1 2(d); A.1.3 paso 5.5 (es G1 de TC009) |
| G3d | mcd(p − 1, e) = mcd(q − 1, e) = 1 | A.1.1 2(a); A.1.3 pasos 4.5 y 5.6 |

El texto exacto, sacado con `pdftotext` 26.07.0 de `fuentes-externas/F1/N1.pdf` (SHA-256 `fbb9c7c2…9b619140c5`, el de F1-b), está citado en el registro previo. Lo esencial:

- A.1.1 2(b): «The private prime factor p shall be selected randomly and shall satisfy ( 2 )(2(nlen / 2) – 1) ≤ p ≤ (2nlen / 2– 1)». El texto extraído pierde la raíz y los superíndices; en la imagen de la página 35 se lee (√2)(2^((nlen/2) − 1)) ≤ p ≤ (2^(nlen/2) − 1), y el apéndice B.9 (paso 3) lo trae con la raíz: «√2(2^(nlen/2−1)) ≤ X ≤ (2^(nlen/2) − 1)».
- A.1.1 2(a): «(p – 1) and (q – 1) shall be relatively prime to the public exponent e.» 2(d): «|p – q| > 2(nlen / 2) – 100.»
- A.1.3 paso 4.4: «If ((p < ( 2 )(2(nlen / 2) – 1)), then go to step 4.2.» Paso 4.5: «If (GCD(p − 1, e) = 1), then 4.5.1 Test p for primality …». Paso 5.5: «If (|p – q| ≤ 2nlen/2 – 100), then go to step 5.2.»
- A.1.1 1(b) y A.1.3 paso 2: e impar con 2¹⁶ < e < 2²⁵⁶ («If ((e ≤ 216) OR (e ≥ 2256) OR (e is not odd)), then return (FAILURE, 0, 0).»). **G3 no lo mira** (se ve en T3c).

## Veredictos

**178 de 178 celdas como se predijo** (`evidence/TC025/veredictos.json`), los 4 controles respondieron y las 6 predicciones sobre las claves buenas se cumplieron.

### Candados de TC024 (`evidence/TC025/g3.json`)

Regenerados con la semilla `TC024`: idénticos a `evidence/TC024-b/h3.json` en los cinco (C-REPRO). e = 65537.

| Candado | G3a p, q | G3b p, q | G3c | G3d p, q | **G3** | G1 (TC009) | Predicho |
|---|---|---|---|---|---|---|---|
| CONTROL | pasa, pasa | pasa, pasa | pasa | pasa, pasa | **acepta** | pasa | sí |
| M1 · p = q | pasa, pasa | pasa, pasa | **rechaza** | pasa, pasa | **rechaza** | rechaza | sí |
| M2 · \|p − q\| ≈ 2⁵⁰⁰ | pasa, pasa | pasa, pasa | **rechaza** | pasa, pasa | **rechaza** | rechaza | sí |
| M3 · p − 1 liso (p de 1013 bits, q de 1035) | **rechaza, rechaza** | **rechaza**, pasa | pasa | pasa, pasa | **rechaza** | pasa | sí |
| M4 · p de 20 bits (q de 2028) | **rechaza, rechaza** | **rechaza**, pasa | pasa | pasa, pasa | **rechaza** | pasa | sí |

G3 rechaza los cuatro candados mal hechos y acepta el de control. Los dos que G1 dejaba pasar (M3 y M4) los atrapan dos partes a la vez: G3a, porque ninguno de sus primos tiene 1024 bits, y G3b, porque p − 1 es liso (en M4, p − 1 < 2²⁰). Para ver G3b solo, hacían falta las trampas T0 y T0q.

### Trampas

| Trampa | Qué es | Partes que rechazan | **G3** | Pollard B = 2²⁰ sobre n | Predicho |
|---|---|---|---|---|---|
| T0 | p − 1 2¹⁶-liso (72 factores primos distintos, el mayor 65 213), p de 1024 bits ≥ √2·2^1023 | G3b (p) | **rechaza** | **abre** en 2,40 s | sí |
| T0q | lo mismo en q (73 factores primos) | G3b (q) | **rechaza** | **abre** en 2,26 s | sí |
| T1 | **casi liso**: p − 1 = 2·r·∏ primos < 2¹⁶, r = 1 215 647 (2^20,21) | ninguna | **acepta** (punto ciego) | no abre (2,46 s); **con B = 2²¹ abre en 4,82 s** | sí |
| T2a | p = el mayor primo < √2·2^1023 (1074 por debajo de la cota) | G3a (p) | **rechaza** | no abre | sí |
| T2b | p de 1024 bits al azar < √2·2^1023 (p ≈ 1,371·2^1023) | G3a (p) | **rechaza** | no abre | sí |
| T2c | control: p = el menor primo ≥ √2·2^1023 (36 por encima) | ninguna | **acepta** | no abre | sí |
| T3 | e = 3 y mcd(p − 1, 3) = 3 | G3d (p) | **rechaza**; la clave no tiene d | no abre | sí |
| T3c | e = 3 y mcd = 1 (control) | ninguna | **acepta**, aunque FIPS no permite e = 3 | no abre | sí |

G1 de TC009 dejó pasar las ocho trampas, como se predijo.

**Las trampas que pasaron al guardián (las dos predichas):**

- **T1, el p − 1 casi liso.** G3b con B = 2²⁰ lo deja pasar porque a p − 1 le queda un factor (r, de 21 bits) por encima de B. Pollard con la misma cota tampoco lo abre, pero con B = 2²¹ lo abre en 4,8 s. Es el punto ciego de cualquier cota B: G3b solo cubre al atacante que usa esa cota (o una menor).
- **T3c, e = 3 con mcd = 1.** G3 la acepta: sus cuatro partes se cumplen. FIPS 186-5 la rechazaría por el rango de e (A.1.1 1(b)), que G3 no mira. El chequeo informativo «e en rango» sí la rechaza.

### El mutante del guardián MG-float

G3a escrito con `x >= math.sqrt(2) * 2.0**1023` (la cota queda ≈ 2^969,8 por encima de la verdadera, porque `math.sqrt(2)` redondea hacia arriba): rechazó T2a y T2b, como G3a, y **también T2c**, el primo 36 por encima de la cota verdadera, que G3a acepta. Es una falsa alarma en la frontera, la predicha. En las 5000 claves buenas no se notó (0 rechazos): ningún primo cayó en esa franja, que es ≈ 2⁻⁵² del rango.

### Claves buenas (`evidence/TC025/buenas.tsv`, `costos.json`)

5000 claves de 2048 bits con e = 65537, hechas con los pasos de A.1.3 (sin forzar los dos bits altos, así que el paso 4.4 descarta de verdad: el menor primo salió en 1,41424·2^1023, ya pegado a √2 ≈ 1,41421).

| Predicción | Observado | Veredicto |
|---|---|---|
| H-BUENAS: G3 acepta las 5000 | 5000 de 5000; ninguna parte rechazó ninguna | **cumple** |
| H-FA: 0 falsas alarmas de G3b | 0 de 5000 claves (10 000 primos). **IC 95 % de Clopper–Pearson por clave: [0; 0,074 %]** | **cumple** |
| H-COSTO-G3: mediana entre 0,5 y 20 ms | **2,63 ms por clave** (p95 4,56 ms; máximo 10,2 ms; mínimo 1,25 ms) | **cumple** |
| H-COSTO-G3b′: mediana entre 0,5 y 5 s | **1,06 s por clave** (de 0,89 a 1,61 s), en 1000 claves | **cumple** |
| H-G3b′: G3b′ = G3b en esas 1000 | 1000 de 1000 (todas pasan) | **cumple** |
| H-MGf: el mutante acepta las 5000 | 5000 de 5000 | **cumple** |

**Tasa de falsas alarmas de G3b:** 0 de 5000 claves. El intervalo [0; 0,074 %] dice cuánto se podía ver con N = 5000, no cuánto vale la tasa: la cota de Dickman, ρ(u) ≤ 1/Γ(u + 1) con u = 1023/20, da ≈ 3,6·10⁻⁶⁷ por primo (es un cálculo heurístico, no una medición).

**Costo por clave:** G3 entero, 2,63 ms (mediana). Hacerle la misma pregunta a Pollard (G3b′: 2^M mod p y mod q, con M de 1,5 Mbit) cuesta 1,06 s, unas 400 veces más. Dividir de a un primo por los 82 025 primos ≤ 2²⁰ (el control C-G3b) cuesta 20 ms. Generar una clave buena, 45 ms (mediana).

**Sin predicción (medición):** la parte 2²⁰-lisa de p − 1 (lo que es ≤ 2²⁰) tuvo mediana 18,8 bits; el 99 % quedó debajo de 64,5 bits y el máximo fue 108,3 bits (q de la clave 236), lejos de los 1023 que haría falta para que G3b rechace.

### Controles

| Control | Resultado |
|---|---|
| C-REPRO: los cinco candados regenerados = `evidence/TC024-b/h3.json` | 5 de 5 idénticos (p, q y n) |
| C-PRIMOS: p y q primos según FLINT | 26 de 26 en candados y trampas (prueba de primalidad hasta 1100 bits; BPSW en el q de 2028 bits de M4); 10 000 de 10 000 en las claves buenas (BPSW) |
| C-G3b: mcd repetido = división de a un primo | 13 de 13 claves (26 primos) y 500 de 500 claves buenas |
| C-G3c: G3c = G1 con nlen = 2048 | 13 de 13 y 5000 de 5000 |

## Presupuesto

Corrida con recibo: 1456 s (24,3 min) de pared, en un solo proceso más un hijo por ataque. Pruebas de humo: ≈ 2,6 min. Total ≈ 27 min de cómputo, dentro de la hora. RAM: el RSS de `tc025.py` llegó a 122 MB (`recursos.csv`, cada 15 s); los hijos de Pollard, 44 a 46 MB. Carga máxima de WSL, 3,6.

## Observaciones no previstas (sin interpretar)

- El costo de G3 lo pone G3b: el mcd con el producto de los primos ≤ 2²⁰ (1,51 Mbit) se repite hasta que da 1, y G3a, G3c y G3d son unas pocas operaciones.
- En 108 de los 10 000 primos de las claves buenas, la parte 2²⁰-lisa de p − 1 pasó de 64 bits.
- En la trampa T1, los factores de p − 1 que son ≤ 2²⁰ (el 2 y 70 primos impares < 2¹⁶) ya suman 1003,6 bits: G3b la deja pasar por un solo factor de 21 bits.

## Qué NO dice

- **No certifica claves reales.** G3 se probó con claves fabricadas aquí con un generador de pruebas (SHAKE-256, que no es un DRBG aprobado, y `gmpy2.is_prime` en lugar de la prueba del apéndice B.3). No se corrió sobre ninguna clave de nadie, y pasar G3 no hace segura a una clave.
- **G3b va más allá de FIPS 186-5:** A.1.3 no pide nada sobre la lisura de p − 1 (F1, A6). Una clave que G3b rechaza puede cumplir FIPS. Y pasar G3b no protege de Pollard con una cota mayor (T1), de la etapa 2, de p + 1 ni de ECM.
- G3 tampoco mira el rango de e (T3c), que d > 2^(nlen/2) (A.1.1 3(a)), ni que p y q sean primos.
- Rechazar T2a o T2b es una regla de forma: no hay un ataque conocido contra esas claves.
- El generador ya impone G3a, G3c y G3d, así que en las claves buenas la tasa medida de esas tres partes es 0 por construcción. Lo que se midió de verdad es G3b.
- El intervalo de falsas alarmas sale de 5000 claves; no dice cómo se comporta G3b con generadores defectuosos.
- Nada sobre la hipótesis de Riemann.
- No es una reproducción independiente: el mismo autor escribió el generador, el guardián, las trampas y las predicciones, y gmpy2 y FLINT son herramienta y verificador a la vez.
