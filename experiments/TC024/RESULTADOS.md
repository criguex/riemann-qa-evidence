# TC024 · ¿Qué tan difícil es des-multiplicar? Resultados

Registros previos: [prereg/TC024-estres-de-candados.md](../../prereg/TC024-estres-de-candados.md) (commit `64459fd`, antes de correr), [prereg/TC024-b-repeticion-h3-y-h4.md](../../prereg/TC024-b-repeticion-h3-y-h4.md) (`b88e698`, después de ver TC024) y [prereg/TC024-c-raiz-sin-redondeo.md](../../prereg/TC024-c-raiz-sin-redondeo.md) (`dd8ac36`, después de ver TC024-b).
Versión legible: [features/10-candados-estres.feature](../../features/10-candados-estres.feature).

- **Dónde:** guerra, WSL2 Ubuntu 24.04 (Intel i7-12650H, 16 hilos, núcleos P y E sin fijar), Python 3.12.3, python-flint 0.9.0 (FLINT 3.6.0, 1 hilo), gmpy2 2.3.2 (GMP 6.3.0), Node v22.23.5. La máquina es compartida.
- **Quién:** un asistente de IA (Claude Code, Opus 5.5), a pedido de Cristian Guerra. **No es una reproducción independiente.**
- **Solo semiprimos generados aquí** con semilla fija. Ninguna llave real de nadie.

## Las tres corridas (todas con recibo, árbol limpio)

| Corrida | Recibo | Commit | Duración | Código | Qué cuenta de ella |
|---|---|---|---|---|---|
| TC024 | `evidence/TC024/TC024.run.json` | `64459fd` | 1786 s | **1** | H1, C-VER, H2 (y el análisis de H2) |
| TC024-b | `evidence/TC024-b/TC024-b.run.json` | `b88e698` | 871 s | 0 | H3 |
| TC024-c | `evidence/TC024-c/TC024-c.run.json` | `dd8ac36` | 90 s | 0 | H4 y los veredictos finales (`evidence/TC024-c/veredictos.json`) |

Por qué hubo tres (errores míos, en [FINDINGS F17 y F18](../../FINDINGS.md)):

1. **TC024 se cayó en dos partes.** `h3()` hacía `factor, extra = r["res"]` y ρ devuelve tres valores: el proceso de H3 se cayó en M4 · ρ (segundo 767). Y en H4, el barrido U1 de `pagina.mjs` le aplicaba `BigInt` al texto entero del match y Node se cayó (segundo 1780). H1, C-VER y H2 terminaron bien.
2. **TC024-b** repitió H3 (los cinco candados) con `h3_b.py` y H4 con `pagina_b.mjs` (una línea cambiada en cada uno). H3 salió completo. En H4, los casos R de 110 a 150 bits salieron «falso» por otro error del arnés: `correr()` pasaba la raíz por `JSON.parse` y la redondeaba a 53 bits.
3. **TC024-c** repitió H4 con `pagina_c.mjs` (una línea más). Salió limpio.

Los scripts que ya tenían recibo no se tocaron; cada arreglo es una copia nueva. Las repeticiones están en `experiments/G2/corridas-repetidas.tsv`.

## Veredictos

| Id | Predicción registrada | Observado | Veredicto |
|---|---|---|---|
| H1 | Toda mediana de p × q < 1 ms (y < 10 µs); el reloj ve > 1 ms en un control | Máximo 3,69 µs (int de Python, p y q de 2048 bits); con 1024 bits, 1,03 µs (int) y 0,185 µs (gmpy2). Control: 20,7 ms | **PASS** (también < 10 µs) |
| H2 · tentativa | b ∈ [0,40; 0,60]; último tamaño 56 a 64 bits | b = **0,499** (R² = 0,9994); último 60 bits (24,0 s); tope de 60 s en 64 bits, 3 de 3 | **PASS** |
| H2 · ρ | b ∈ [0,20; 0,33]; último 100 a 124 bits | b = **0,248** (R² = 0,989); pasos: 0,245; último 108 bits (44,9 s); tope de 120 s en 112 bits, 1 de 3 | **PASS** |
| H2 · FLINT | c ∈ [0,6; 1,4]; último 230 a 290 bits | c = **0,843** (R² = 0,992, desde 128 bits); último 250 bits (141 s); tope de 300 s en 260 bits, 1 de 3 | **PASS** |
| H2 · orden | Desde 56 bits: FLINT < ρ < tentativa | 0 violaciones | **PASS** |
| H2 · extrapolación | A 2048 bits los tres > edad del universo; a 1024, > 10⁶ años | Sí en las 6 (ver abajo) | **PASS** (es extrapolación) |
| H3 | 24 celdas de ataque y 5 de G1 con predicción; FLINT en M4 sin predicción | 29 de 29 como se predijo; el control no se abrió con ninguno; FLINT abrió M4 en 39,9 s | **PASS** |
| H4 | Lo que permite la interfaz no falla; fuera de ella, los fallos marcados | 55 de 55 casos con predicción como se predijo; 2 sin predicción (raíz de 150 bits: ok en 0,65 s; de 160 bits: cuelga) | **PASS** |
| C-CORRECCIÓN | 0 factorizaciones sin verificar; los primos generados pasan FLINT | 267 factorizaciones verificadas, 0 discrepancias; los 10 primos de H3, probados con FLINT | **PASS** |
| C-VER | Acepta el factor bueno y rechaza 5 falsos | 6 de 6 | **PASS** |

## H1 · Multiplicar (`evidence/TC024/h1.json`)

Mediana por multiplicación, 15 medidas de 100 000 a 10 000 000 multiplicaciones cada una:

| p y q de | n de | int de Python | gmpy2 |
|---|---|---|---|
| 16 bits | 32 | 21,9 ns | 28,0 ns |
| 64 bits | 128 | 39,1 ns | 30,3 ns |
| 256 bits | 512 | 113 ns | 42,1 ns |
| 512 bits | 1024 | 291 ns | 72,1 ns |
| 1024 bits | 2048 | **1,03 µs** | 0,185 µs |
| 2048 bits | 4096 | 3,69 µs | 0,573 µs |

## H2 · Des-multiplicar (`evidence/TC024/medianas.tsv`, datos crudos en `h2_<método>.tsv`)

Mediana de 3 semiprimos balanceados por tamaño (tiempo de pared; el de CPU está en la tabla y se parece). Extracto:

| n (bits) | Tentativa | ρ (Brent) | FLINT |
|---|---|---|---|
| 20 | 45 µs | 123 µs | 102 µs |
| 32 | 1,15 ms | 195 µs | 103 µs |
| 40 | 21,9 ms | 340 µs | 163 µs |
| 48 | 360 ms | 1,35 ms | 213 µs |
| 56 | 5,82 s | 4,44 ms | 289 µs |
| 60 | **24,0 s** | 10,7 ms | 649 µs |
| 64 | tope 60 s (3 de 3) | 9,46 ms | 1,45 ms |
| 80 | | 330 ms | 7,94 ms |
| 96 | | 5,04 s | 7,64 ms |
| 108 | | **44,9 s** | 13,8 ms |
| 112 | | tope 120 s (1 de 3) | 18,1 ms |
| 128 | | | 50,6 ms |
| 160 | | | 735 ms |
| 200 | | | 5,55 s |
| 240 | | | 73,2 s |
| 250 | | | **141 s** |
| 260 | | | tope 300 s (1 de 3) |

La gráfica está en [`evidence/TC024/video/tc024-tiempos.svg`](../../evidence/TC024/video/tc024-tiempos.svg) (modo claro y oscuro).

![Tiempo contra bits](../../evidence/TC024/video/tc024-tiempos.svg)

### Extrapolaciones (`evidence/TC024/ajustes.json`): **EXTRAPOLACIÓN, no medición**

| Método | Modelo ajustado | 1024 bits | 2048 bits | 2048 bits ÷ edad del universo |
|---|---|---|---|---|
| Tentativa | log₂ t = −25,39 + 0,499·bits | ~10¹³⁹ años | ~10²⁹³ años | ~10²⁸³ |
| ρ | log₂ t = −21,59 + 0,248·bits | ~10⁶² años | ~10¹³⁹ años | ~10¹²⁹ |
| FLINT (criba cuadrática) | ln t = −20,19 + 0,843·√(ln n·ln ln n) | ~5·10⁸ años (menos que la edad del universo) | ~10²¹ años | ~10¹¹ |
| GNFS, **referencia no medida** | 2700 años-núcleo (RSA-250) × e^(L(k) − L(829)) | ~5,4·10⁵ años-núcleo | ~6,3·10¹⁴ años-núcleo | ~4,6·10⁴ en un núcleo |

Supuestos, escritos antes de correr: la misma máquina y un núcleo; la curva medida sigue igual fuera del rango (de 60, 108 y 250 bits hasta 2048); sin límite de memoria; en tentativa y ρ se ignora que la aritmética de números grandes cuesta más (eso baja la cifra). La criba cuadrática no es el mejor método a esos tamaños: con GNFS y un millón de núcleos, la referencia da ~6,3·10⁸ años para 2048 bits, **menos que la edad del universo**. Por eso la frase «más que la edad del universo» vale solo para nuestros métodos en un núcleo. El ancla RSA-250 es de Wikipedia («RSA numbers»); la fuente primaria no se pudo abrir. La edad del universo, 1,38·10¹⁰ años (Planck 2018, según Wikipedia).

## H3 · Candados mal hechos de 2048 bits (`evidence/TC024-b/h3.json`)

| Candado | G1 | Fermat (2²⁰) | p − 1 (B = 2²⁰) | Tentativa (2²⁴) | ρ (60 s) | FLINT (120 s) |
|---|---|---|---|---|---|---|
| CONTROL | pasa | no (0,42 s) | no (3,8 s) | no (4,8 s) | tope | tope |
| M1 · p = q | rechaza | **abre en 128 µs** (1 iteración) | no | no | tope | **abre en 2,32 s** |
| M2 · \|p − q\| ≈ 2⁵⁰⁰ | rechaza | **abre en 197 µs** (1 iteración) | no | no | tope | tope |
| M3 · p − 1 liso (p de 1013 bits, 70 factores ≤ 64 007) | pasa | no | **abre en 4,43 s** | no | tope | tope |
| M4 · p de 20 bits | pasa (**punto ciego de G1**) | no | **abre en 3,33 s** | **abre en 189 ms** | **abre en 3,34 ms** (1022 pasos) | **abre en 39,9 s** (sin predicción) |

En la corrida caída TC024, los mismos ataques sobre CONTROL a M3 dieron lo mismo (abre o no abre) con tiempos parecidos (Fermat en M1: 0,4 ms; FLINT en M1: 2,7 s; p − 1 en M3: 3,8 s); la tentativa abrió M4 en 0,19 s antes de la caída. Los tiempos de p − 1 y tentativa en M2 y M3 de TC024-b (11 a 14 s, contra 4 a 5 s en TC024) muestran el ruido de la máquina compartida.

## H4 · El candado de la página (`evidence/TC024-c/h4.json`)

`site/candados.html` no se editó: SHA-256 `b4bfcc8d…7b27`. Se corrió en Node con un DOM falso y una sola línea agregada que expone las funciones internas (detalle en el registro previo).

**Lo que la interfaz deja hacer no falla:** los 441 pares de los `<select>` (420 ida y vuelta bien con las 26 letras; los 21 con p = q dan «Elige dos primos distintos»), mensajes vacíos, con eñes, de 100 000 letras, con HTML (no se inyecta nada en la tabla) y con ligaduras, y el espía con sus dos candados («cerca» se abre en 1 paso; «lejos» no, en 100 000).

**Fallos latentes** (entradas que la interfaz no permite; los reporto para el agente que arregla la página):

| Función | Entrada | Qué pasa |
|---|---|---|
| `armar` + cerrar | p = 0, o «» (lo que deja un `<select>` con un valor ajeno) | **se cae**: `RangeError: Division by zero` en `potMod` |
| `armar` | p = 1 | **se cuelga**: φ = 0 y `while (mcd(e, phi) !== 1n)` no termina |
| `armar` | p = −7 | resultado falso: abre «HOLA» como «AAAA» (d ≤ 0) |
| `armar` | p = 15, q = 21 (no son primos) | resultado falso: «Hġ[A», sin aviso |
| `armar` | p = 2, q = 3 (n = 6 < 26) | resultado falso: «BC@A», sin aviso |
| `armar` | «abc», «7.5», «1e2» | **se cae**: `SyntaxError` de `BigInt` |
| `esPrimo` | 318665857834031151167461 y 3317044064679887385961981 | dice «primo» y son compuestos: las 12 bases fijas (2 a 37) no alcanzan (los mismos pseudoprimos de TC010) |
| `esPrimo` | un Number en vez de BigInt | se cae (`TypeError`) |
| `raiz` | n de 160 a 1024 bits | **se cuelga**: parte de `Math.sqrt(Number(n))` y corrige de a 1; de 140 bits ya tarda 15 ms, de 150 bits 0,65 s |
| `raiz` | n de 2048 bits | **se cae**: `Number(n)` es `Infinity` |
| `fermat` | n = 101 (primo), 0, 1 o −15 | dice «¡Abierto!» con primos falsos («1 y 101», «0 y 0», «1 y 1», «−15 y 1») |
| `fermat` | semiprimo de 256 / 2048 bits | se cuelga / se cae (por `raiz`) |

Hoy ninguno se ve desde la página: los `<select>` solo ofrecen primos de 11 a 97, y los candados del espía tienen n de ~80 bits, donde `raiz` es exacta y `esPrimo` es determinista (n < 3,18·10²³).

**Medición sin predicción (U1):** en 2 314 de las 10 920 letras cerradas (21 %), mᵉ < n, así que el número «cerrado» es mᵉ sin reducir y se abre con una raíz entera, sin la llave. Pasa con alguna letra distinta de la A en 404 de los 420 pares. Además, 52 letras distintas de la A quedan iguales al cerrarse (en 30 pares). La página ya avisa de la A; de esto no dice nada. No es un error de código: es RSA de libro con e chico y letras sueltas.

## Lo que esto toca de TC009 y TC010

- **G1 de TC009** (\|p − q\| > 2^(nlen/2 − 100)) rechazó M1 y M2, como en TC009, y dejó pasar M3 (otra vez: p − 1 liso, el punto ciego de TC009) y **M4**, el primo de 20 bits, que TC009 no había probado. G1 solo mira la distancia entre p y q; un control de tamaño de cada primo (FIPS 186-5 pide p, q ≥ √2·2^(nlen/2 − 1), sin implementar aquí ni en TC009) lo habría atrapado.
- **Pollard p − 1** con B = 2²⁰ (G2 de TC009) abrió M3 en 4,4 s, como TC009 abrió su M5 en ≈ 2,2 s; también abrió M4, porque p − 1 < 2²⁰ es trivialmente 2²⁰-liso.
- **Miller–Rabin de TC010:** `esPrimo` de la página es el mutante MB de TC010 («12 primeras bases»), y lo matan los mismos pseudoprimos.

## Presupuesto en guerra

Pruebas de humo ≈ 6 min. Corridas con recibo: TC024 1786 s, TC024-b 871 s y TC024-c 90 s de pared, ≈ 46 min en total. Suma de los tiempos de cada intento (≈ CPU): tentativa 4,6 min, ρ 7,8 min, FLINT 28,1 min, H3 ≈ 10,7 min (TC024) y ≈ 12,8 min (TC024-b), H1 y H4 ≈ 3 min: ≈ 67 min. Grabación del video en Chromium de Windows: unos 10 min (no quedó medida; la salida se perdió al cortarse el ssh). Total ≈ 85 min de cómputo, dentro de las 2 horas. RAM: el pico de RSS sumado de los procesos de TC024 fue 302 MB; FLINT en M4 llegó a 108 MB.

## Video

[`evidence/TC024/video/candados.html`](../../evidence/TC024/video/candados.html) (54 s, offline, armado por `video.py` desde `video_plantilla.html`; cada cifra lleva en un comentario el archivo del que sale), grabado cuadro por cuadro en guerra (`grabar.py`, Playwright 1.62.0 y Chromium 151 de Windows, reusados) y armado en la MacBook con ffmpeg: `tc024-candados.mp4` (1,4 MB) y `tc024-candados.gif` (1,1 MB). Detalle en `tc024-candados.video.json`. Escenas: multiplicar (1,03 µs), la barra de des-multiplicar creciendo hasta 260 bits, los cinco candados de 2048 bits y la extrapolación, marcada como tal, con la referencia GNFS.

## Observaciones no previstas (sin interpretar)

- FLINT y ρ tienen un costo fijo de ≈ 0,1 ms: hasta 24 bits, la tentativa en Python puro les gana (45 µs en 20 bits). FLINT tiene saltos (68 bits: 5,2 ms; 72 bits: 2,3 ms; 160 bits: 0,73 s; 164 bits: 0,52 s), quizá por los cambios de algoritmo (SQUFOF hasta 76 bits, después la criba).
- La extrapolación de FLINT a 1024 bits (~5·10⁸ años) queda **debajo** de la edad del universo; solo 2048 bits la pasa.
- En M4, FLINT tardó 39,9 s: halla p rápido, pero prueba que q (2028 bits) es primo.
- ρ en M4 abrió en 1022 pasos, cerca de √(2²⁰) = 1024.

## Qué NO dice

- **Nada sobre la hipótesis de Riemann.** RSA no depende de ella y esto tampoco la toca.
- Que RSA-2048 sea seguro: la extrapolación es de nuestros métodos en un núcleo. Con GNFS y muchas máquinas la cifra baja muchísimo (ver la tabla), y nada aquí habla de computadoras cuánticas.
- Que no abrir el candado de control dentro de los topes pruebe que no se puede abrir.
- Que los generadores reales eviten M1 a M4: aquí se fabrican a propósito con un generador de pruebas.
- Que la página esté mal para el visitante: los fallos de H4 son latentes, con entradas que la interfaz no deja escribir.
- No es una reproducción independiente: gmpy2 y FLINT son herramienta y verificador a la vez, y el mismo autor escribió los ataques, el arnés y los oráculos.

## Nota del 2026-11-25 (más tarde): TC024-d, H4 contra la página corregida

Lo de arriba no cambia: se refiere a la página que probó TC024-c (`b4bfcc8d…7b27`). Esta nota agrega una corrida nueva.

- **Qué cambió:** en la rama `sitio-mejoras` (commit `2a273bc`), `site/candados.html` revisa las entradas de `armar`, `esPrimo`, `raiz` y el espía, y rechaza con un mensaje claro. `esPrimo` usa las 13 primeras bases primas (2 a 41), que son exactas debajo de A014233(13) = 3317044064679887385961981 (F1, A3), y la página no acepta nada desde ese número: «Este número es muy grande para esta página». `raiz` es exacta con enteros. Detalle en el registro previo: [prereg/TC024-d-candado-corregido.md](../../prereg/TC024-d-candado-corregido.md) (commit `2a273bc`, con la página y el arnés).
- **Cómo:** `experiments/TC024/pagina_d.mjs`, una copia nueva del arnés (los scripts con recibo no se tocaron), con el mismo DOM falso y el mismo oráculo. Recibo: `evidence/TC024-d/TC024-d.run.json`, en guerra (Node v22.23.5), sobre un clon limpio pasado con `git bundle`; 6,9 s, código 0. Antes hubo dos corridas de humo, declaradas en el registro: la primera falló S2 por un error del arnés (no contaba los 16 pares sin letras «flojas»).
- **Resultado (`evidence/TC024-d/h4.json`): PASS.** 69 de 69 casos con predicción como se predijo, 1 sin predicción; ningún caso «cuelga», «excepción» ni «falso».

| Lo que en TC024-c fallaba | En TC024-d |
|---|---|
| `armar` con p = 0, «», «abc», «7.5», «1e2»: se caía | rechaza con aviso («p está vacío: elige un número», «p = «abc» no es un número entero», …) |
| `armar` con p = 1: se colgaba | rechaza con aviso («es muy chico: elige un primo desde 11») |
| `armar` con 15 y 21, 2 y 3, −7: resultado falso sin aviso | rechaza con aviso («p = 15 no es primo: 15 = 3 × 5.») |
| `esPrimo` de 318665857834031151167461: «primo» | dice compuesto, como FLINT |
| `esPrimo` de 3317044064679887385961981, de 2¹²⁷ − 1 y de números de 1024 y 2048 bits | «muy grande para esta página» (no dice «primo» ni «compuesto») |
| `raiz` de 160 a 1024 bits: se colgaba; de 2048: se caía | exacta hasta el límite (también en 2 004 cuadrados k², k² ± 1); desde 100 bits, «muy grande» |
| El espía con n = 101, 0, 1 o −15: «¡Abierto!» con primos falsos | rechaza con aviso («n = 101 es primo: no está hecho con dos primos…») |
| El espía con 256 o 2048 bits: se colgaba o se caía | «muy grande para esta página» |

- **La interfaz sigue igual.** U1 dio los mismos números que TC024-c: 420 pares ida y vuelta bien, 21 rechazos (p = q), 2 314 de 10 920 letras con mᵉ < n, 404 pares con alguna distinta de la A, 52 letras fijas distintas de la A en 30 pares. U2: en las 1 323 corridas de U1, la página de antes y la nueva dan exactamente lo mismo en las llaves, las cuentas, el estado final y la tabla. Única diferencia, predicha: con p = q, la página de antes dejaba en pantalla las cuentas del candado anterior («n = p × q = 61 × 53») y la nueva las borra (63 de 63).
- **Lo nuevo de las letras «sin la llave» (S1 y S2):** con 61 y 53 la página muestra «La B es el 2, y 2 × 2 × 2 × 2 × 2 × 2 × 2 = 128… le sale 2: ¡la B, sin la llave!» y «letras: B, C». En los 420 pares, su lista es igual a la del oráculo: 1 894 letras distintas de la A (2 314 − 420); 404 pares con un ejemplo que se abre de verdad y 16 que dicen «ninguna letra».
- **Sin predicción (E16):** `esPrimo(3317044064679887385961979)` (el límite menos 2) dijo «no primo». Es divisible por 17 (revisado aparte con división por tentativa).
- **Qué no dice:** que la página sea un candado seguro (sigue siendo RSA de juguete con letras sueltas, y ahora lo explica); que 13 bases alcancen arriba del límite (no alcanzan, por eso el tope); nada sobre la hipótesis de Riemann. El mismo asistente corrigió la página y escribió el arnés: no es una prueba independiente.

> **Nota del 2026-11-25 (TC025):** el guardián de candados G3 de [TC025](../TC025/RESULTADOS.md) rechaza M1, M2, M3 y M4 con los mismos candados (regenerados idénticos a `evidence/TC024-b/h3.json`) y acepta el de control; M3 y M4, que G1 dejaba pasar, los atrapan el control de tamaño de FIPS 186-5 (G3a) y el de lisura de p − 1 (G3b).
