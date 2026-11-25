# Trazabilidad

Archivo **generado** por `tools/trazabilidad.py` desde `trazabilidad/registro.json` y el repo. No se edita a mano: se regenera con `python tools/trazabilidad.py`.

Este proyecto no demuestra la hipótesis de Riemann ni afirma nada sobre su verdad. Lo que se traza aquí es qué pruebas de calidad cubren qué requisito y qué evidencia las respalda.

Registro de trazabilidad: REQ-RH -> US -> AC -> TC -> pruebas del repo. Lo que dependa de git o de archivos lo calcula tools/trazabilidad.py; aquí solo van las relaciones y lo que decide una persona (estado_manual, veredicto). El orquestador completa estado_manual y veredicto al integrar. Fuente de las relaciones: plan-externo/v1.0/riemann_hypothesis_test_suite.md, tablas de US, TC y trazabilidad; estado del plan: plan-externo/v1.0/REVISION.md.

Cada celda sale de un archivo o de `git log`. «pendiente» = todavía no existe. Los hashes de 12 caracteres son el comienzo del SHA-256 de cada recibo `*.run.json`. «Registro previo» es el commit que agregó el archivo.

## Requisitos, historias, criterios y casos

| Requisito | Historia | Criterios de aceptación | Casos de prueba | Estado de los casos (revisión del plan) |
|---|---|---|---|---|
| **REQ-RH-001** Enunciado de la hipótesis de Riemann en Lean 4 / Mathlib | US-01 | AC-01-POS, AC-01-NEG | TC-001, TC-002 | TC-001: Con corrección; TC-002: Tal cual |
| **REQ-RH-002** Ceros certificados con aritmética de intervalos | US-02 | AC-02-POS, AC-02-NEG | TC-003, TC-004, TC-005 | TC-003: Con corrección; TC-004: Con corrección; TC-005: Tal cual |
| **REQ-RH-003** Consecuencias conocidas (von Koch, Mertens, Robin) | US-03 | AC-03-POS, AC-03-NEG | TC-006, TC-007, TC-008 | TC-006: Parte numérica tal cual; parte formal bloqueada; TC-007: Con corrección; TC-008: Bloqueado |
| **REQ-RH-004** Simulación criptográfica y huecos entre primos | US-04 | AC-04-POS, AC-04-NEG | TC-009, TC-010 | TC-009: Reformulado; TC-010: Con corrección |
| **REQ-RH-005** Reproducibilidad, trazabilidad e inyección de fallos | US-05 | AC-05-POS, AC-05-NEG | TC-011, TC-012 | TC-011: Con corrección; TC-012: Con corrección |

## Casos y pruebas del repo

| Caso | Defectos del plan | Pruebas | Estado |
|---|---|---|---|
| **TC-001** RiemannHypothesis compila; auditoría de axiomas | DEF-01 | TC001 | TC001: pendiente |
| **TC-002** Ceros triviales, ζ(0), polo en 1, sin ceros en Re s ≥ 1 | - | TC002 | TC002: pendiente |
| **TC-003** Primer millón de ceros contra tablas y motor independiente | DEF-03, DEF-08, DEF-09 | TC003, TC003B | TC003: pendiente; TC003B: pendiente |
| **TC-004** Par de Lehmer 6709-6710 y malla gruesa | DEF-05 | TC004 | TC004: pendiente |
| **TC-005** Validador de certificados; cero falso 0,500001 + 14,134725i | - | TC005 | TC005: pendiente |
| **TC-006** π(x) exacto contra li(x) y la cota de Schoenfeld (parte formal bloqueada) | DEF-02 | TC006 | TC006: con resultados |
| **TC-007** Desigualdad de Robin hasta una cota; σ(5040) = 19344 | DEF-02, DEF-11 | TC007 | TC007: con resultados |
| **TC-008** Tabla de \|π(x) − li(x)\|/x^0,49 como dato (bloqueado) | DEF-12 | TC008 | TC008: bloqueado (formal); datos publicados |
| **TC-009** Densidad real de primos de 1024 y 2048 bits; monitor mutado | DEF-06, DEF-07, DEF-10 | TC009 | TC009: con resultados |
| **TC-010** Menor testigo de Miller-Rabin; pseudoprimos fuertes | DEF-14 | TC010 | TC010: con resultados |
| **TC-011** Integridad: manifiesto y raíz de Merkle (datos) y mutantes de Lean | DEF-15 | TC011-datos, TC011-lean | TC011-datos: con resultados; TC011-lean: pendiente |
| **TC-012** Misma huella en varios intérpretes, entornos y CI | DEF-13 | TC012 | TC012: con resultados |

## Detalle por prueba

| Prueba | Registro previo (commit) | Script | Evidencia (recibos) | RESULTADOS.md | Estado | Veredicto |
|---|---|---|---|---|---|---|
| **TC001** Equivalencia con RiemannHypothesis de Mathlib y mutantes del guardián | pendiente | pendiente | pendiente | pendiente | pendiente | pendiente |
| **TC002** Ceros triviales y polo | pendiente | pendiente | pendiente | pendiente | pendiente | pendiente |
| **TC003** Ceros con FLINT contra la tabla de Odlyzko | pendiente | pendiente | pendiente | pendiente | pendiente | pendiente |
| **TC003B** Motor propio en Rust, sin FLINT | pendiente | pendiente | pendiente | pendiente | pendiente | pendiente |
| **TC004** Par de Lehmer y malla | pendiente | pendiente | pendiente | pendiente | pendiente | pendiente |
| **TC005** Validador de certificados | pendiente | pendiente | pendiente | pendiente | pendiente | pendiente |
| **TC006** π(x) y la cota de Schoenfeld | `prereg/TC006-pi-contra-li.md` `e000b9e` | `experiments/TC006/.gitignore`<br>`experiments/TC006/generar_puntos.py`<br>`experiments/TC006/pi/Cargo.lock`<br>`experiments/TC006/pi/Cargo.toml`<br>`experiments/TC006/pi/src/main.rs`<br>`experiments/TC006/puntos.txt`<br>`experiments/TC006/verificar_tc006.py` | `TC006-MB1.run.json` `b65510b648a7` (exit 3)<br>`TC006-ML1.run.json` `a267ff3b11c8` (exit 3)<br>`TC006-ML2.run.json` `2e93fe367fbf` (exit 3)<br>`TC006-MS1.run.json` `a32d1549451c` (exit 3)<br>`TC006.run.json` `071f11d6be32` | `experiments/TC006/RESULTADOS.md` | con resultados | Válida. 6 de 6 hipótesis PASS: criba (hasta 10¹¹) y Lucy (hasta 10¹²) coinciden en 89 puntos; la cota de Schoenfeld se cumple en 69 puntos ≥ 2657 y en todo entero de 2657 a 10⁶; 4 de 4 controles; 4 de 4 mutantes muertos. La tabla de π(10^k) es de memoria del asistente: sin confirmar. |
| **TC007** Robin y σ(5040) | `prereg/TC007-robin-hasta-1e9.md` `7ce2e98` | `experiments/TC007/.gitignore`<br>`experiments/TC007/robin/Cargo.lock`<br>`experiments/TC007/robin/Cargo.toml`<br>`experiments/TC007/robin/src/main.rs`<br>`experiments/TC007/verificar_tc007.py` | `TC007-C1.run.json` `4767452dc9f1`<br>`TC007-M1.run.json` `f1fe3dabced4` (exit 3)<br>`TC007-M2.run.json` `781db0f7b2b2` (exit 3)<br>`TC007-M3.run.json` `ecb726b4dce0` (exit 3)<br>`TC007-M4.run.json` `ce4e1e36f7a8` (exit 3)<br>`TC007.run.json` `f51bf0ad014c` | `experiments/TC007/RESULTADOS.md` | con resultados | Válida. 0 violaciones de Robin en [5041, 10⁹]; máximo de σ(n)/(n·ln ln n) = 1,7558143389 en n = 10080 (visto antes en una prueba de humo, declarado); sympy coincide en 110 000 valores; 2 de 2 controles; 4 de 4 mutantes muertos. |
| **TC008** Cocientes con x^0,49 (dato) | `prereg/TC008-tabla-x049.md` `b1c04ab` | `experiments/TC008/.gitignore`<br>`experiments/TC008/tabla.py` | `TC008-M1.run.json` `9ae66758561f` (exit 3)<br>`TC008.run.json` `de1fc965c50b` | `experiments/TC008/RESULTADOS.md` | bloqueado (formal); datos publicados | Bloqueado en lo formal (DEF-12). Solo una tabla de \|π − li\|/x^0,49 en 92 puntos, sin hipótesis; su control coincide con mpmath y su mutante murió. |
| **TC009** Densidad de primos y monitor | `prereg/TC009-d2-modelo-sin-rejilla-chica.md` `0e96c55` | `experiments/TC009/.gitignore`<br>`experiments/TC009/tc009.py` | `TC009-a.run.json` `10be05267a22`<br>`TC009-b.run.json` `c9b26946ec09`<br>`TC009-c.run.json` `7df0c8ad6fee`<br>`TC009-d.run.json` `95cc50f13109`<br>`TC009-d2.run.json` `e13fb01dafa7` | `experiments/TC009/RESULTADOS.md` | con resultados | Válida, con una parte repetida. (a) Densidad real: 1024 bits, 317 primos contra 281,9 esperados (z = +2,09); 2048 bits, 74 contra 70,5 (z = +0,42): dentro de 3σ. (b) M1 y M3 KILLED; con candidatos cribados, el monitor ingenuo da falsa alarma (z = +38,5) y el ajustado no. (c) M4 (p y q cercanos) KILLED; Fermat los recupera en 1 iteración. M5 (p−1 liso) SURVIVED: punto ciego del guardián, por diseño. (d) MODELO: el control C-d2 falló en TC009-d y M6 quedó inválido; se repitió como TC009-d2 con la rejilla desde 10⁴, declarada: el control responde y M6b (β = 0,75) KILLED. Fuentes (FIPS 186-5, Schoenfeld) sin confirmar. |
| **TC010** Testigos de Miller-Rabin | `prereg/TC010-miller-rabin-y-cota-de-bach.md` `8509223` | `experiments/TC010/.gitignore`<br>`experiments/TC010/rust/Cargo.lock`<br>`experiments/TC010/rust/Cargo.toml`<br>`experiments/TC010/rust/src/main.rs`<br>`experiments/TC010/tc010.py` | `TC010-a.run.json` `5cb7cf10d33a`<br>`TC010-a7.run.json` `1ec5f0415c6d`<br>`TC010-b.run.json` `69167f961c29`<br>`TC010-c.run.json` `02049a85ecdd` | `experiments/TC010/RESULTADOS.md` | con resultados | Válida. Cota de Bach comprobada en los 1 944 203 427 impares compuestos menores que 2³²: 0 violaciones; menor testigo máximo 11, en 3 215 031 751. Python y Rust coinciden hasta 10⁷. 5 pseudoprimos fuertes verificados por cálculo (OEIS sin confirmar). 6 de 6 mutantes fatales KILLED; 3 SURVIVED, clasificados como punto ciego del conjunto de prueba. |
| **TC011-lean** Mutantes de Lean (axioma falso, sorry, .olean) | pendiente | pendiente | pendiente | pendiente | pendiente | pendiente |
| **TC011-datos** Manifiesto y raíz de Merkle; 11 mutantes | `prereg/TC011-datos-integridad.md` `1cd075b` | `experiments/TC011-datos/mutantes.py` | `TC011-datos.run.json` `7726d52c5d79` | `experiments/TC011-datos/RESULTADOS.md` | con resultados | Válida. Línea base PASS, 4 de 4 controles responden, 10 de 10 mutantes con cambio real muertos, M6 sin falsa alarma; predicción de guardianes de M7 incompleta. |
| **TC012** Misma huella entre intérpretes y entornos | `prereg/TC012-reproducibilidad.md` `ba7cc8d` | `experiments/TC012/reproducir.py` | `TC012.run.json` `8a39a68c5e88` | `experiments/TC012/RESULTADOS.md` | con resultados | Válida. H1 y H2 REPRODUCIBLE (3.13, 3.12, 3.9 y 9 entornos, huella F6D7-A505-EE09 en el commit e83723a); H3 (GitHub Actions) PENDIENTE; 4 de 5 mutantes muertos, M5 sobrevive como punto ciego (solo Linux); la predicción de M3 con semilla fija falló. |
| **R0** Revisión de las cifras del plan externo | `prereg/R0-revision-plan-externo.md` `1873f7f` | `experiments/R0/verificar_afirmaciones.py` | `R0.run.json` `fecef5607a95` (con cambios sin commit) | `experiments/R0/RESULTADOS.md` | con resultados | Válida. 3 de 4 cifras del plan están mal o mal planteadas; 17 defectos (plan-externo/v1.0/REVISION.md). |

## Pruebas previas (antes del plan externo)

| Prueba | Relación con el plan | Registro previo (commit) | Script | Evidencia (recibos) | RESULTADOS.md | Veredicto |
|---|---|---|---|---|---|---|
| **A** 100 000 ceros de Odlyzko contra FLINT | TC-003 (parcial) | `prereg/A-odlyzko-zeros1.md` `8a3a1ff` | `experiments/A/comparar.py` | carpeta sin recibos | `experiments/A/RESULTADOS.md` | Coinciden a ≤ 3·10⁻⁹; los 3 controles fallaron como debían (README, estado 25-nov). |
| **B** Error de la tabla, coma flotante | apoya TC-003 | `prereg/B-error-de-la-tabla.md` `8a3a1ff` | `experiments/B/flint_ceros.py`<br>`experiments/B/medir.py` | `C1-perfecta.run.json` `031825c58a3f` (con cambios sin commit)<br>`flint.run.json` `c69eb3f08793`<br>`real.run.json` `9a2020306f21` (con cambios sin commit) | `experiments/B/RESULTADOS.md` | Inválida: falló su control, error de diseño nuestro (README). |
| **B2** Error de la tabla, decimales exactos | apoya TC-003 | `prereg/B2-error-de-la-tabla-decimal.md` `8a3a1ff` | `experiments/B2/flint_ceros.py`<br>`experiments/B2/medir.py` | `C1-perfecta.run.json` `74b424f35a76` (con cambios sin commit)<br>`flint.run.json` `9364a6a11068`<br>`real.run.json` `3a9e993568fe` (con cambios sin commit) | `experiments/B2/RESULTADOS.md` | Válida: sin sesgo; en el 23 % de los ceros el error supera al redondeo (README). |
| **C** Mutar el contador de ceros | parecido a TC-005 | `prereg/C-mutar-el-contador.md` `8a3a1ff` | `experiments/C/contador.py` | `M1.run.json` `1700cd85fc05` (con cambios sin commit)<br>`M2.run.json` `5e2702fb1cc6` (con cambios sin commit) (exit 1)<br>`M3.run.json` `4d0292068640` (con cambios sin commit) (exit 1)<br>`M4.run.json` `18cedbbe5ae1` (con cambios sin commit) (exit 1)<br>`M5.run.json` `3b8d4429f1cc` (con cambios sin commit) (exit 1)<br>`ninguno.run.json` `f6ef99d12cf8` (con cambios sin commit) | `experiments/C/RESULTADOS.md` | 4 de 5 mutantes muertos; el sobreviviente es equivalente, como se predijo (README). |

## Huecos

- TC001: sin registro previo.
- TC002: sin registro previo.
- TC003: sin registro previo.
- TC003B: sin registro previo.
- TC004: sin registro previo.
- TC005: sin registro previo.
- TC011-lean: sin registro previo.
- R0: algún recibo se corrió con cambios sin commit.
