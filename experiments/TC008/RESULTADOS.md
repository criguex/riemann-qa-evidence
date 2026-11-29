# TC-008 · Tabla |π(x) − li(x)| / x^0,49 · Resultados (BLOQUEADO en lo formal)

Registro previo: [prereg/TC008-tabla-x049.md](../../prereg/TC008-tabla-x049.md), commit `b1c04ab`. Script commiteado antes de correr: `6220268`. Ejecutada el 2026-11-25 por un asistente de IA (Claude) a pedido de Cristian Guerra, con `tools/evidencia.py` (recibos `evidence/TC008/TC008.run.json` y `TC008-M1.run.json`, `cambios_sin_commit: false`). Entorno: el de TC-006 (python-flint 0.9.0, mpmath 1.3.0). Entrada: `evidence/TC006/tc006.json` (su SHA-256 está en el recibo).

## Por qué está bloqueado (DEF-12)

El plan toma que una demostración de «π(x) − li(x) = O(x^0,49)» sea rechazada como evidencia de que el enunciado es falso. Que una demostración no compile no prueba que sea falso. Refutar O(x^0,49) exigiría el teorema de Littlewood (π(x) − li(x) cambia de signo infinitas veces), que no está formalizado; y numéricamente no se alcanza en rangos factibles. Por eso no hay hipótesis de refutación ni de confirmación. Se publica solo la tabla.

## Declaraciones

- Prueba de humo del script sobre los datos de TC-006 antes del registro del recibo (mismo código, misma salida). No cambió nada.
- Se tabularon los puntos de TC-006 con x ≥ 10: 92 de los 96 (quedan fuera 2, 3, 5 y 7). Ver `evidence/TC008/tc008.md`.

## La tabla

Completa en [`evidence/TC008/tc008.md`](../../evidence/TC008/tc008.md) y con 25 cifras en `evidence/TC008/tc008.json`. Extracto (potencias de 10):

| x | π(x) | π(x) − li(x) | \|π − li\| / x^0,49 | \|π − li\| / √x |
|---|---|---|---|---|
| 10³ | 168 | −9,610 | 0,3256 | 0,3039 |
| 10⁶ | 78 498 | −129,5 | 0,1487 | 0,1295 |
| 10⁹ | 50 847 534 | −1 700,96 | 0,06617 | 0,05379 |
| 10¹⁰ | 455 052 511 | −3 103,59 | 0,03907 | 0,03104 |
| 10¹¹ | 4 118 054 813 | −11 587,62 | 0,04721 | 0,03664 |
| 10¹² | 37 607 912 018 | −38 262,80 | 0,05044 | 0,03826 |

## Control y mutante

| | Predicción | Observado | Veredicto |
|---|---|---|---|
| C1 · recálculo con mpmath (50 dígitos) en 10⁶ y 10⁹ | coincide a 10⁻²⁰ relativo | diferencia relativa 1,95·10⁻²⁵ y 6,5·10⁻²⁶ | responde |
| M1 · exponente 0,5 en la tabla de FLINT | KILLED por C1 | C1 falla (diferencia relativa 0,129 y 0,187); código de salida 3 | **KILLED**, como se predijo |

## Observaciones no previstas (sin interpretar)

- En los 92 puntos π(x) < li(x) (diferencia negativa).
- Ningún cociente con x ≥ 10⁶ supera 0,15; el cociente de la tabla no es monótono (hay saltos entre puntos vecinos). No se concluye nada de esto.

## Qué dice y qué no dice

- **Dice:** los valores de |π(x) − li(x)|/x^0,49 en 92 puntos hasta 10¹², calculados con bolas y contrastados con mpmath.
- **No dice:** esta tabla **no refuta ni confirma** que π(x) − li(x) = O(x^0,49): una tabla finita no dice nada sobre el orden asintótico. Tampoco dice nada sobre la verdad de la hipótesis de Riemann ni es una reproducción independiente.
