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

## Estado

Fase 0: inventario de lo que existe. Nada se ha corrido todavía.
