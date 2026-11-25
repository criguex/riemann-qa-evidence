# Riemann QA Evidence

Auditoría de QA, con rigor científico, de la evidencia que existe sobre la **hipótesis de Riemann**: su enunciado formal y la verificación por computador de sus ceros.

> **Este proyecto no demuestra la hipótesis de Riemann ni reclama ningún resultado del Premio del Milenio.** La hipótesis sigue abierta. Lo que se audita aquí es si los enunciados y los cálculos publicados dicen lo que creemos que dicen, y si las cadenas de verificación detectan errores sembrados a propósito.

Por **Cristian Guerra**, QA Automation, Medellín, Colombia. Mismo método que [scientific-qa-evidence](https://github.com/criguex/scientific-qa-evidence): hipótesis registradas antes de correr, controles, intentos de refutación, reproducibilidad completa y errores propios publicados.

## Explicado para un niño de 8 años

Hay una regla sobre unos números especiales que nadie ha podido demostrar en 160 años. Las computadoras ya revisaron billones de casos y en todos se cumple, pero revisar muchos casos no es demostrarla. Nosotros no intentamos demostrarla: revisamos a los revisores. ¿La regla que la computadora revisó es la misma que escribió el Instituto Clay? ¿Si rompemos a propósito el programa que cuenta los ceros, se da cuenta?

## Escenas para niños

Seis dibujos animados de 12 segundos, en bucle, para niños de primaria. Cada uno responde una pregunta de niño y dice el concepto en una frase al final. Las páginas están en [`site/escenas/`](site/escenas/index.html), funcionan sin internet y respetan el modo oscuro y «menos movimiento». Las cifras salen de archivos del repo, con la ruta en un comentario de cada página. No dicen si la prueba de Alpöge está bien o mal: todavía se está revisando. Dibujos hechos por una IA (Claude) a pedido de Cristian Guerra; no reemplazan a matemáticos de verdad.

**1. «¿Qué es un número primo?»** Las galletas que no se dejan repartir. [Página](site/escenas/galletas.html) · [MP4](docs/assets/escenas/galletas.mp4)

![Las galletas que no se dejan repartir](docs/assets/escenas/galletas.gif)

**2. «¿Qué dice la regla de Riemann?»** La moneda bien balanceada (simulación, no son datos de primos). [Página](site/escenas/monedas.html) · [MP4](docs/assets/escenas/monedas.mp4)

![La moneda bien balanceada (simulación, no son datos de primos)](docs/assets/escenas/monedas.gif)

**3. «¿Qué son los ceros, y por qué en ½?»** Los equilibristas de la cuerda ½. [Página](site/escenas/equilibristas.html) · [MP4](docs/assets/escenas/equilibristas.mp4)

![Los equilibristas de la cuerda ½](docs/assets/escenas/equilibristas.gif)

**4. «¿Cómo revisa la computadora una demostración?»** La fila de dominós de Lean. [Página](site/escenas/dominos.html) · [MP4](docs/assets/escenas/dominos.mp4)

![La fila de dominós de Lean](docs/assets/escenas/dominos.gif)

**5. «¿Cómo sabemos que los revisores no se duermen?»** El cocinero que pone sal a propósito (TC015: 3 de 10 trampas se escaparon). [Página](site/escenas/cocinero.html) · [MP4](docs/assets/escenas/cocinero.mp4)

![El cocinero que pone sal a propósito (TC015: 3 de 10 trampas se escaparon)](docs/assets/escenas/cocinero.gif)

**6. «¿Entonces ya está demostrado?»** El semáforo de la prueba gigante (2 014 de 175 187 piezas en el piloto B0). [Página](site/escenas/demostrado.html) · [MP4](docs/assets/escenas/demostrado.mp4)

![El semáforo de la prueba gigante (2 014 de 175 187 piezas en el piloto B0)](docs/assets/escenas/demostrado.gif)

## Qué se audita

1. **El enunciado.** Que la definición formal en Lean (Mathlib) diga lo mismo que el texto oficial del Instituto Clay, con una prueba en Lean de que ambos enunciados son equivalentes. No se prueba la hipótesis; se prueba que los dos enunciados son el mismo problema.
2. **Los ceros verificados.** Recalcular con herramientas independientes y aritmética de intervalos una parte de los ceros ya verificados, y comparar con las tablas publicadas.
3. **Los verificadores.** Sembrar fallos en el código que cuenta ceros y comprobar si la verificación los detecta (WAR Paradigm: probar al que prueba).

El plan detallado está en [PLAN.md](PLAN.md).

## Estado (25-nov-2026)

El 25-nov se ejecutó el [plan externo v1.0](plan-externo/v1.0/riemann_hypothesis_test_suite.md), después de corregirlo con su [revisión](plan-externo/v1.0/REVISION.md). Lo hicieron 7 agentes de IA en paralelo, cada uno con registro previo, controles, mutantes y recibos. La matriz requisito por requisito está en [TRAZABILIDAD.md](TRAZABILIDAD.md); cada afirmación con su límite, en [CLAIMS.md](CLAIMS.md); los errores, en [FINDINGS.md](FINDINGS.md).

| Prueba | Qué responde | Resultado |
|---|---|---|
| Fase 0 | ¿Qué existe y qué es auditable de verdad? | Hecha: [docs/INVENTARIO.md](docs/INVENTARIO.md) |
| [A](experiments/A/RESULTADOS.md) | ¿Coinciden los 100 000 ceros de Odlyzko con FLINT? | Sí, a ≤ 3·10⁻⁹; los 3 controles fallaron como debían |
| [B](experiments/B/RESULTADOS.md) | ¿Cuánto error tiene la tabla? (coma flotante) | **Inválida**: falló su control, por un error de diseño nuestro |
| [B2](experiments/B2/RESULTADOS.md) | Lo mismo, con decimales exactos | Válida: sin sesgo; en el 23 % de los ceros el error supera al redondeo |
| [C](experiments/C/RESULTADOS.md) | ¿Los guardianes detectan errores sembrados en un contador de ceros? | 4 de 5 mutantes muertos; el sobreviviente es equivalente, como se predijo |
| [R0](experiments/R0/RESULTADOS.md) | ¿Son correctas las cifras del plan externo v1.0? | 3 de 4 están mal o mal planteadas; el plan tiene 17 defectos según la revisión, más DEF-18, hallado en TC002 ([revisión](plan-externo/v1.0/REVISION.md)) |
| [TC001](experiments/TC001/RESULTADOS.md) | ¿El enunciado del plan y la frase de Clay son la RH de Mathlib? | Sí, probado en Lean con solo los axiomas estándar; quitar «no trivial» da un enunciado falso; la recta movida se refuta con un cambio de signo que certifica FLINT |
| [TC002](experiments/TC002/RESULTADOS.md) | ¿Se cumplen las fronteras (ceros triviales, polo, Re s = 0 y Re s = 1)? | Sí, demostradas en Lean; σ(5040) = 19 344 sin `native_decide`; 3 de 3 mutantes muertos |
| [TC003](experiments/TC003/RESULTADOS.md) y [TC003C](experiments/TC003C/RESULTADOS.md) | ¿El millón de ceros de FLINT coincide con la tabla `zeros6` de Odlyzko? | Sí: los ceros 1 a 10⁶, 0 fallos (máximo 3,03·10⁻⁹); N(600 269,677) = 999 999 confirma DEF-09 |
| [TC003B](experiments/TC003B/RESULTADOS.md) y [TC003D](experiments/TC003D/RESULTADOS.md) | ¿Un motor propio, sin FLINT, encuentra los mismos ceros? | Sí: 999 351 ceros de t = 1000 al cero 10⁶, a ≤ 5·10⁻⁹ de Odlyzko; 7 de 7 mutantes muertos |
| [TC004](experiments/TC004/RESULTADOS.md) | ¿Una malla gruesa pierde el par de Lehmer, y se nota? | Lo pierde según el desfase (con el paso 0,05 del plan, en 5 de 20); el conteo exacto lo detectó 51 de 51 veces |
| [TC005](experiments/TC005/RESULTADOS.md) | ¿El validador rechaza el cero falso del plan? | Sí; 9 de 9 errores sembrados en el certificado detectados |
| [TC006](experiments/TC006/RESULTADOS.md) | ¿π(x) respeta la cota de Schoenfeld? | Sí, en 96 puntos hasta 10¹² y en todo entero de 2657 a 10⁶; dos algoritmos coinciden |
| [TC007](experiments/TC007/RESULTADOS.md) | ¿La desigualdad de Robin se cumple pasado 5040? | Sí, de 5041 a 10⁹: evidencia, no prueba (para todo n equivale a RH) |
| [TC008](experiments/TC008/RESULTADOS.md) | ¿Se puede refutar O(x^0,49)? | **Bloqueada**: exige el teorema de Littlewood, no formalizado; solo se publica la tabla |
| [TC009](experiments/TC009/RESULTADOS.md) | ¿La densidad de primos para RSA y sus monitores se comportan como se espera? | Densidad dentro de 3σ; el monitor y la regla \|p − q\| atrapan sus trampas; p − 1 liso se escapa (punto ciego) |
| [TC010](experiments/TC010/RESULTADOS.md) | ¿Se cumple la cota de Bach para Miller–Rabin? | Sí en los impares compuestos menores que 2³²: el menor testigo nunca pasa de 11 |
| [TC011-datos](experiments/TC011-datos/RESULTADOS.md) y [TC011-lean](experiments/TC011-lean/RESULTADOS.md) | ¿Se detecta un bit volteado o un axioma falso? | 10 de 10 cambios de datos; 6 de 7 trampas en Lean (se escapa un enunciado debilitado con el mismo nombre) |
| [TC012](experiments/TC012/RESULTADOS.md) | ¿La huella sale igual en otros entornos? | Sí con Python 3.13, 3.12 y 3.9 y en 9 entornos; en GitHub, igual con las tres versiones |
| [G1](experiments/G1/RESULTADOS.md) | ¿El guardián de recibos sigue atrapando cambios con su regla nueva? | Sí: 9 de 9 casos como se predijo. Un script cambiado cuya versión está en git queda como aviso en el chequeo 2, pero el manifiesto de Merkle lo atrapa |
| [Páginas para niños](site/index.html) | ¿Se puede explicar a un niño de primaria? | 8 páginas en español e inglés, con el paisaje zeta en 3D; 49 de 49 pruebas en Chromium |

**Guardián de recibos, cambio G1 (25-nov):** `python verificar.py` da OK en los 6 chequeos. Lo que por diseño no se versiona (binarios de Rust, tablas y salidas grandes) queda como aviso con su SHA-256. Los 4 recibos de TC009 cuyo script cambió después de correr se comprueban contra la versión que guarda git; sin git, como en un ZIP bajado de GitHub, esos 4 dan FALLA. Lo decidió Cristian, y el cambio se hizo con registro previo y trampas: [G1](experiments/G1/RESULTADOS.md). Ver también [FINDINGS.md](FINDINGS.md).

Corrección: hasta el 25-nov este README decía «Nada se ha corrido todavía», aunque A, B, B2 y C tenían resultados desde el 28-oct.
