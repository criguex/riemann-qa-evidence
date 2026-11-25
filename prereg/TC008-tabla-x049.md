# TC-008 · Tabla |π(x) − li(x)| / x^0,49 (BLOQUEADO en lo formal)

Registrado el 2026-11-25, antes de escribir el script y de calcular cualquier valor de la tabla.

Uso de IA: este registro y el script los hace un asistente de IA (Claude) a pedido de Cristian Guerra. Corrige TC-008 del plan externo según `plan-externo/v1.0/REVISION.md` (DEF-12).

## Por qué está bloqueado

El plan pide que una demostración de «π(x) − li(x) = O(x^0,49)» sea «rechazada» y lo toma como evidencia de que el enunciado es falso. Que una demostración no compile no prueba que el enunciado sea falso (DEF-12). Refutar O(x^0,49) exigiría el teorema de Littlewood (π(x) − li(x) cambia de signo infinitas veces, con tamaño ≥ √x·ln ln ln x/ln x), que **no está formalizado**; y numéricamente no se alcanza en rangos factibles. Por eso **no hay hipótesis de refutación** ni de confirmación. Se publica solo una tabla de datos.

## Qué se hace

- Entrada: la salida de TC-006 (`evidence/TC006/tc006.json`, SHA-256 en el recibo de esta corrida), que trae π(x) exacto y li(x) en bolas de 128 bits en cada punto de P.
- Salida: tabla con x, π(x), li(x), π(x) − li(x), |π(x) − li(x)| / x^0,49 (4 cifras significativas) y, como referencia, |π(x) − li(x)| / √x. Calculada con bolas (x^0,49 = exp(0,49·ln x)); el exponente 0,49 se fija aquí.
- Solo se tabulan los x de TC-006 que cumplen x ≥ 10 y que TC-006 haya declarado válidos (sus controles pasaron). Si TC-006 es INVÁLIDO, TC-008 no se corre.

## Entradas fijadas

`tc006.json` de TC-006 (hash en el recibo); python-flint 0.9.0, Python 3.13.18. Código: `experiments/TC008/tabla.py`.

## Ya visto antes de registrar

Nada de la tabla. De TC-006 no se ha corrido nada todavía.

## Control

- **C1 · recálculo por otra ruta.** Para x = 10^6 y x = 10^9, el cociente se recalcula con `mpmath` a 50 dígitos (li de mpmath, π de TC-006) y debe coincidir con el de FLINT a 10⁻²⁰ relativo. Si no, la tabla es INVÁLIDA.

## Mutante (guardián = C1)

- **M1.** Exponente 0,49 cambiado por 0,5 en la tabla de FLINT (no en mpmath): **KILLED por C1**.

## Qué se hace con el resultado

Se publica la tabla sin interpretarla. No se predice si los cocientes crecen o decrecen; si se ve una tendencia se anota como observación no prevista, sin conclusión. La tabla **no refuta ni confirma** nada: una tabla finita no dice nada sobre el orden asintótico, y nada sobre RH.

## Evidencia que se guarda

`evidence/TC008/`: recibo, salida, `tc008.json`, tabla en Markdown.
