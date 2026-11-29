# TC010 · Miller–Rabin, el menor testigo y la cota de Bach

Registrado el 2026-11-25, antes de escribir el script y de calcular lo registrado aquí. Es TC-010 del plan externo con la corrección de DEF-14 de [REVISION.md](../plan-externo/v1.0/REVISION.md): no se «inyecta una violación de GRH» (en los enteros no se puede); se mutan el conjunto de testigos y el algoritmo. Lo hace un asistente de IA (Claude) a pedido de Cristian Guerra.

**Regla de oro.** Nada de esto demuestra ni afirma nada sobre la hipótesis de Riemann (RH) ni sobre la hipótesis de Riemann generalizada (GRH). La cota de Bach es un teorema **condicional a GRH**; aquí solo se comprueba un rango finito de enteros.

## Entradas fijadas

- Rust: rustc 1.97.0 y cargo 1.97.0 (Linux x86_64), solo biblioteca estándar, perfil `release` (`opt-level = 3`), 2 hilos, `nice -n 10`. Código en `experiments/TC010/rust/`.
- Python 3.13.18 con `/home/user/venv-rh/bin/python -I`; gmpy2 2.2.1 (`is_strong_prp`, `powmod`), python-flint 0.9.0 (FLINT 3.6.0: `fmpz.is_prime` riguroso, `fmpz.factor`), numpy 2.5.5, sympy 1.14.0.
- **Rango del barrido exhaustivo:** todo n impar con 3 ≤ n < 2³² = 4 294 967 296 (en `u64` los productos de dos residuos < 2³² no desbordan). Fijado tras una prueba de humo NO registrada: el mismo programa recorre 10⁸ en ≈ 3,3 s con 2 hilos, así que 2³² cuesta del orden de 2,5 minutos.
- **Rango de la verificación cruzada en Python:** n impar con 3 ≤ n < 10⁷.
- Pseudoprimos fuertes conocidos (valores **de memoria del orquestador**, no confirmados; la prueba verifica la propiedad, no el origen): 2047; 3215031751; 3825123056546413051; 318665857834031151167461; 3317044064679887385961981. Fuente citable: OEIS A014233 (menor pseudoprimo fuerte a las primeras bases primas) https://oeis.org/A014233; Wikipedia «Miller–Rabin primality test». **Sin confirmar en esta sesión**: oeis.org, wikipedia y ams.org dan HTTP 403 del proxy del contenedor.
- Cota de Bach: E. Bach, «Explicit bounds for primality testing and related problems», Math. Comp. 55 (1990), 355–380, https://www.ams.org/journals/mcom/1990-55-191/S0025-5718-1990-1023756-8: bajo GRH, todo compuesto impar n tiene un testigo fuerte a ≤ 2 ln² n. **Sin confirmar** el texto exacto (la forma «2 ln² n» viene de REVISION.md, DEF-14).

## Definiciones

- **Testigo fuerte** de n impar compuesto: base a, 2 ≤ a ≤ n − 1, tal que n − 1 = 2^s·d (d impar), a^d ≢ 1 y a^(d·2^r) ≢ −1 (mod n) para todo 0 ≤ r < s. Se dice que n es *pseudoprimo fuerte* a la base a si a no es testigo.
- **Menor testigo** w(n) = mínimo a ≥ 2 que es testigo. Para n impar compuesto siempre existe.
- Los impares compuestos del barrido se determinan con una criba de Eratóstenes segmentada con primos hasta ⌊√límite⌋ + 2 (no con Miller–Rabin).

## Hipótesis

- **H1 (Bach, rango finito).** Para todo impar compuesto n < 2³²: w(n) ≤ 2 ln² n (ln en coma flotante de 64 bits; el cociente w/(2 ln² n) queda lejos de 1, salvo n pequeños, así que el redondeo no decide nada). **Predicción: 0 violaciones.** Se reporta el máximo de w y el primer n donde ocurre, y el máximo del cociente w(n)/(2 ln² n) y dónde.
- **H2 (máximo, de memoria; sin confirmar).** El máximo de w(n) en el rango es 11, y el primer n donde ocurre es 3215031751 (menor pseudoprimo fuerte a las bases 2, 3, 5 y 7, que cae en 11). El máximo del cociente w/(2 ln² n) es 0,207134 en n = 9 (a = 2): 2/(2 ln² 9) (cálculo a mano).
- **H3 (conteo de primos, control del criba).** El número de primos impares n con 3 ≤ n < 2³² es 203 280 220 (π(2³²) = 203 280 221, de memoria, **sin confirmar**). Para el rango 3 ≤ n < 10⁷: 664 578 (π(10⁷) = 664 579; se compara además con `sympy.primepi`).
- **H4 (verificación cruzada con otra implementación).** Para 3 ≤ n < 10⁷, una implementación independiente en Python (criba numpy, `gmpy2.is_strong_prp` base por base) y la de Rust (corrida con límite 10⁷) dan: el mismo número de primos y compuestos impares, el mismo histograma de w y la misma lista de pares (n, w) con w ≥ 3. **Predicción: 0 diferencias.**
- **H5 (pseudoprimos fuertes conocidos).** Para cada uno de los cinco números: es compuesto (`fmpz.is_prime` = False y factorización completa de FLINT cuyo producto da n), y es pseudoprimo fuerte a las k primeras bases primas, con k mínimo (de memoria, sin confirmar): 2047 (k ≥ 1), 3215031751 (k ≥ 4), 3825123056546413051 (k ≥ 9), 318665857834031151167461 (k ≥ 12), 3317044064679887385961981 (k ≥ 13). Se reporta el k máximo exacto de cada uno, el menor testigo y si w ≤ 2 ln² n. **Predicción:** se cumplen las cinco cotas k y las cinco veces w ≤ 2 ln² n. Factorizaciones predichas de memoria: 2047 = 23·89; 3215031751 = 151·751·28351; 3825123056546413051 = 149491·747451·34233211; de los otros dos no se predice la factorización.

## Controles (si no responden, esa parte es INVÁLIDA)

- **C1 (el comparador de H4 se despierta).** Una copia de la lista de Rust con un par (n, w) alterado (índice elegido con semilla 20261125 sobre la lista de n < 10⁷) debe producir exactamente 1 diferencia, en ese n.
- **C2 (el chequeo de la cota se despierta).** El mismo chequeo de H1 con la cota 0,05·ln² n (en lugar de 2·ln² n) debe dar violaciones (la primera en n = 9: w = 2 > 0,05·ln² 9 = 0,24).
- **C3 (el oráculo responde).** Sobre todo n impar con 3 ≤ n < 10⁵ el oráculo (criba) y `fmpz.is_prime` coinciden en el 100 %; sobre los cinco pseudoprimos `fmpz.is_prime` da False.
- **C4 (el criba de Rust y numpy cuentan lo mismo).** Es H3 para 10⁷ y H4.

## Mutantes de la implementación de Miller–Rabin (en Python, función propia con `pow`)

Clasificador mutado c(n) ∈ {primo, compuesto}. **Oráculo:** `fmpz.is_prime(n)` (rigoroso) para los cinco pseudoprimos, y la criba para todo n impar < 10⁵. Un mutante muere si el oráculo y c(n) difieren en algún n del conjunto de prueba. El conjunto de prueba es: todo n impar con 3 ≤ n < 10⁵ ∪ los cinco pseudoprimos.

| Mutante | Qué es | Predicción | Quién lo atrapa |
|---|---|---|---|
| REF | Miller–Rabin con todas las bases enteras 2 ≤ a ≤ ⌊2 ln² n⌋ (acotado a n − 1) | **PASS**: 0 errores en todo el conjunto | oráculo (no ataja nada) |
| MA | solo base 2 | **KILLED**; primer fallo en n = 2047 | oráculo, n impar < 10⁵ (también 2047) |
| MB | solo las 12 primeras bases primas (2…37) | **KILLED** por 318665857834031151167461 (y por 3317044064679887385961981); 0 errores en n < 10⁵ | oráculo, solo con los pseudoprimos grandes |
| MC | solo las 13 primeras bases primas (2…41) | **KILLED** por 3317044064679887385961981; 0 errores en n < 10⁵ | oráculo, solo con el pseudoprimo de 13 bases |
| MD | solo las 4 primeras bases primas (2, 3, 5, 7) | **KILLED** por 3215031751; 0 errores en n < 10⁵ | oráculo |
| ME | Fermat en base 2 (a^(n−1) ≡ 1) en lugar de la prueba fuerte | **KILLED**; primer fallo en n = 341 | oráculo, n < 10⁵ |
| MF | sin el bucle de cuadrados repetidos (solo comprueba a^d ≡ ±1) | **KILLED**; primer fallo en n = 5 (si a = 2 y n = 5: d = 1, 2 ≢ ±1) o menor n con s ≥ 2 | oráculo, n < 10⁵ (primos clasificados como compuestos) |
| MG | bases enteras 2 ≤ a ≤ ⌊ln² n⌋ (sin el factor 2 de la cota) | **SURVIVED**: ningún pseudoprimo del conjunto necesita la mitad de la cota (la cota es holgada). Se clasifica «equivalente en el conjunto de prueba»: la cota completa no se agota | ninguno |
| MH | bases enteras 2 ≤ a ≤ ⌊ln n⌋ | sin predicción firme (entre ln n y 2 ln² n hay un salto grande); se publica lo que salga | oráculo |
| MI | primeras 14 bases primas (2…43) | sin predicción firme (el pseudoprimo de 13 bases puede o no serlo de 43); se publica | oráculo |

«KILLED» = el oráculo atrapa la clasificación equivocada. «SURVIVED» = ningún elemento del conjunto de prueba distingue al mutante de REF; si sobrevive un mutante que sí debería morir, se clasifica en bug real del conjunto de prueba o punto ciego.

## Qué se hace con el resultado

- Se publica tal cual con n, w y la diferencia. La cota (2 ln² n), el rango (2³², 10⁷) y los umbrales no se cambian después de ver datos.
- Si un control no responde, esa parte es INVÁLIDA y se repite con un registro nuevo que declara lo ya visto.
- Si H1 falla (algún n con w > 2 ln² n), se publica con n y w. No refuta GRH (la cota es condicional y vale para todo n; aquí hay un rango finito): refutaría un error del programa o de la lectura de la cota; se investigaría primero el programa.
- Esta prueba solo dice cómo se comportan los testigos de Miller–Rabin en un rango de enteros y cómo atrapan los mutantes un oráculo. No dice nada sobre la verdad de RH ni de GRH. No es reproducción independiente: gmpy2 y FLINT son herramienta y guardián a la vez.

## Evidencia que se guarda

`evidence/TC010/`: para cada corrida (`TC010-a` barrido hasta 2³², `TC010-a7` barrido hasta 10⁷, `TC010-b` verificación cruzada y controles, `TC010-c` pseudoprimos y mutantes) el recibo de `tools/evidencia.py` (`.run.json`), `.out`, `.err`, el JSON de resultados y la lista `(n, w ≥ 3)` de cada barrido de Rust (≈ 10⁴ líneas, bien por debajo de 5 MB). El binario de Rust se hashea como entrada.

## Ya visto antes de registrar

- Prueba de humo del programa de Rust (no guardada) con límite 10⁸: 5 761 454 primos impares y 44 238 545 compuestos impares; histograma de w: 2 → 44 238 057, 3 → 467, 5 → 20, 7 → 1; máximo 7, primer n = 25 326 001; 0 violaciones de la cota de Bach; cociente máximo 0,207134 en n = 9. Duró 3,3 s. El código de la prueba de humo es el mismo que se commiteará después de este registro.
- La lista de valores de memoria del orquestador y mi memoria de OEIS A014233 (2047, 1373653, 25326001, 3215031751, …). Sin confirmar.
- Nada de lo registrado en H1 para 2³² ni lo de H5 ni los mutantes se ha calculado.
