# TC010 · Resultados

> **Nota del 2026-11-25 (F1):** las cifras y fuentes de memoria de esta prueba se confirmaron después en la fuente original, salvo las que siguen anotadas como pendientes. Ver [F1](../F1/RESULTADOS.md).

Registro previo: [prereg/TC010-miller-rabin-y-cota-de-bach.md](../../prereg/TC010-miller-rabin-y-cota-de-bach.md), commit `8509223`, hecho antes de escribir el programa de Rust y el script de Python.
Ejecutada el 2026-11-25 en un contenedor Linux x86_64 (4 vCPU compartidos; Rust con 2 hilos y `nice -n 10`), rustc/cargo 1.97.0 (solo biblioteca estándar), Python 3.13.18 (`-I`), gmpy2 2.2.1, python-flint 0.9.0 (FLINT 3.6.0), numpy 2.5.5, sympy 1.14.0. Corrió un asistente de IA (Claude) a pedido de Cristian Guerra. Cuatro corridas con `tools/evidencia.py`, árbol limpio (`cambios_sin_commit` = false); evidencia en `evidence/TC010/` (`TC010-a`, `-a7`, `-b`, `-c`; `sweep_2e32_ge3.tsv`, `sweep_1e7_ge3.tsv`, `TC010-b.json`, `TC010-c.json`). El binario de Rust y su fuente quedan hasheados como entradas del recibo.

La cota de Bach es condicional a GRH. Aquí solo se comprueba un rango finito de enteros. Nada de esto dice algo sobre RH ni sobre GRH.

## Declaraciones

- **Prueba de humo no registrada:** el mismo programa de Rust con límite 10⁸ (3,3 s); resultados escritos en «Ya visto» del registro (máximo 7 en 25 326 001, 0 violaciones). De ahí salió el rango 2³².
- **Sin desviaciones** de lo registrado en rango, cota o código. El código commiteado es el de la prueba de humo más el script de Python.
- **Fuentes sin confirmar en esta sesión:** OEIS A014233, Bach 1990, Wikipedia: oeis.org, ams.org y wikipedia dan HTTP 403 del proxy. Las cifras «de memoria» (11 en 3215031751; π(2³²) = 203 280 221; los cinco pseudoprimos) se comprobaron aquí por cálculo; que sean las de OEIS queda **sin confirmar**.

## Hipótesis

Fuentes: `TC010-a.out` (barrido hasta 2³², 250 s), `TC010-a7.out` (hasta 10⁷), `TC010-b.json`, `TC010-c.json`.

| Hipótesis | Predicción registrada | Observado | Veredicto |
|---|---|---|---|
| H1 · a ≤ 2 ln² n, todo impar compuesto n < 2³² | 0 violaciones | 0 violaciones en 1 944 203 427 compuestos impares; el chequeo en Python hasta 10⁷ también da 0 | ✓ se cumple |
| H2 · máximo del menor testigo | 11, primer n = 3 215 031 751 | 11 en n = 3 215 031 751 (un solo n con w = 11) | ✓ |
| H2 · máximo del cociente w/(2 ln² n) | 0,207134 en n = 9 | 0,207134 en n = 9, a = 2 | ✓ |
| H3 · primos impares < 2³² | 203 280 220 | 203 280 220 | ✓ (π(2³²) = 203 280 221 de memoria, sin confirmar) |
| H3 · primos impares < 10⁷ | 664 578 | 664 578 en Rust, en Python y con `sympy.primepi(10⁷ − 1) − 1` | ✓ |
| H4 · Python independiente = Rust hasta 10⁷ | 0 diferencias | 0 diferencias en la lista de 162 pares (n, w ≥ 3), en el histograma y en los conteos | ✓ |
| H5 · cinco pseudoprimos | compuestos; k ≥ 1, 4, 9, 12, 13; w ≤ 2 ln² n | los cinco compuestos; k = 1, 4, 11, 12, 13; w = 3, 11, 37, 14, 22; todos w ≤ 2 ln² n | ✓ |

Histograma del menor testigo en n < 2³² (`TC010-a.out`): a = 2: 1 944 201 113; a = 3: 2 210; a = 5: 98; a = 7: 5; a = 11: 1. Hasta 10⁷: a = 2: 4 335 259; a = 3: 155; a = 5: 7 (máximo 5 en n = 1 373 653). En total 2 314 impares compuestos hasta 2³² tienen w ≥ 3 (`sweep_2e32_ge3.tsv`).

H5 por número (`TC010-c.json`; el cociente es w/(2 ln² n), calculado de los valores del JSON):

| n | Factorización (FLINT) | k bases primas | Menor testigo w | 2 ln² n | w/(2 ln² n) |
|---|---|---|---|---|---|
| 2047 | 23 · 89 | 1 | 3 | 116 | 0,026 |
| 3215031751 | 151 · 751 · 28351 | 4 | 11 | 958 | 0,012 |
| 3825123056546413051 | 149491 · 747451 · 34233211 | 11 | 37 | 3 662 | 0,010 |
| 318665857834031151167461 | 399165290221 · 798330580441 | 12 | 14 | 5 858 | 0,0024 |
| 3317044064679887385961981 | 1287836182261 · 2575672364521 | 13 | 22 | 6 376 | 0,0035 |

Las factorizaciones de los tres primeros coinciden con lo predicho de memoria; las de los dos últimos no se predijeron.

## Controles

| Control | Predicción | Observado | Veredicto |
|---|---|---|---|
| C1 · lista de Rust con un par alterado | 1 diferencia, en ese n | índice 2 (n = 4033): 1 diferencia, en n = 4033 | ✓ el comparador responde |
| C2 · cota 0,05·ln² n | violaciones, la primera en n = 9 | 178 violaciones hasta 10⁷; primera en n = 9 | ✓ el chequeo responde |
| C3 · oráculo | criba = `fmpz.is_prime` en impares < 10⁵ | 0 diferencias; los cinco pseudoprimos: `is_prime` = False | ✓ |
| C4 · criba de Rust = criba de numpy | igual conteo | 664 578 en ambos (H3, H4) | ✓ |

## Mutantes de Miller–Rabin (oráculo: criba para n impar < 10⁵ y `fmpz.is_prime` para los cinco pseudoprimos)

| Mutante | Predicción | Observado | Veredicto |
|---|---|---|---|
| REF · todas las bases 2 ≤ a ≤ ⌊2 ln² n⌋ | PASS | 0 errores en n < 10⁵ y 0 en los cinco | **PASS** |
| MA · solo base 2 | KILLED; primer fallo n = 2047 | primer fallo 2047; 16 errores en n < 10⁵; falla los 4 pseudoprimos grandes | **KILLED** |
| MB · 12 primeras bases | KILLED por 318665857834031151167461; 0 errores en n < 10⁵ | 0 errores < 10⁵; falla 318665857834031151167461 y 3317044064679887385961981 | **KILLED** |
| MC · 13 primeras bases | KILLED por 3317044064679887385961981 | falla solo ese | **KILLED** |
| MD · 4 primeras bases | KILLED por 3215031751 | 0 errores < 10⁵; falla 3215031751 y los otros tres grandes | **KILLED** |
| ME · Fermat base 2 | KILLED; primer fallo n = 341 | primer fallo 341; 78 errores < 10⁵; falla 4 grandes | **KILLED** |
| MF · sin el bucle de cuadrados | KILLED; primer fallo n = 5 | primer fallo 5; 4 783 primos mal clasificados < 10⁵ | **KILLED** |
| MG · bases a ≤ ln² n | SURVIVED | 0 errores en todo el conjunto | **SURVIVED** |
| MH · bases a ≤ ln n | sin predicción firme | 0 errores | **SURVIVED** |
| MI · 14 primeras bases (hasta 43) | sin predicción firme | 0 errores | **SURVIVED** |

Puntaje: 6 de 6 mutantes que debían morir murieron; 3 sobrevivieron (uno predicho, dos sin predicción firme). Los tres sobrevivientes se clasifican como **punto ciego del conjunto de prueba, no bug de Miller–Rabin**: en este conjunto (impares < 10⁵ y cinco pseudoprimos) ningún elemento necesita una base mayor que ln n ni la base 43. La cota 2 ln² n es holgada en este conjunto (en los cinco pseudoprimos el cociente w/(2 ln² n) está entre 0,0024 y 0,026); para distinguir MH de REF haría falta un compuesto cuyo menor testigo supere ln n, y la cota de Bach no promete que no exista (solo da el tope superior bajo GRH). MC muere y MI no por el pseudoprimo de 3317…: se infiere que la base 43 es testigo para él (no se midió aparte).

## Observaciones no previstas (sin interpretar)

- 3825123056546413051 pasa las 11 primeras bases, no solo las 9 de la cifra de memoria (la predicción era una cota inferior).
- Dos menores testigos son números compuestos: 14 (para 318665857834031151167461) y 22 (para 3317044064679887385961981); los otros tres (3, 11, 37) son primos. No se predijo nada sobre si el menor testigo es primo.
- Los dos pseudoprimos más grandes son de la forma k·(2k − 1): 399165290221 · 798330580441 (798330580441 = 2·399165290221 − 1) y 1287836182261 · 2575672364521 (2575672364521 = 2·1287836182261 − 1).
- Hasta 2³² el 99,9999 % de los impares compuestos tiene menor testigo 2 (1 944 201 113 de 1 944 203 427).

## Qué dice y qué no dice

- **Dice:** en los impares compuestos menores que 2³² el menor testigo fuerte de Miller–Rabin nunca supera 11 y el cociente con 2 ln² n nunca supera 0,2071 (en n = 9); el máximo en el rango es el pseudoprimo 3215031751. Los cinco pseudoprimos fuertes conocidos son compuestos, tienen los k indicados y sus menores testigos están muy por debajo de 2 ln² n. Un oráculo trivial (criba o `fmpz.is_prime`) mata los mutantes «solo base 2», «12 bases», «13 bases», «4 bases», «Fermat» y «sin bucle».
- **No dice:** nada sobre RH ni sobre GRH. No confirma la cota de Bach (condicional a GRH, para todo n): solo la comprueba en un rango finito. No dice que 12 o 13 bases sean seguras en general (los pseudoprimos de 12 y 13 bases son contraejemplos para esos conjuntos). No es reproducción independiente: gmpy2 y FLINT son herramienta y guardián a la vez, y la implementación de Rust y la de Python las escribió el mismo autor.
