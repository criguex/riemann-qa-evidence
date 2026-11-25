# TC024 · ¿Qué tan difícil es des-multiplicar? Pruebas de estrés de los candados

Registrado el 2026-11-25, antes de la corrida con recibo. Los scripts (`experiments/TC024/tc024.py`, `oraculo_h4.py`, `pagina.mjs`, `analizar.py` y `correr.sh`) se commitean junto con este registro y no se cambian después de correr.
La versión legible está en [`features/10-candados-estres.feature`](../features/10-candados-estres.feature).

Uso de IA: lo escribe y lo corre un asistente de IA (Claude Code, Opus 5.5) a pedido de Cristian Guerra. **No es una reproducción independiente.**

## Por qué

La estación 6 del sitio (`site/candados.html`) dice que multiplicar dos primos es fácil y que des-multiplicar el resultado es dificilísimo cuando los números son enormes. Aquí se mide eso, con datos y no de memoria: cuánto cuesta multiplicar, cuánto cuesta factorizar con tres métodos a medida que crece el candado, qué candados mal hechos se abren de un golpe y si el JavaScript de la página aguanta entradas extremas.

**Solo semiprimos generados aquí**, con semilla fija y con fines educativos. No se ataca ninguna llave real de nadie.

## Entradas fijadas

- **Generador:** SHAKE-256 en contador (como TC009). Semilla `TC024/<parte>/<tamaño>/<repetición>/v1`. Cada primo de k bits tiene los dos bits altos en 1 (así n = p·q tiene exactamente 2k bits) y pasa `gmpy2.is_prime(·, 30)`.
- **Test independiente de cada primo y de cada factor hallado:** FLINT (`fmpz.is_prime`, que prueba primalidad, hasta 1100 bits; `fmpz.is_probable_prime`, BPSW, arriba de 1100 bits) y además `gmpy2.is_prime(·, 30)` para los factores. Cada factorización se comprueba multiplicando de vuelta.
- **Máquina:** guerra, WSL2 Ubuntu 24.04 en Windows, Intel i7-12650H (16 hilos: núcleos P y E mezclados, sin fijar), Python 3.12.3 (venv con uv en `~/tc024/venv`), python-flint 0.9.0 (FLINT 3.6.0, 1 hilo), gmpy2 2.3.2 (GMP 6.3.0), sympy 1.14.0 (no se usa en las cuentas), Node v22.23.5 (binario oficial en `~/tc024/node`, SHA-256 comprobado contra `SHASUMS256.txt`).
- **Recibo:** `tools/evidencia.py --id TC024` corrido en guerra sobre un clon del repo pasado con `git bundle`; el log entero sellado con `experiments/B0/sellar.py`. Si la corrida sale mal, se repite con otro id (`TC024-b`) y se declara.
- **Presupuesto:** a lo sumo 2 horas de cómputo en guerra. RAM: cada intento corre en un proceso hijo con `RLIMIT_AS` (512 MB para tentativa y ρ, 768 MB para FLINT en H2, 1 GB en H3); a lo sumo 4 procesos de cálculo a la vez. `recursos.csv` mide RAM y carga cada 15 s.
- **Qué usa FLINT por dentro** (leído en el código fuente de FLINT v3.6.0, la versión que trae python-flint 0.9.0; `src/fmpz_factor/factor.c` SHA-256 `1090f508…`, `factor_no_trial.c` `72ab9bd9…`, `factor_smooth.c` `b955cbc1…`, `src/ulong_extras/factor.c`):
  - n de una palabra (≤ 64 bits): `n_factor`: división por tentativa, Pollard–Brent ρ, el método de una línea de Hart y SQUFOF.
  - n mayor: división por tentativa (1000 primos), prueba de primalidad, potencia perfecta, `fmpz_factor_smooth` (tentativa con árbol y ECM con curvas de Montgomery, buscando factores de hasta bits/3 − 17 bits, como mucho 100), y después **SQUFOF si el cofactor tiene ≤ 76 bits** o **la criba cuadrática (`qsieve_factor`)** si es mayor. Cada factor que devuelve tiene su primalidad probada.
  - La documentación en línea (3.7.0-dev) dice lo mismo en una frase: «combines trial division, perfect power detection, the elliptic curve method, Pollard–Brent rho, SQUFOF and the quadratic sieve, and proves the primality of every factor it returns».

## Ya visto antes de este registro (pruebas de humo, semilla `humo`, no cuentan)

Se corrieron para fijar topes y comprobar que el código anda. Se declaran porque ya conozco esos números:

- `cver` completo (6 de 6 responden) y H1 completo con la semilla `humo`: la mediana más alta fue 4,3 µs (int de Python, p y q de 2048 bits); el control del reloj, 25 ms.
- H2: tentativa en 40, 48 y 52 bits (52 bits ≈ 1,5 s); ρ en 64, 80 y 96 bits (96 bits ≈ 2 a 5 s); FLINT en 64 a 240 bits (160 bits ≈ 0,4 s; 200 bits ≈ 4 a 8 s; 240 bits ≈ 63 a 82 s de pared, 50 a 62 s de CPU, 97 MB de RSS). Y un ajuste de prueba de FLINT con solo 128 a 152 bits dio c = 0,66.
- Los cinco candados de H3 generados con la semilla `humo` (tamaños y G1), sin correr ningún ataque sobre ellos. Los ataques solo se probaron con números chicos de TC009 (10007·10009 con Fermat; 2311·1019 con p − 1).
- H4: solo el caso de control K1 (61 y 53, «HOLA») para comprobar el DOM falso.

## Hipótesis y predicciones

### H1 · Multiplicar es instantáneo

p × q con p y q de 16, 32, 64, 128, 256, 512, 1024 y 2048 bits, con `int` de Python y con `gmpy2.mpz`. `timeit`: al menos 10 000 multiplicaciones por medida, 15 medidas, se reporta la mediana por multiplicación.

| Predicción | Regla |
|---|---|
| Toda mediana < 1 ms | PASS si se cumple en los 16 casos y el producto es correcto |
| (más fina) toda mediana < 10 µs | se reporta aparte |
| Control del reloj: el mismo cronómetro ve > 1 ms en la tentativa sobre un semiprimo de 40 bits | si no, H1 queda inválida |

### H2 · Des-multiplicar explota

Semiprimos balanceados (p y q de bits/2 bits cada uno). Los mismos n para los tres métodos. 3 semiprimos por tamaño.

| Método | Qué es | Tamaños de n | Tope por intento | Presupuesto |
|---|---|---|---|---|
| tentativa | División por tentativa en Python puro: 2 y luego impares hasta √n | 20, 24, …, 120 | 60 s | 15 min |
| ρ | Pollard ρ, variante de Brent, 128 diferencias por mcd, aritmética gmpy2 | 20, 24, …, 200 | 120 s | 20 min |
| FLINT | `fmpz.factor` (ver arriba) | 20, 24, …, 196 y 200, 210, …, 400 | 300 s | 35 min |

Regla de parada: un método para después del primer tamaño en el que algún intento llega al tope, o cuando se le acaba su presupuesto (se mira al final de cada tamaño). Tiempo = pared (`perf_counter`) dentro del hijo, solo alrededor del método; también se publica el de CPU. Los tres métodos y H3 corren a la vez (4 procesos de cálculo en 16 hilos): eso mete ruido y se declara.

**Ajustes** (sobre medianas de tamaños con los 3 intentos terminados y verificados, y mediana ≥ 10 ms):

| Método | Forma | Predicción |
|---|---|---|
| tentativa | log₂ t = a + b·bits (teoría: b = 1/2, porque se prueban ~√n divisores) | b en [0,40; 0,60]; último tamaño completo entre 56 y 64 bits |
| ρ | log₂ t = a + b·bits (teoría: b = 1/4, porque se esperan ~√p pasos) | b en [0,20; 0,33]; último tamaño completo entre 100 y 124 bits. También se ajustan los pasos y la variante con b fijo en 1/4 |
| FLINT | ln t = a + c·√(ln n · ln ln n) (forma L[1/2] de la criba cuadrática), solo con n ≥ 128 bits | c en [0,6; 1,4]; último tamaño completo entre 230 y 290 bits |
| Orden | Desde 56 bits, en cada tamaño medido por varios métodos (mediana ≥ 1 ms): FLINT < ρ < tentativa | 0 violaciones |

**Extrapolación (marcada como tal; no es una medición):** con cada ajuste se calcula t(1024) y t(2048) en segundos y en años, para un núcleo de guerra. Supuestos: la misma máquina, la misma implementación, la curva sigue igual fuera del rango medido, sin límite de memoria; en tentativa y ρ se ignora que la aritmética de números más grandes cuesta más (eso hace la extrapolación **más baja** de lo real). La criba cuadrática no es el mejor algoritmo conocido para esos tamaños: se agrega, aparte y marcada como referencia (no medida), la escala L[1/3, (64/9)^(1/3)] de la criba del cuerpo de números (GNFS), anclada en RSA-250 (829 bits, ≈ 2700 años-núcleo, según Wikipedia, «RSA numbers»; la fuente primaria no se pudo abrir), sin el término o(1). Edad del universo: 1,38·10¹⁰ años (Planck 2018, según Wikipedia).

| Predicción | Regla |
|---|---|
| A 2048 bits, los tres métodos medidos (en un núcleo) dan más que la edad del universo; a 1024 bits, más de 10⁶ años | PASS si las 6 desigualdades se cumplen |

### H3 · Los candados mal hechos se abren rápido

Cinco candados de **2048 bits** (el tamaño de RSA-2048), uno de cada tipo:

| Candado | Cómo se fabrica |
|---|---|
| CONTROL | p y q de 1024 bits al azar |
| M1 | p = q (n = p²) |
| M2 | q = el siguiente primo después de p + 2⁵⁰⁰ (\|p − q\| ≈ 2⁵⁰⁰) |
| M3 | p − 1 = 2·(primos distintos < 2¹⁶), q al azar; n de 2048 bits |
| M4 | p de 20 bits escondido; q de 2028 bits |

Ataques sobre cada candado (cada uno en su proceso, con su tope): **Fermat** (2²⁰ iteraciones, como TC009), **Pollard p − 1** (solo etapa 1, B = 2²⁰, base 2, como TC009), **tentativa** hasta 2²⁴, **ρ** (tope 60 s) y **FLINT** (tope 120 s, 1 GB). «Abre» = devuelve un factor que pasa la verificación. También se anota el guardián **G1** de TC009 (\|p − q\| > 2^(nlen/2 − 100)).

Predicción (orden de magnitud; «no» = no abre dentro de su tope o presupuesto):

| Candado | G1 | Fermat | p − 1 | tentativa 2²⁴ | ρ 60 s | FLINT 120 s |
|---|---|---|---|---|---|---|
| CONTROL | pasa | no | no | no | no | no |
| M1 p = q | rechaza | **abre**, 10⁻⁶ a 10⁻² s (1 iteración) | no | no | no | **abre**, 10⁻² a 120 s (potencia perfecta y prueba de primalidad de p; tiempo sin predicción firme) |
| M2 primos cercanos | rechaza | **abre**, 10⁻⁶ a 10⁻² s | no | no | no | no |
| M3 p − 1 liso | pasa | no | **abre**, 0,1 a 30 s | no | no | no |
| M4 primo chico | pasa (punto ciego de G1) | no | **abre**, 0,1 a 30 s (p − 1 < 2²⁰ es 2²⁰-liso) | **abre**, 10⁻³ a 1 s | **abre**, 10⁻⁴ a 0,1 s | **sin predicción** (ECM halla p rápido, pero FLINT tiene que probar que q, de 2028 bits, es primo) |

Regla: cada celda cumple si coincide abre/no abre y, cuando abre, el tiempo cae en el intervalo. El control tiene que quedar cerrado en las 5 columnas; si algún ataque lo abre, H3 queda inválida.

### H4 · El candado de la página

`site/candados.html` **no se edita** (otro agente lo está arreglando). Cómo se corre sin navegador:

1. `pagina.mjs` lee los dos `<script>` de la página tal cual y al de la estación 6 le agrega **una sola línea** antes de `window.__listo = true;` que expone sus funciones internas (`window.__exp = {…}`). Se guardan los SHA-256 del HTML, de cada script y del script modificado.
2. Los corre en `node:vm` con un DOM falso mínimo (`getElementById`, `<select>`, `<tbody>`, botones, `setTimeout` en cola). `fetch` falla a propósito: `marcador.json` no entra en las cuentas.
3. Cada caso corre en un contexto nuevo con tope de tiempo de `vm` (5 s; 20 s para K8 y los `esPrimo`; 30 s para el espía). «Cuelga» = pasó el tope.
4. «Interfaz»: el `<select>` solo acepta los valores de sus opciones (los 21 primos de 11 a 97), y uno ajeno lo deja en «» como un navegador. «Función»: el valor entra crudo, **cosa que la interfaz no permite**.
5. El oráculo de primalidad es FLINT (`oraculo_h4.py`), no el JavaScript.

Clases: `ok`, `rechaza con aviso`, `falso` (resultado equivocado sin aviso), `excepción` (se cae), `cuelga`, `abre bien` / `no abre` (espía), `inyección`. Las predicciones de cada caso están escritas en `pagina.mjs`:

| Caso | Entrada | ¿Por la interfaz? | Predicción |
|---|---|---|---|
| K1 control | 61 y 53, «HOLA» | sí | ok |
| K2 | p = q = 61 | sí | rechaza con aviso |
| K3 | p = 0 | no | excepción (división entre 0n al cerrar) |
| K4 | p = 1 | no | cuelga (φ = 0: el bucle que busca e no termina) |
| K5 | p = −7 | no | falso |
| K6 | p = 15, q = 21 (no son primos) | no | falso |
| K7 | p = 2, q = 3 (n = 6 < 26) | no | falso |
| K8 | p y q primos de 1024 bits | no | ok |
| K9 a K12 | p = «abc», «», «7.5», «1e2» | no | excepción (`BigInt` no los acepta; «» da 0n) |
| T1 | mensaje vacío | sí | rechaza con aviso |
| T2 | «ñandú 123 ¡hola!» | sí | ok (se queda con las letras A a Z) |
| T3 | 100 000 letras | sí | ok (corta en 12) |
| T4 | `<img src=x onerror=alert(1)>` | sí | ok, sin inyección en la tabla |
| T5 | «ﬀ» | sí | ok |
| U1 | los 441 pares de los `<select>` × las 26 letras | sí | ok: 420 pares ida y vuelta bien, 21 (p = q) rechazados. Además se mide (sin predicción) cuántas letras distintas de A quedan iguales al cerrar y cuántas no se reducen módulo n (mᵉ < n) |
| E1 a E4, E7 a E10 | `esPrimo` con 561, 101, 3215031751, 3825123056546413051, 2¹²⁷ − 1, 2⁵²¹ − 1, un primo de 1024 bits y un semiprimo de 2048 bits | no | ok |
| E5, E6 | `esPrimo` con 318665857834031151167461 y 3317044064679887385961981 (TC010: pasan las bases 2 a 37) | no | **falso** (dice primo) |
| E11 | `esPrimo(0)`, `(1)`, `(−5)` | no | ok |
| E12 | `esPrimo(7)` con un Number | no | excepción |
| R | `raiz` de n de 40 a 2048 bits (`Math.sqrt` de un Number y corrección de a 1) | no | ok hasta 140 bits; 150 y 160 sin predicción; cuelga de 170 a 1024 bits; excepción en 2048 (Number = Infinity) |
| F1, F2 controles | el espía con los candados «cerca» y «lejos» de la página | sí | abre bien; no abre |
| F3 | n = 101 (primo) | no | falso («los primos eran 1 y 101») |
| F4, F5 | n = 0, n = 1 | no | falso |
| F6 | n = 10007² | no | abre bien |
| F7 | n = −15 | no | falso |
| F8 | semiprimo de 256 bits | no | cuelga (en `raiz`) |
| F9 | semiprimo de 2048 bits | no | excepción (en `raiz`) |

Predicción general de H4: **con lo que la interfaz deja hacer (K1, K2, T1 a T5, U1, F1, F2) no se cae, no se cuelga ni da resultados falsos**; con entradas fuera de la interfaz, sí, en los casos marcados.

### Controles de corrección

| Control | Predicción |
|---|---|
| C-CORRECCIÓN | 0 factorizaciones que no se verifican (producto y primalidad con FLINT y gmpy2); los primos generados pasan el test de FLINT |
| C-VER | el verificador acepta un factor bueno y rechaza 5 falsos (f + 2, 1, n, un primo que no divide, un compuesto que divide) |

Los veredictos automáticos los calcula `analizar.py` (`veredictos.json`); `RESULTADOS.md` los copia y comenta.

## Evidencia que deja

`evidence/TC024/`: `TC024.run.json` (recibo), `TC024.log.tsv` (log sellado), `entorno.txt`, `recursos.csv`, `h1.json`, `h2_<método>.tsv` y `.json` (datos crudos: n, p, q, estado, tiempos, pasos, factor, verificación), `h3.json`, `cver.json`, `h4_oraculo.json`, `h4.json`, `medianas.tsv`, `ajustes.json`, `veredictos.json`. Después, en la MacBook: la gráfica (SVG claro y oscuro) y el video (`evidence/TC024/video/`), con cada cifra tomada de esos archivos.

## Qué NO dice

- Nada sobre la hipótesis de Riemann. La seguridad de RSA no depende de RH, y esto tampoco la toca.
- Que RSA-2048 sea seguro: la extrapolación es de **nuestros** métodos en **un** núcleo; con el mejor algoritmo conocido y muchas máquinas el número baja mucho (por eso va la referencia GNFS). No dice nada de computadoras cuánticas.
- Que los generadores reales de llaves eviten M1 a M4: aquí se fabrican a propósito, con un generador de pruebas que no es de llaves.
- Que FLINT sea lento o rápido en general: se mide en una máquina compartida, con ruido.
