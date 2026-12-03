# TC009 · Resultados

> **Nota del 2026-11-25 (F1):** las cifras y fuentes de memoria de esta prueba se confirmaron después en la fuente original, salvo las que siguen anotadas como pendientes. Ver [F1](../F1/RESULTADOS.md).

Registros previos: [prereg/TC009-densidad-primos-y-monitores.md](../../prereg/TC009-densidad-primos-y-monitores.md), commit `4a82802` (antes de escribir el script), y [prereg/TC009-d2-modelo-sin-rejilla-chica.md](../../prereg/TC009-d2-modelo-sin-rejilla-chica.md), commit `0e96c55` (después de ver `TC009-d`, antes de escribir d2).
Ejecutada el 2026-11-25 en un contenedor Linux x86_64 (4 vCPU compartidos, `nice -n 10`), Python 3.13.18 (`-I`), gmpy2 2.2.1, python-flint 0.9.0 (FLINT 3.6.0), numpy 2.5.5, sympy 1.14.0. Corrió un asistente de IA (Claude) a pedido de Cristian Guerra. Cada corrida pasó por `tools/evidencia.py` con el árbol limpio (`cambios_sin_commit` = false en las cinco); evidencia en `evidence/TC009/` (`<id>.run.json`, `.out`, `.err`, `.json`).

**Rótulo:** la parte (d) es un **MODELO**; los primos reales no cambian. La seguridad de RSA no depende de RH. El proyecto no afirma nada sobre la verdad de la hipótesis de Riemann.

## Declaraciones

- **Pruebas de humo no registradas:** tiempos de BPSW de 1024 bits (0,34 ms por candidato, 3000 candidatos) y de 2048 bits (2,0 ms, 1000 candidatos) y de `fmpz.is_probable_prime`, con una semilla ajena (`smoke`). Solo sirvieron para fijar N. No se miró ningún conteo.
- **Desviación (versión):** mpmath instalado es 1.3.0, no 1.4.1 como decía el encargo; no se usó en ningún cálculo.
- **Fuentes sin confirmar en esta sesión:** FIPS 186-5 apéndice A.1.3 (la condición |p − q| > 2^(nlen/2 − 100)), Schoenfeld 1976 (cota |ψ − x| < √x ln²x/(8π), x ≥ 73,2), Pollard 1974 y Cramér: oeis.org, nvlpubs.nist.gov, csrc.nist.gov, arxiv.org y ams.org dan HTTP 403 del proxy. Se citan por URL en el registro previo.
- **Parte (d) del primer registro, INVÁLIDA para M6:** el control C-d2 no respondió (ver abajo). Se repitió como TC009-d2 con un registro nuevo que declara lo visto. H5, H6 y H7 de `TC009-d` no dependen de ese control y quedan.
- **No implementado de FIPS:** solo se mide |p − q|; no se aplican p, q ≥ √2·2^(nlen/2 − 1) ni mcd(p − 1, e) = 1.
- **Errata de forma:** el registro d2 dice «a estos alturas» (debería ser «a estas alturas»); no se edita porque está commiteado.

## (a) Densidad real, hipótesis

Fuente de cada cifra: `evidence/TC009/TC009-a.json` (recibo `TC009-a.run.json`, 165 s). Generador SHAKE-256 en contador; 1024 bits: semilla `TC009/a/1024/v1`, N = 100 000; 2048 bits: `TC009/a/2048/v1`, N = 50 000.

| Hipótesis | Predicción registrada | Observado | Veredicto |
|---|---|---|---|
| H1 · 1024 bits | \|z\| < 3 (E ≈ 282, σ ≈ 17) | K = 317; E = 281,90; σ = 16,77; z = +2,09 (densidad 0,317 % frente a 0,282 %) | ✓ se cumple (a 2,1σ: una sola muestra, sin repetir) |
| H2 · 2048 bits | \|z\| < 3 (E ≈ 70, σ ≈ 8,4) | K = 74; E = 70,46; σ = 8,39; z = +0,42 | ✓ se cumple |
| H3 · BPSW = FLINT y MR de 25 rondas | 0 discrepancias, 0 fallos | 0 y 0 en los 150 000 candidatos | ✓ se cumple |
| H4 · sin duplicados | 0 | 0 en ambos | ✓ se cumple |

## (b) Monitor `CRYPTO_PRIME_BIAS_ALERT` y mutantes de generador

Fuente: `evidence/TC009/TC009-b.json` (26 s). N = 20 000 candidatos de 1024 bits, semilla `TC009/b/base/v1`. Umbral fijo |z| > 3; detector: algún duplicado.

| | Predicción | Observado | Veredicto |
|---|---|---|---|
| C-b1 · línea base, B = 1 | sin alerta | K = 70; E = 56,4; z = +1,82; 0 duplicados | ✓ PASS |
| M1 · múltiplos de 3 | K = 0, z ≈ −7,5, alerta | K = 0; z = −7,52; alerta | ✓ **KILLED** por el monitor z (C-b2: monitor despierto) |
| M2 · cribado a B = 1000, monitor ingenuo (B = 1) | alerta (falsa alarma) | K = 345; E = 56,4; z = +38,49; alerta | ✓ **falsa alarma**, como se predijo: no es un fallo del generador |
| M2 · monitor ajustado (B = 1000) | sin alerta | E = 348,2; z = −0,17; sin alerta | ✓ OK |
| M2 · ajuste B = 1000 sobre la línea base sin cribar | alerta | E = 348,2; K = 70; z = −15,04; alerta | ✓ el ajuste debe coincidir con el generador |
| M3 · 500 distintos × 40 | detector de duplicados alerta; z sin predicción firme | 19 500 duplicados: alerta. z: K = 200; z = +19,15; alerta | ✓ **KILLED** por el detector (el z alertó también; no era garantizado) |

F(1000) = E/56,4 = 348,2/56,4 ≈ 6,17 (el registro decía ≈ 6,1 por Mertens).

## (c) Claves débiles

Fuente: `evidence/TC009/TC009-c.json` (65 s). Pool: 317 primos de 1024 bits de (a) (`primos_1024.txt`), 158 claves aleatorias de nlen = 2048. Guardián G1: |p − q| > 2⁹²⁴. Fermat: presupuesto 2²⁰ iteraciones. Pollard p − 1, etapa 1: B = 2²⁰, base 2.

| Control | Predicción | Observado | Veredicto |
|---|---|---|---|
| C-c1 · claves aleatorias pasan G1 | 141 de 141 (el registro esperaba ≈ 141; salieron 158 porque había 317 primos) | 158 de 158; menor log₂\|p − q\| = 1011,84 | ✓ |
| C-c2 · Fermat | 10007·10009 en 1 iteración; 1009·99991 con 10 iteraciones, no | (10007, 10009, iteración 1); `null` | ✓ |
| C-c3 · Pollard | 2311·1019 con B = 11 → 2311; 1019·1031 → 1 | 2311; 1 | ✓ |
| C-c4 · 20 claves aleatorias | Fermat 0 de 20; Pollard 0 de 20 | 0 de 20 y 0 de 20 (5,7 s y 45 s en total) | ✓ |

| Mutante | Predicción | Observado | Veredicto |
|---|---|---|---|
| M4 · \|p − q\| ≈ 2⁶⁴ (20 claves) | G1 rechaza; Fermat recupera en ≤ 10 iteraciones | G1 rechaza 20 de 20; Fermat recupera 20 de 20, máximo 1 iteración | ✓ **KILLED** por G1 |
| M4-frontera k = 500 | G1 rechaza; Fermat recupera | rechaza; recupera (1 iteración) | ✓ KILLED por G1 |
| k = 520 | G1 rechaza; Fermat recupera (≈ 2¹³ iteraciones) | rechaza; recupera en 9 664 iteraciones (2^13,2) | ✓ KILLED por G1 |
| k = 530, 540, 560 | G1 rechaza; Fermat **no** recupera | rechaza los tres; Fermat no recupera ninguno en 2²⁰ iteraciones (≈ 2^34, 2^53,5 y 2^94 necesarias) | ✓ KILLED por G1 (el ataque barato no los rompe: G1 es más estricto que el ataque) |
| M5 · p − 1 liso (5 claves; p de 1002 a 1015 bits; 54-55 primos ≤ 2²⁰ en p − 1) | G1 **no** lo atrapa; Pollard factoriza 5 de 5 | G1 deja pasar 5 de 5; Pollard con B = 2²⁰ factoriza 5 de 5 (g = p; ≈ 2,2 s cada una); 2 041 intentos para hallar los 5 primos p | **SURVIVED** frente a G1; **KILLED** por G2 (Pollard) |

**Clasificación de M5:** punto ciego **por diseño** de G1. G1 es una condición sobre la distancia |p − q| y solo cubre el ataque de Fermat; no mira la estructura de p − 1. Que FIPS 186-5 no exija una condición de lisura para primos probables «aleatorios» es lo que se recuerda, **sin confirmar** (no se pudo abrir el documento). Lo que sí está medido: una clave aleatoria no cae con el mismo presupuesto (C-c4) y una construida a propósito cae en ≈ 2 s. El riesgo real de M5 no es un generador sano (probabilidad despreciable de p − 1 2²⁰-liso en 1024 bits), sino un generador defectuoso o malicioso.

## (d) MODELO contrafactual con la fórmula explícita (los primos reales no cambian)

### TC009-d (primer registro)

Fuente: `evidence/TC009/TC009-d.json` (18 s). π(10⁶) = 78 498 por criba y por `sympy.primepi` (C-d1 ✓).

| Hipótesis | Predicción | Observado | Veredicto |
|---|---|---|---|
| H5 · convergencia | E_K estrictamente decreciente; E₁₀₀₀₀₀ ≤ E₁₀/10 | E₁₀ = 0,1395; E₁₀₀ = 0,0808; E₁₀₀₀ = 0,0336; E₁₀₀₀₀ = 0,01265; E₁₀₀₀₀₀ = 0,003954 (E₁₀/E₁₀₀₀₀₀ ≈ 35) | ✓ se cumple |
| H6 · ψ verdadero dentro de la envolvente (74 ≤ n < 10⁶ y x = 73,2) | 0 violaciones | 0; cociente máximo 0,918 en n = 96 (extremo derecho); en x = 73,2: 0,302 | ✓ se cumple |
| H7 · modelo sano (10²…10¹², 4000 puntos) | máx R < 1 | máx R = 0,769 en x = 100,58; 0 alertas | ✓ se cumple |
| M6 · par falso β = 0,75 | alerta; máx R ≥ 3; primer x de alerta en [10⁶, 10¹⁰] | alerta (1056 de 4000 puntos); máx R = 4,51 en x ≈ 8,3·10¹¹; **primer x de alerta = 100,0** | alerta y máx R ✓; **primer x ✗ (predicción fallida)** |
| C-d2 · par sobre la recta (β = 0,5) | máx R < 1 | **alerta en 1 punto: R = 1,0006 en x = 100,58** | ✗ **el control no respondió: M6 INVÁLIDO como registrado** |

Diagnóstico (post hoc): en x ≈ 100 la envolvente deja poca holgura (el modelo sano ya llega a R = 0,77); cualquier término extra cruza R = 1 allí. La alerta en x ≈ 100 no distingue β = 0,75 de β = 0,5.

### TC009-d2 (registro nuevo, rejilla 10⁴…10¹²; declarado como cambio post hoc)

Fuente: `evidence/TC009/TC009-d2.json` (14 s).

| | Predicción | Observado | Veredicto |
|---|---|---|---|
| H7b · modelo sano | máx R < 1 | máx R = 0,151 en x = 1,18·10⁴; 0 alertas | ✓ |
| C-d2b · par sobre la recta | máx R < 1 | máx R = 0,218; 0 alertas | ✓ el control responde |
| M6b · par falso β = 0,75 | alerta; máx R ≥ 3; primer x en [10⁷, 10¹⁰] | alerta (1306 puntos); máx R = 4,51 en x ≈ 8,3·10¹¹; primer x de alerta = 7,23·10⁷ | ✓ **KILLED** |
| β = 0,55 | sin alerta (cociente en 10¹² ≈ 0,02) | máx R = 0,227; sin alerta (cociente 0,0178) | ✓ |
| β = 0,6 | sin alerta (≈ 0,07) | máx R = 0,256; sin alerta (cociente 0,0663) | ✓ |
| β = 0,75 | alerta | alerta (ya arriba) | ✓ |
| β = 0,9 | alerta, antes que β = 0,75 | alerta desde x = 10⁴ (inicio de la rejilla); máx R = 276 | ✓ |

## Observaciones no previstas (sin interpretar)

- La densidad de 1024 bits quedó a +2,1σ (317 primos frente a 282 esperados). Pasa la regla registrada; es una sola muestra.
- Fermat es mucho más barato de lo que se suponía en el registro: 2²⁰ iteraciones por clave tardaron ≈ 0,3 s (C-c4: 5,7 s para 20 claves). El presupuesto fijado quedó en 2²⁰ y no se cambió.
- Entre el límite del ataque barato (|p − q| ≈ 2^523) y el guardián G1 (2⁹²⁴) hay ≈ 400 bits de margen en los que G1 rechaza claves que Fermat con ese presupuesto no rompe.
- M3: con 500 semillas distintas, K = 200 = 5 primos distintos × 40 copias, y el monitor z alertó (z = +19). La lotería salió «alerta»; no era garantizado (probabilidad ≈ 0,65 según el registro).
- M2 con el monitor ingenuo da z = +38,5: sin saber la cota de criba del generador, el monitor de proporción no sirve para generadores reales.
- Un solo par falso con β = 0,75 y γ′ = 14,13 no sale de la envolvente de Schoenfeld hasta x ≈ 7·10⁷; con β ≤ 0,6 no sale en toda la rejilla hasta 10¹² (cociente 0,07 como máximo).
- El factor de holgura de la envolvente sobre el ψ verdadero es mínimo cerca de x = 96 (cociente 0,918).

## Qué dice y qué no dice

- **Dice:** (1) la densidad de primos de 1024 y 2048 bits generados con SHAKE-256 coincide con la del teorema de los números primos dentro de 3σ en estas muestras; (2) un monitor de proporción z detecta un generador con sesgo grueso (múltiplos de 3, poca entropía) y da falsa alarma con generadores cribados salvo que se le diga la cota de criba; (3) la condición |p − q| > 2⁹²⁴ atrapa claves con primos cercanos (Fermat) pero no las de p − 1 liso, que Pollard p − 1 con B = 2²⁰ factoriza en ≈ 2 s; (4) en el modelo de la fórmula explícita, con 10⁵ ceros, ψ_K converge hacia ψ y un par falso con β = 0,75 sale de la envolvente de Schoenfeld a partir de x ≈ 7·10⁷.
- **No dice:** nada sobre la verdad de la hipótesis de Riemann. La parte (d) es un modelo: los primos reales no cambian y no hay nada que inyectar en ellos. La seguridad de RSA no depende de RH. No dice que las claves reales estén bien generadas: el generador de pruebas (SHAKE-256 con semilla fija) no es un generador de claves. G1 y G2 son guardianes mínimos, no una validación FIPS. No es reproducción independiente: gmpy2 y FLINT son herramienta y guardián a la vez, y la envolvente y FIPS 186-5 están sin confirmar en esta sesión.

> **Nota del 2026-11-25 (TC025):** el punto ciego de G1 con p − 1 liso (M5) lo cubre G3b del guardián de candados G3 de [TC025](../TC025/RESULTADOS.md), con una cota B = 2²⁰ que va más allá de FIPS 186-5; G3 también aplica √2·2^(nlen/2 − 1) ≤ p, q y mcd(p − 1, e) = 1, que aquí no se implementaron.
