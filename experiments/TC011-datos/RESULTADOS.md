# Prueba TC011-datos · Resultados

Registro previo: [prereg/TC011-datos-integridad.md](../../prereg/TC011-datos-integridad.md), commit `1cd075b`, hecho antes de escribir el código.
Ejecutada el 2026-11-25 en un contenedor Linux x86_64 (`Linux-6.18.44-fc-v880-x86_64-with-glibc2.39`), Python 3.13.18, solo biblioteca estándar. Corrió un asistente de IA (Claude) a pedido de Cristian Guerra. Recibo: `evidence/TC011-datos/TC011-datos.run.json` (commit del repo `1122a4c`, `cambios_sin_commit: false`, 6,55 s). Salidas: `TC011-datos.out`, `.err`, `.json`.

Corrección del plan que se implementa: DEF-15 de [REVISION.md](../../plan-externo/v1.0/REVISION.md). El cambio de bytes lo atrapa el manifiesto SHA-256; el axioma falso y el `#print axioms` son de `TC011-lean` (otro agente).

## Declaraciones

- **Humo antes de la corrida registrada:** al escribir `verificar.py` y `mutantes.py` se corrieron ambos una vez sobre una copia temporal (fuera del repo, sin recibo) para ver que no se rompieran. Dieron lo mismo que la corrida registrada. No forma parte de los resultados.
- **Predicción de M7 incompleta, detectada antes de correr:** el registro dice que a M7 lo ve C3. Al escribir el código vi que también lo ve C2 (la referencia independiente usa el prefijo 0x01). No se editó el registro; la diferencia se publica abajo.
- **Decisión de diseño al escribir el código, antes de correr:** en `verificar.py`, un recibo cuyo archivo citado está **fuera** de las carpetas de datos (por ejemplo `tools/…` o una ruta absoluta de `/tmp`) que falta o cambió da **aviso**, no falla. Así mejorar una herramienta no rompe la historia. Si el archivo está dentro de `evidence/`, `experiments/`, `prereg/` o `plan-externo/`, da falla. De los 13 recibos viejos, 11 tienen `cambios_sin_commit: true` y 8 citan `/tmp/claude-501/zeros1.txt` (no versionado) (`grep -l`): salen como avisos.
- La copia del árbol no incluye `evidence/TC011-datos/` (se está escribiendo mientras corre). Manifiesto de la copia: 106 archivos.

## Línea base y controles

| | Qué | Observado | Resultado |
|---|---|---|---|
| H1 | Copia del árbol real con su manifiesto: `merkle verificar` exit 0 y `verificar.py` exit 0, 6 de 6 chequeos OK | exit 0 y 0; ningún guardián falla; huella `F265-657A-A97E` | **PASS** |
| C1 | Raíz del árbol vacío = SHA-256 de la cadena vacía | igual | responde |
| C2 | Referencia independiente de RFC 6962 contra `merkle.py`, 0 a 33 hojas | 34 de 34 iguales | responde |
| C3 | hoja(x‖y) ≠ nodo(x,y); [a,b,c] ≠ [a,b,c,c]; [a,b] ≠ [b,a] | las tres distintas | responde |
| C4 | Dos `crear` seguidos dan los mismos bytes | idénticos | responde |

Los cuatro controles respondieron: la prueba es **válida**. El árbol real quedó intacto (misma raíz de Merkle antes y después; raíz de las 4 carpetas sin esta prueba, `5983692a200bbdcf…`).

## Hipótesis y mutantes de los datos (sobre copias)

| Mutante | Qué se hizo | Predicción registrada | Observado | Veredicto |
|---|---|---|---|---|
| M1 | un bit volteado en `evidence/C/M3.json` | KILLED por merkle y recibos | KILLED; fallaron merkle y recibos; el mensaje nombra el archivo | coincide |
| M1b | un bit volteado en `evidence/A/C1.json` | KILLED solo por merkle | KILLED; solo merkle (sumas y recibos no lo ven) | coincide |
| M2 | un dígito cambiado en la línea 10 del manifiesto (`evidence/A/C3.time`) | KILLED: raíz del manifiesto ≠ publicada y archivo modificado | KILLED; las dos cosas: «el manifiesto da e1912aac… y la raíz publicada es 14e6ad89…» y `modificado: evidence/A/C3.time` (las cifras son de la copia temporal) | coincide |
| M2b | un dígito cambiado en la raíz de `merkle.json` | KILLED: raíz publicada ≠ calculada | KILLED; el mensaje nombra el chequeo, no un archivo (la raíz no pertenece a ningún archivo del manifiesto) | coincide |
| M3 | `prereg/B-error-de-la-tabla.md` renombrado a `….copia.md` | KILLED: `renombrado` + recibos | KILLED; `renombrado: prereg/B-error-de-la-tabla.md -> prereg/B-error-de-la-tabla.copia.md`; recibos también | coincide |
| M4 | archivo nuevo `evidence/R0/intruso.txt` | KILLED: `agregado`, solo merkle | KILLED; solo merkle | coincide |
| M5 | CRLF en `plan-externo/v1.0/riemann_hypothesis_test_suite.md` | KILLED por los tres, con aviso de finales de línea | KILLED por merkle, recibos y sumas; dice «solo cambian los finales de línea CRLF/LF» | coincide |
| M5b | CRLF en `experiments/A/RESULTADOS.md` | KILLED solo por merkle, con aviso de finales de línea | KILLED; solo merkle; dice «solo cambian los finales de línea» | coincide |
| M6 | solo cambia la fecha de modificación de todos los archivos | PASS, sin alarma | PASS: exit 0 en `merkle verificar` y en `verificar.py`, misma huella | coincide |

## Mutantes del código del árbol (los ven los controles, no los datos)

| Mutante | Qué se hizo | Predicción | Observado | Veredicto |
|---|---|---|---|---|
| M7 | nodo con el mismo prefijo que la hoja (sin separación de dominio) | KILLED por C3 | KILLED por **C2 y C3** | el veredicto coincide; el guardián **no**: la predicción estaba incompleta (ver declaraciones) |
| M8 | duplica el último nodo en niveles impares | KILLED por C2 y C3 | KILLED por C2 y C3 | coincide |

**Puntaje WAR:** 10 de 10 mutantes con cambio real muertos (M1, M1b, M2, M2b, M3, M4, M5, M5b, M7, M8), 0 sobrevivientes; M6 (cambio neutro) PASS sin falsa alarma. 11 de 11 veredictos coinciden con lo registrado; en 10 de 11 coinciden también los guardianes.

## Observaciones no previstas (se registran sin interpretar)

- **Ni las sumas ni los recibos bastan solos:** M1b, M4 y M5b son invisibles para ellos; solo el manifiesto de toda la carpeta los atrapa. A la inversa, M2b (cambio en la raíz publicada) no lo ve ningún otro guardián.
- **M5 no es falsa alarma:** con CRLF los bytes cambian de verdad y los tres guardianes fallan. El mensaje dice que la diferencia es solo de finales de línea, que es lo que le pasó al autor en Windows en `scientific-qa-evidence`. El remedio es `git clone -c core.autocrlf=false` o un `.gitattributes` con `* -text` (no se tocó: queda fuera de lo permitido en esta tarea).
- **Aviso sin falla:** 8 recibos viejos citan una entrada que vivía en `/tmp/claude-501/` y no está en el repo. `verificar.py` lo muestra como aviso; esa entrada no se pudo comprobar.

## Qué dice y qué no dice

- **Dice:** el manifiesto SHA-256 con raíz de Merkle detecta, y nombra, un bit volteado, un renombrado, un archivo agregado, un cambio en el propio manifiesto y un cambio de finales de línea, y no da falsa alarma si solo cambia la fecha. Los controles detectan dos errores de diseño sembrados en el árbol.
- **No dice:**
  - Nada sobre la hipótesis de Riemann.
  - Quien pueda reescribir el repo puede regenerar manifiesto y raíz juntos: la raíz protege solo si además se publica en otro sitio (README, etiqueta, mensaje de commit).
  - No cubre `.olean` ni nanoda (`TC011-lean`), ni `lean/`, `bridges/` ni `docs/`.
  - No mide cuántos errores reales pasarían: los mutantes los eligió el mismo asistente que escribió el verificador.
