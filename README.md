# Riemann QA Evidence

Auditoría de QA, con rigor científico, de la evidencia que existe sobre la **hipótesis de Riemann**: su enunciado formal y la verificación por computador de sus ceros.

> **Este proyecto no demuestra la hipótesis de Riemann ni reclama ningún resultado del Premio del Milenio.** La hipótesis sigue abierta. Lo que se audita aquí es si los enunciados y los cálculos publicados dicen lo que creemos que dicen, y si las cadenas de verificación detectan errores sembrados a propósito.

Por **Cristian Guerra**, QA Automation, Medellín, Colombia. Mismo método que [scientific-qa-evidence](https://github.com/criguex/scientific-qa-evidence): hipótesis registradas antes de correr, controles, intentos de refutación, reproducibilidad completa y errores propios publicados.

> **¿Cómo vamos?** Los hallazgos nuevos, qué significan y qué no, en lenguaje claro: [docs/HALLAZGOS.md](docs/HALLAZGOS.md). Se actualiza con cada resultado.

## Explicado para un niño de 8 años

Hay una regla sobre unos números especiales que nadie ha podido demostrar todavía. Las computadoras ya revisaron billones de casos y en todos se cumple, pero revisar muchos casos no es demostrarla. Nosotros no intentamos demostrarla: revisamos a los revisores. ¿La regla que la computadora revisó es la misma que escribió el Instituto Clay? ¿Si rompemos a propósito el programa que cuenta los ceros, se da cuenta?

## Para niños: las estaciones

Nueve páginas para niños de primaria, en español y en inglés, en [`site/`](site/). Cada GIF muestra la página funcionando. En GitHub, el enlace al `.html` abre el código, no la página: para jugar con ella hay que bajar el repo y abrir `site/` con un servidor (`cd site && python3 -m http.server`), porque las páginas leen sus datos de `site/datos/`.

| | Estación | Qué vas a ver |
|---|---|---|
| <img src="docs/assets/ninos/index.gif" width="320" alt="Portada: la página en movimiento"> | [Portada](site/index.html) | Los ceros, como puntos amarillos en fila sobre una cuerda roja, y el mapa de las 8 estaciones. |
| <img src="docs/assets/ninos/primos.gif" width="320" alt="Los primos: la página en movimiento"> | [1 · Los primos](site/primos.html) | Tachas los números que se pueden repartir en filas, y quedan los primos. |
| <img src="docs/assets/ninos/musica.gif" width="320" alt="La música de los primos: la página en movimiento"> | [2 · La música de los primos](site/musica.html) | Sumas ondas, una por cada cero, y una rampa se vuelve escalera. |
| <img src="docs/assets/ninos/paisaje.gif" width="320" alt="El paisaje zeta: la página en movimiento"> | [3 · El paisaje zeta en 3D](site/paisaje.html) | Giras un paisaje de montañas y pozos. Los pozos están sobre la cuerda roja. |
| <img src="docs/assets/ninos/guardianes.gif" width="320" alt="Los guardianes: la página en movimiento"> | [4 · Los guardianes](site/guardianes.html) | Rompemos el contador a propósito, y miras si el guardián grita o se queda dormido. |
| <img src="docs/assets/ninos/huella.gif" width="320" alt="La huella: la página en movimiento"> | [5 · La huella digital](site/huella.html) | Escribes una frase, cambias una letra y la huella cambia casi toda. |
| <img src="docs/assets/ninos/candados.gif" width="320" alt="Los candados: la página en movimiento"> | [6 · Candados de primos](site/candados.html) | Cierras un mensaje con dos primos, y un espía abre el candado si los primos se parecen. |
| <img src="docs/assets/ninos/demostrado.gif" width="320" alt="¿Está demostrado?: la página en movimiento"> | [7 · ¿Está demostrado?](site/demostrado.html) | Una regla acierta 40 veces seguidas y falla en la siguiente. Revisar muchas veces no es demostrar. |
| <img src="docs/assets/ninos/revisores.gif" width="320" alt="La prueba gigante: la página en movimiento"> | [8 · La prueba gigante](site/revisores.html) | Cambias ½ por ⅓ en la demostración de Alpöge: un guardián se queda callado y el otro grita. |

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
| [F1](experiments/F1/RESULTADOS.md) | ¿Lo que salió de memoria sobre los primos está en la fuente? | Confirmado en OEIS, FIPS 186-5 y arXiv: π(10^k), π(2³²), A014233, FIPS 186-5 A.1.3 y el rango 2657 ≤ x ≤ 1,101·10²⁶ |
| [F2](experiments/F2/RESULTADOS.md) | ¿Schoenfeld 1976 y Bach 1990 dicen lo que citan TC006 y TC010? | Sí, leídos en la imagen de las páginas porque el OCR pierde los exponentes; Bach, con matices (ERH; el logaritmo natural es inferido) |
| [G2](experiments/G2/RESULTADOS.md) | ¿El guardián acepta listas de hashes ajenas y corridas repetidas sin dejar pasar trampas? | Sí, en G2-c: 7 de 7 casos como se predijo. G2 y G2-b se cayeron y quedan registradas. `verificar.py` da 6 de 6 |
| [TC013](experiments/TC013/RESULTADOS.md) | ¿Los guardianes del espejo tamnd ven cambios a la prueba de Alpöge? | Cada uno deja pasar 2 de 6 mutantes (½ → ⅓ le pasa a `verify-source.sh`); el nuestro mata los 6; 21 de 21 predicciones |
| [TC014](experiments/TC014/RESULTADOS.md) | ¿Cuadran las cifras publicadas y sobra algún módulo? | 175 187 archivos, 17 374 215 líneas y 1 061 425 declaraciones; no sobra ningún módulo: esa predicción falló |
| [TC015](experiments/TC015/RESULTADOS.md) | ¿Los escáneres de texto ven los atajos sembrados? | Los dos dejan pasar 3 de 10 trampas en común, y el de tamnd una más; 22 de 22 predicciones |
| [TC016](experiments/TC016/RESULTADOS.md) | ¿El kernel de Lean 4.33.1 trae los parches de solidez? | Sí: la misma huella que 4.34.x. Los cambios posteriores no son de solidez, según su título (sin confirmar) |
| [TC018](experiments/TC018/RESULTADOS.md) | ¿Cada símbolo del enunciado de Alpöge hace trabajo? | 14 de 14 como se predijo, en TC018-b (TC018 se cayó en el resumen: F10). `(χ ≠ 1 ∨ s ≠ 1)` sobra: el valor basura `LFunction 1 1` nunca es 0, demostrado en Lean para todo N en [TC018-m3](experiments/TC018-m3/RESULTADOS.md) |
| [TC023](experiments/TC023/RESULTADOS.md) | ¿El `riemannZeta` de Mathlib que usa Alpöge es la zeta clásica? | 16 de 16 como se predijo: es la única continuación derivable de la serie (demostrado en Lean). Un error de 10⁻¹⁰ en la tabla sobrevive, como se predijo |
| [TC022a](experiments/TC022a/RESULTADOS.md) | ¿La caché oficial de Mathlib es lo mismo que compilar Mathlib desde la fuente? | Los 8 691 `.olean` públicos son idénticos byte a byte y `#print axioms` da lo mismo; difieren 10 `.olean.private` y 11 `.ilean` (lemas auxiliares privados con otra numeración). El build local es determinista y la diferencia viene del lado de la caché: no es la plataforma (ver TC022a-L) |
| [TC022a-L](experiments/TC022a-L/RESULTADOS.md) | ¿Esos 11 módulos, elaborados en Linux x86_64, salen iguales a la caché o a la Mac mini? | **Iguales a la Mac mini**, byte a byte y 2 de 2 veces, y distintos de la caché (se predijo lo contrario, con 0,55). La diferencia no es de plataforma: es algo de cómo se armó la caché, fuera de lo que registra Lake. [Video](evidence/TC022a-L/video/TC022a-L.mp4) |
| [TC017](experiments/TC017/RESULTADOS.md) | ¿La prueba de Alpöge usa solo los tres axiomas estándar? | **Sí (TC017-c, war, sobre B1-b):** los 5 teoremas de `Main` usan solo `propext`, `Classical.choice` y `Quot.sound`, por `#print axioms` y recalculado desde las pruebas; ninguna de las 1 905 921 constantes del proyecto declara un axioma ni depende de otro, y nada depende de `sorryAx`. H1 a H5 como se predijo; H7 falla: el guardián de TC011, sin las opciones del lakefile, no compila su copia de `CutMainCpt.lean` y ve `sorryAx` que la prueba no tiene (con las opciones, limpio). Hicieron falta tres corridas por dos cuellos de la herramienta (F22, F23). En la Mac mini, H6 falla por la regla (un auxiliar privado). [Video de la Mac mini](evidence/TC017-macmini-b/video/TC017-macmini-b.mp4) |
| [TC019](experiments/TC019/RESULTADOS.md) (solo TC019-a) | ¿Comparator atrapa las trampas que se nos escaparon? | 9 de 9 como se predijo, sin sandbox: mata las 8 trampas (también el enunciado debilitado con el mismo nombre y `notation "RiemannHypothesis" => True`) y acepta el control. Contra `Main` (TC019-b), pendiente de B1. [Video](evidence/TC019-a/video/TC019-a.mp4) |
| [TC024](experiments/TC024/RESULTADOS.md) | ¿Qué tan difícil es des-multiplicar un candado RSA? | Multiplicar p × q de 1024 bits tarda unos microsegundos; des-multiplicar crece explosivamente (tentativa hasta 60 bits, ρ hasta 108, FLINT hasta 250 en los topes). Extrapolado a 2048 bits: más que la edad del universo con nuestros métodos en un núcleo. Los candados mal hechos (p = q, p y q cercanos, p − 1 liso, un primo chico) se abren en segundos; el guardián G1 de TC009 deja pasar dos. El candado de la página no falla con lo que la interfaz permite; con entradas que no permite fallaba, y desde TC024-d las rechaza con aviso (69 de 69 como se predijo). [Video](evidence/TC024/video/tc024-candados.mp4) |
| [TC025](experiments/TC025/RESULTADOS.md) | ¿Un guardián de claves ve los candados débiles que G1 deja pasar? | Sí: el guardián G3 (tamaño de p y q y \|p − q\| y mcd(p − 1, e) de FIPS 186-5, más la lisura de p − 1, que va más allá de FIPS) rechaza los cuatro candados mal hechos de TC024 y acepta 5000 claves buenas, 0 falsas alarmas, en 2,6 ms por clave. Deja pasar, como se predijo, un p − 1 casi liso y e = 3; 178 de 178 celdas como se predijo |
| [B0](experiments/B0/RESULTADOS.md) | ¿Cuánto cuesta compilar la prueba de Alpöge? | 2 014 módulos en 28 min sin errores, con 10,2 GB de RAM. El límite es el disco: ~160 GB si se borran los `setup.json` |
| [B1](experiments/B1/RESULTADOS.md) | ¿La prueba de Alpöge compila entera? | **Sí, en B1-b:** los 175 187 módulos, exit 0 y 0 líneas `error:`; H1 a H5 PASS. B1 se cortó el 28-nov en 160 830 módulos (sin errores) cuando WSL llegó a su tope de memoria, y B1-b lo terminó con 48 GB en 10,75 h. En total, unas 81 h y unos 109 GB. Compilar no es demostrar: los «créeme» escondidos los buscan TC017 a TC021 |
| [Nota de Alpöge](docs/alpoge/REVISION-remark.md) | ¿Qué afirma su nota y qué podemos comprobar? | 25 afirmaciones: 6 medidas y coinciden (A7 «sin suposiciones» y A12 «terminada» desde el 30-nov), 0 contradichas, 2 pendientes y 17 que no podemos comprobar. [Traducción no oficial](docs/alpoge/remark.es.md) |
| [Escenarios Gherkin](features/README.md) | ¿Cada resultado se puede leer como historia de usuario? | 232 escenarios en 26 archivos: 140 cumple, 17 sobrevive, 26 falla, 3 bloqueado, 21 pendiente, 8 medición y 17 no comprobable |
| [Páginas para niños](site/index.html) | ¿Se puede explicar a un niño de primaria? | 9 páginas (portada y 8 estaciones) en español e inglés, con el paisaje zeta en 3D; 64 de 64 pruebas en Chromium ([revisión del 25-nov](site/pruebas/REVISION-2026-11-25.md)) |

**Guardián de recibos, cambio G1 (25-nov):** `python verificar.py` da OK en los 6 chequeos. Lo que por diseño no se versiona (binarios de Rust, tablas y salidas grandes) queda como aviso con su SHA-256. Los 4 recibos de TC009 cuyo script cambió después de correr se comprueban contra la versión que guarda git; sin git, como en un ZIP bajado de GitHub, esos 4 dan FALLA. Lo decidió Cristian, y el cambio se hizo con registro previo y trampas: [G1](experiments/G1/RESULTADOS.md). Ver también [FINDINGS.md](FINDINGS.md).

Corrección: hasta el 25-nov este README decía «Nada se ha corrido todavía», aunque A, B, B2 y C tenían resultados desde el 28-oct.
