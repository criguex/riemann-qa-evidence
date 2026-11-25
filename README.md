# Riemann QA Evidence

Auditoría de QA, con rigor científico, de la evidencia que existe sobre la **hipótesis de Riemann**: su enunciado formal y la verificación por computador de sus ceros.

> **Este proyecto no demuestra la hipótesis de Riemann ni reclama ningún resultado del Premio del Milenio.** La hipótesis sigue abierta. Lo que se audita aquí es si los enunciados y los cálculos publicados dicen lo que creemos que dicen, y si las cadenas de verificación detectan errores sembrados a propósito.

Por **Cristian Guerra**, QA Automation, Medellín, Colombia. Mismo método que [scientific-qa-evidence](https://github.com/criguex/scientific-qa-evidence): hipótesis registradas antes de correr, controles, intentos de refutación, reproducibilidad completa y errores propios publicados.

## Explicado para un niño de 8 años

Hay una regla sobre unos números especiales que nadie ha podido demostrar en 160 años. Las computadoras ya revisaron billones de casos y en todos se cumple, pero revisar muchos casos no es demostrarla. Nosotros no intentamos demostrarla: revisamos a los revisores. ¿La regla que la computadora revisó es la misma que escribió el Instituto Clay? ¿Si rompemos a propósito el programa que cuenta los ceros, se da cuenta?

## Qué se audita

1. **El enunciado.** Que la definición formal en Lean (Mathlib) diga lo mismo que el texto oficial del Instituto Clay, con una prueba en Lean de que ambos enunciados son equivalentes. No se prueba la hipótesis; se prueba que los dos enunciados son el mismo problema.
2. **Los ceros verificados.** Recalcular con herramientas independientes y aritmética de intervalos una parte de los ceros ya verificados, y comparar con las tablas publicadas.
3. **Los verificadores.** Sembrar fallos en el código que cuenta ceros y comprobar si la verificación los detecta (WAR Paradigm: probar al que prueba).

El plan detallado está en [PLAN.md](PLAN.md).

## Estado (25-nov-2026)

| Prueba | Qué responde | Resultado |
|---|---|---|
| Fase 0 | ¿Qué existe y qué es auditable de verdad? | Hecha: [docs/INVENTARIO.md](docs/INVENTARIO.md) |
| [A](experiments/A/RESULTADOS.md) | ¿Coinciden los 100 000 ceros de Odlyzko con FLINT? | Sí, a ≤ 3·10⁻⁹; los 3 controles fallaron como debían |
| [B](experiments/B/RESULTADOS.md) | ¿Cuánto error tiene la tabla? (coma flotante) | **Inválida**: falló su control, por un error de diseño nuestro |
| [B2](experiments/B2/RESULTADOS.md) | Lo mismo, con decimales exactos | Válida: sin sesgo; en el 23 % de los ceros el error supera al redondeo |
| [C](experiments/C/RESULTADOS.md) | ¿Los guardianes detectan errores sembrados en un contador de ceros? | 4 de 5 mutantes muertos; el sobreviviente es equivalente, como se predijo |
| [R0](experiments/R0/RESULTADOS.md) | ¿Son correctas las cifras del plan externo v1.0? | 3 de 4 están mal o mal planteadas; el plan tiene 17 defectos ([revisión](plan-externo/v1.0/REVISION.md)) |
| Fase 1 | Puente del enunciado en Lean | Lean 4.36.0 + Mathlib v4.36.0 listos ([instalación](evidence/lean-setup-2026-11-25/README.md)); las pruebas falta registrarlas |

Corrección: hasta el 25-nov este README decía «Nada se ha corrido todavía», aunque A, B, B2 y C tenían resultados desde el 28-oct.
