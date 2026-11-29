# TC004 · Resultados: el par de Lehmer 6709–6710 y la malla gruesa

Registro previo: [prereg/TC004-par-de-lehmer-malla-gruesa.md](../../prereg/TC004-par-de-lehmer-malla-gruesa.md), commit `2d93465`, hecho antes de escribir el escáner. Script: [escaner.py](escaner.py), commit `187c923`, SHA-256 `3d22b7526b842800…` (completo en cada recibo), hecho antes de correr.
Ejecutada el 2026-11-25 en un contenedor Linux x86_64 en la nube, Python 3.13.18, python-flint 0.9.0 (FLINT 3.6.0), 128 bits, mpmath 1.4.1 para G2. Corrió un asistente de IA (Claude) a pedido de Cristian Guerra, con `tools/evidencia.py`; recibos y salidas en `evidence/TC004/` (`TC004-principal`, `TC004-control`, `TC004-base`, `TC004-M1` … `TC004-M6`; todos con `cambios_sin_commit: false`).

La separación del par (0,0376984977261401884, R0/H1) se cita, no se repite como hipótesis. En esta prueba, los puntos medios de FLINT dan 7005,062866174920581 y 7005,100564672646721 (`TC004-principal.json`), diferencia 0,03769849772614.

## Declaraciones

- **Ya visto antes de registrar:** la lista de ceros 6690–6729 de FLINT y N(7003) = 6707, N(7008) = 6711, para escoger las ventanas. No se había evaluado Z(t).
- **Prueba de humo del escáner**, en una ventana que no es la registrada ([7100, 7103], ceros 6815–6818): pasos 0,3 y 0,07 desfase 0, el mutante M4, y G2 con y sin θ mutante. Todo respondió sin error; no se miraron las ventanas de la prueba.
- **H6 (aislamiento de las bolas) sin recibo propio:** el registro pedía bolas disjuntas con separación entre 0,0376 y 0,0378. La separación de puntos medios sí sale del recibo (0,0376985); el radio de las bolas no se guardó en la salida. R0 midió la separación con ± 6,8·10⁻²⁸. Sin confirmar en esta prueba.
- C3 se evalúa con la corrida del mutante M3 (misma comprobación de θ).

## Hipótesis

Ventana principal [7003, 7008], 5 pasos × 20 desfases = 100 configuraciones; ceros en la ventana: 6708 (7004,0437), 6709, 6710, 6711 (7006,7397).

| | Predicción registrada | Observado | Veredicto |
|---|---|---|---|
| H1 · cuáles se pierden | pierden el par: 0 (h 0,01), 5 (0,05; j = 1…5), 12 (0,1; j = 1…12), 16 (0,2; j = 0…6 y 11…19), 18 (0,5; j = 0…2 y 5…19); 51 de 100; en cada una diferencia 2 y G4 señala 6709 y 6710 | exactamente esos conjuntos de j; 51 de 100; en las 51, diferencia 2 y no ubicados = [6709, 6710]; en las 49 restantes, diferencia 0 | ✓ se cumple |
| H2 · el guardián no se calla | G1 falla en 51 de 51 con pérdida; sin falsas alarmas | G1 falla si y solo si G4 falla, en las 100 | ✓ se cumple |
| H3 · ventana de control [7016, 7021] (separación mínima ≈ 0,647) | 100 de 100 PASAN | 100 de 100 PASAN (0 pérdidas, ningún paso) | ✓ se cumple |
| H4 · determinación | 0 evaluaciones indeterminadas | 0 en las 200 configuraciones | ✓ se cumple |
| H5 · θ contra `mpmath.siegeltheta` | 22 de 22 dentro de radio + 10⁻²⁰ | 22 de 22 | ✓ se cumple |
| H6 · aislamiento | bolas disjuntas, separación en [0,0376; 0,0378] | separación de puntos medios 0,0376985; disyunción sin recibo | parcial (ver declaraciones) |

Fracción medida de desfases que pierden el par: h = 0,01 0 %; 0,05 25 %; 0,1 60 %; 0,2 80 %; 0,5 90 %. El paso 0,05 del escenario 1 del plan pierde el par en 5 de 20 desfases (j = 1…5); con desfase 0 (puntos en 7005,05 y 7005,10) lo ve.

## Controles

| | Qué se probó | Predicción | Observado | Veredicto |
|---|---|---|---|---|
| C1 | malla fina h = 0,01 | 20 de 20 PASAN | 20 de 20 | ✓ |
| C2 | guardián despierto: h = 0,2, j = 0 | G1 FALLA, diferencia 2 | 2 cambios vistos de 4; G1 y G4 fallan (no ubicados 6709, 6710) | ✓ |
| C3 | G2 con θ mutante (log 2π) | falla en ≥ 20 de 22 puntos | 22 de 22 | ✓ |

## Mutantes (WAR)

Línea base (h = 0,01, j = 0, ventana principal): PASA, 4 cambios de 4 esperados, G1 a G4 pasan.

| Mutante | Qué se rompió | Predicción | Observado | Guardianes que fallaron | Veredicto |
|---|---|---|---|---|---|
| M1 | h = 0,2, j = 0 | KILLED por G1 y G4 | 2 cambios de 4 | G1, G4 | ✓ KILLED, como se predijo |
| M2 | indeterminado tomado como positivo | SURVIVED (equivalente aquí) | 4 de 4; 0 indeterminados | ninguno | ✓ SURVIVED, como se predijo: equivalente en esta ventana; punto ciego si apareciera un indeterminado |
| M3 | θ con log 2π | KILLED por G2 (G1 sin predicción) | 4 de 4 cambios | solo G2 (22 de 22 puntos) | ✓ KILLED por G2 |
| M4 | solo cuenta cambios + a − | KILLED por G1 | 2 de 4 | G1, G4 (no ubicados 6709 y 6711) | ✓ KILLED |
| M5 | descarta la última celda | SURVIVED (equivalente) | 4 de 4 | ninguno | ✓ SURVIVED, como se predijo (no hay ceros en [7007,99; 7008]) |
| M6 | el guardián usa b′ = 7008,5 | KILLED por G1 (falsa alarma) | N(b′) − N(a) = 5, 4 cambios | G1 | ✓ KILLED |

Puntaje WAR: 4 de 6 mutantes muertos; los 2 sobrevivientes son los equivalentes predichos (M2, M5). Códigos de salida: base 0, M1 1, M2 0, M3 1, M4 1, M5 0, M6 1. 6 de 6 coinciden con lo registrado.

## Observaciones no previstas (sin interpretar)

- **M3:** con θ equivocado, G1 y G4 **no** lo ven: cuenta 4 de 4 y ubica todos los ceros. Lo atrapa solo G2 (la comparación de θ contra mpmath). Para estos guardianes que miran dónde están los ceros, un error en la fase que no cambia el signo de Z (aquí Z queda multiplicada por cos δ(t), que no cambia de signo en la ventana) pasa. No se midió en otras ventanas.
- **M4:** además de G1, G4 señala 6709 y 6711 como no ubicados: pierde los cruces de − a +, de modo que el par no es el único afectado.
- La fracción de desfases que pierden el par coincide con 1 − w/h solo aproximadamente (w = 0,0377: 25 % vs 24,6 % en h = 0,05; 62 % vs 60 % en h = 0,1): lo decide el reparto discreto de 20 desfases, y la regla exacta la predijo.

## Qué dice y qué no dice

- **Dice:** una malla de cambios de signo se salta el par de Lehmer 6709–6710 cuando ningún punto cae entre ellos, y esto depende del desfase: con h = 0,05 se pierde en 5 de 20 desfases, con h = 0,5 en 18 de 20, y con h = 0,01 nunca. Siempre que se perdió, el guardián N(b) − N(a) exacto lo detectó (51 de 51), sin falsas alarmas. En una ventana sin pares cercanos ningún paso hasta 0,5 pierde ceros. Los guardianes mataron 4 de 6 mutantes; los otros 2 son equivalentes aquí.
- **No dice:** nada sobre la hipótesis de Riemann. Es una ventana de 5 unidades cerca de t ≈ 7005; no generaliza a otras alturas. FLINT es a la vez herramienta y guardián (G1, G4); un error compartido por FLINT no se vería. No es una reproducción independiente: la corrió su autor con ayuda de IA.
