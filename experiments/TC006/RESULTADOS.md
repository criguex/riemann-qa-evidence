# TC-006 · π(x) contra li(x) y la cota de Schoenfeld · Resultados

> **Nota del 2026-11-25 (F1):** las cifras y fuentes de memoria de esta prueba se confirmaron después en la fuente original, salvo las que siguen anotadas como pendientes. Ver [F1](../F1/RESULTADOS.md).

Registro previo: [prereg/TC006-pi-contra-li.md](../../prereg/TC006-pi-contra-li.md), commit `e000b9e`, hecho antes de escribir el código.
Código commiteado antes de correr: `5740fb5`. Ejecutada el 2026-11-25 por un asistente de IA (Claude) a pedido de Cristian Guerra, con `tools/evidencia.py` (recibos en `evidence/TC006/`, todos con `cambios_sin_commit: false`).
Entorno: contenedor Linux x86_64 (kernel 6.18.44), Xeon 2,30 GHz, 2 hilos, `nice -n 10`; rustc 1.97.0, Python 3.13.18, python-flint 0.9.0 (FLINT 3.6.0), mpmath 1.3.0, numpy 2.5.5.

Esto es la parte **numérica**. La parte formal está BLOQUEADA (DEF-02): demostrar en Lean que RH implica la cota no es posible hoy. Nada aquí demuestra RH.

## Declaraciones

- **Pruebas de humo no registradas:** (1) el programa en Rust con 10 puntos hasta 10⁹ (coincidió con los π conocidos de 10, 100, … 10⁹); (2) el script completo con puntos ≤ 10⁹ y topes 10⁹ (30 s; las 6 hipótesis y los 4 controles pasaron). Vi esos resultados antes de la corrida registrada; no se cambió nada después.
- **Desviación declarada:** mpmath instalado es 1.3.0, no 1.4.1 como decía el encargo (ya anotado en el registro).
- Tope de la criba: 10¹¹, como se registró (no hizo falta la regla de reducción: 55,5 s). Lucy llegó a 10¹². Los 7 puntos por encima de 10¹¹ (137 438 953 472; 2·10¹¹; 274 877 906 944; 5·10¹¹; 549 755 813 888; 10¹² − 1; 10¹²) tienen **un solo algoritmo** más la tabla de memoria para 10¹².
- Puntos: 96 (`experiments/TC006/puntos.txt`, SHA-256 en el recibo). Solo x enteros. La cota se probó en enteros; no se probó en x reales entre enteros.
- La tabla de π(10^k) usada en H2 sale de la **memoria del asistente**, no de una fuente abierta: OEIS A006880 y arXiv no responden desde el contenedor (HTTP 000). **Sin confirmar** contra fuente externa. Que coincida con el cálculo es consistencia, no verificación independiente.
- La cota de Schoenfeld incondicional para 2657 ≤ x ≤ 1,101·10²⁶ se cita de https://arxiv.org/pdf/2109.02249 y del encargo; **sin confirmar en esta sesión**.

## Hipótesis

| | Predicción registrada | Observado | Veredicto |
|---|---|---|---|
| H1 · dos algoritmos | criba = Lucy donde se solapan | 89 puntos solapados (x ≤ 10¹¹), 0 discrepancias. Criba 55,5 s, Lucy 2,7 s | **PASS** |
| H2 · tabla de memoria | π(10^k) = tabla, k = 1…12 | 12 de 12 coinciden (π(10¹²) = 37 607 912 018; π(10¹¹) = 4 118 054 813) | **PASS** (fuente: memoria, sin confirmar) |
| H3 · Schoenfeld en P | 0 violaciones, x ≥ 2657 | 69 puntos, 0 violaciones, 0 indeterminados. Cociente máximo \|π − li\|/cota = 0,972 en x = 2658; en 10¹² vale 0,0348 | **PASS** |
| H4 · Schoenfeld denso | 0 violaciones en 2657 ≤ x ≤ 10⁶ | 997 344 enteros, 0 violaciones, 0 indeterminados (29,4 s) | **PASS** |
| H5 · umbral | el mayor x < 2657 que viola es 2656 | 2656 (cociente 1,0187); 1 222 enteros de 2 a 2656 no quedan en «cumple» (violan, o quedan indeterminados; los extremos mostrados violan) | **PASS** |
| H6 · forma del plan (√x ln x) | 0 violaciones en P y en 3 ≤ x ≤ 10⁶ | 0 violaciones, 0 indeterminados | **PASS** |

Valores clave (de `evidence/TC006/tc006.json`): π(10^k) para k = 1…12 = 4; 25; 168; 1229; 9592; 78498; 664579; 5761455; 50847534; 455052511; 4118054813; 37607912018. En todos los puntos probados π(x) < li(x) (diferencia negativa); en x = 10¹², π − li = −38 262,80….

## Controles

| Control | Predicción | Observado | Responde |
|---|---|---|---|
| C1 · envolvente x^0,3 | al menos 1 violación en P | 89 de 96 puntos violan; la primera en x = 10 | sí |
| C2 · sintéticos | 1,0001×cota: viola; 0,9999×: cumple; bola que contiene la cota: indeterminado | viola / cumple / indeterminado | sí |
| C3 · li de FLINT contra mpmath | diferencia ≤ 10⁻³⁰·li + radio en todo P | 0 puntos malos de 96 | sí |
| C4 · numpy (tercera criba) | = Rust y Lucy en x ≤ 10⁸ | 67 puntos, 0 discrepancias | sí |

## Mutantes WAR

Corridos con puntos ≤ 10⁹ (recibos `TC006-<mutante>.run.json`). KILLED = algún guardián falla.

| Mutante | Predicción | Observado | Guardianes que fallaron | Veredicto |
|---|---|---|---|---|
| MS1 · criba pierde el primer impar de cada segmento | KILLED por H1, H2, C4 | primer desacuerdo en x = 8 388 608 (564 161 vs 564 163); π(10⁷) = 664 577 | H1, H2, C4 | **KILLED**, como se predijo |
| ML1 · Lucy cuenta el 1 como primo | KILLED por H1, H2, C4 | Lucy da 3 donde debe dar 4 en x = 10 | H1, H2, H3, C4 | **KILLED**; además cayó H3 (no previsto: el π erróneo cerca de 2657 cambia el veredicto de la cota) |
| MB1 · 1/(8π) → 1/(80π) | KILLED por H3 | violaciones en x = 2657… ; H4 con 997 344 violaciones | H3, H4 | **KILLED**, como se predijo (H4 también, no listado) |
| ML2 · Li = li − li(2) en FLINT | KILLED solo por C3; H3, H4, H6 sobreviven | H3, H4 y H6 siguen PASS; C3 falla en 74 puntos; H5 falla (mayor x que viola = 1446) | C3, H5 | **KILLED**, como se predijo; H5 fue un guardián no previsto |

Puntaje WAR: 4 de 4 muertos, 0 sobrevivientes. Punto ciego confirmado: la cota de Schoenfeld sola (H3, H4, H6) no distingue li de Li, porque el desfase 1,045 es chico frente a la cota. Lo atrapa C3 (otra herramienta) y, de rebote, H5 (el umbral cambia).

## Observaciones no previstas (sin interpretar)

- C1: la envolvente x^0,3 falla ya en x = 10 y no «desde x ≈ 10⁴» como supuse al registrar; basta con que falle en alguno.
- El cociente |π − li|/cota baja de 0,97 (x ≈ 2658) a 0,24 en x ≥ 10⁶ y a 0,029 como mínimo (x = 2·10¹¹): en el rango probado la cota tiene mucho margen para x grande.
- Los 1 222 enteros bajo 2657 que no cumplen la cota son un dato del rango, no un hallazgo sobre RH.
- La cota se probó en enteros; π − li es siempre negativo en los 96 puntos, así que no se ve el otro signo (esperable en este rango; ver el teorema de Littlewood, no formalizado).

## Qué dice y qué no dice

- **Dice:** en los 96 puntos (hasta 10¹²) y en todos los enteros 2657 ≤ x ≤ 10⁶, |π(x) − li(x)| < √x·ln x/(8π); dos algoritmos independientes dan el mismo π(x) hasta 10¹¹; el comparador detecta cota apretada, π erróneo y li desplazado.
- **No dice:** nada sobre la verdad de la hipótesis de Riemann. La cota de Schoenfeld es un teorema condicional a RH (e incondicional en ese rango por verificación de ceros): ver que se cumple en un rango finito no la extiende. No es una reproducción independiente: FLINT calcula li y es a la vez guardián (C3 usa mpmath como contraste). La coincidencia con la tabla de π(10^k) es contra la memoria del asistente, sin confirmar.
