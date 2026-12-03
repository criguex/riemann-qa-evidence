<h1 align="center">Riemann QA Evidence</h1>

<p align="center"><b>Una auditoría de QA de software de la evidencia sobre la hipótesis de Riemann y, sobre todo, de la prueba en Lean de Levent Alpöge (noviembre de 2026).</b><br>La matemática no es nuestra. Este repositorio revisa los enunciados, las compilaciones y los revisores, y registra cada paso para que cualquiera lo pueda repetir.</p>

<p align="center"><img src="docs/assets/escenas/cocinero.gif" width="600" alt="Dibujo animado: un cocinero pone sal a propósito en 10 galletas y dos catadores las prueban; 3 de las 10 se les escapan a los dos"></p>

<p align="center"><sub><b>Revisamos a los revisores.</b> El cocinero pone sal a propósito en 10 galletas, y dos catadores las prueban. En la prueba <a href="experiments/TC015/RESULTADOS.md">TC015</a>, los dos escáneres de texto dejaron pasar las mismas 3 de 10 trampas sembradas. Por eso se usan varios revisores distintos. Escena 5 de 6 para niños, dibujada por una IA (Claude) a pedido de Cristian Guerra. No dice si la prueba de Alpöge está bien o mal.</sub></p>

<table>
<tr>
<td width="50%" valign="top"><a href="site/prueba-gigante/index.html"><img src="docs/assets/portada/prueba-gigante.png" width="360" alt="Captura de la página ¿Cómo revisamos la prueba gigante?"></a><br><b><a href="site/prueba-gigante/index.html">¿Cómo revisamos la prueba gigante?</a></b><br>Una página para curiosos desde los 10 años: cada paso, lo que sabemos y lo que todavía falta. <sub><a href="site/giant-proof/index.html">In English</a></sub></td>
<td width="50%" valign="top"><a href="docs/3d/auditoria-alpoge/auditoria-alpoge.html"><img src="docs/assets/portada/audit-3d-es.png" width="360" alt="Captura de la figura 3D: siete estaciones en una línea, una por pregunta"></a><br><b><a href="docs/3d/auditoria-alpoge/auditoria-alpoge.html">La auditoría en 3D</a></b><br>Siete estaciones, una por pregunta, cada una con su máquina. Las dos revisiones que no cupieron en la memoria las respondió con-leche, otro profe que lee la prueba sin hacer la copia gigante; lo que falta sale con ⏸, no con ✓. <sub><a href="docs/3d/auditoria-alpoge/alpoge-audit.html">In English</a> · <a href="docs/3d/auditoria-alpoge/LEEME.md">cómo se hizo</a></sub></td>
</tr>
</table>

<sub>Capturas de las páginas. En GitHub, el enlace a un <code>.html</code> abre su código: baja el repositorio y abre el archivo en un navegador. La figura 3D es un solo archivo que abre desde el disco; las páginas para niños se abren como se explica en <a href="#para-niños-las-estaciones">las estaciones</a>.</sub>

<p align="center"><a href="README.md">Read in English</a> · <a href="docs/HALLAZGOS.md">Hallazgos en lenguaje claro</a> · <a href="CLAIMS.md">Cada afirmación con su límite</a> · <a href="docs/GLOSSARY.es.md">Glosario</a> · <a href="docs/REPRODUCE.es.md">Cómo reproducirlo</a> · <a href="docs/README.es.md">Mapa de la documentación</a></p>

Por **Cristian Guerra Gómez**, QA Automation, Medellín, Colombia · [ORCID 0009-0001-7189-5214](https://orcid.org/0009-0001-7189-5214) · [@criguex](https://github.com/criguex)

## En un minuto

El 20 de noviembre de 2026, Levent Alpöge (Anthropic), trabajando con Claude, publicó una nota de 4 páginas y un archivo de Lean 4 con lo que la nota presenta como una prueba de la hipótesis de Riemann y de la hipótesis generalizada para las funciones L de Dirichlet ([contexto](docs/CONTEXTO-ALPOGE.md)). El archivo tiene 175 187 archivos `.lean` y 17 374 215 líneas, y se compila con Lean v4.33.1 y Mathlib `0df444a`.

Soy probador de software, no matemático. Revisé esa prueba como revisaría una versión importante de un software:

- comprobar que el enunciado en Lean es la hipótesis de Riemann de verdad, y que cada símbolo hace trabajo;
- compilar la prueba entera desde el archivo publicado;
- recalcular qué axiomas usa, sin confiar en las listas que guarda Lean;
- esconder trampas a propósito y ver qué revisores las atrapan;
- registrar cada predicción antes de correr (registro previo) y guardar cada comando, versión, hash y código de salida, también mis propios errores.

Antes de la prueba de Alpöge, el proyecto ya había comparado el enunciado formal con el texto del Instituto Clay y había recalculado el primer millón de ceros de la función zeta ([todas las pruebas](#todas-las-pruebas-hasta-ahora)).

**De un vistazo, al 2026-12-03** (detalle en [Qué se revisó](#qué-se-revisó)):

| Medido, y coincide | Todavía falta |
| --- | --- |
| El enunciado es la hipótesis de Riemann de verdad (TC018, TC023) | Comparator, nanoda y lean4lean sobre `Main`, en nuestra máquina: sin veredicto, no cupieron en la memoria (TC019-b2, TC021) |
| La prueba compila entera: 175 187 módulos, exit 0 (B1-b) | Que personas que no seamos nosotros repitan *nuestras* corridas (la prueba misma ya la verificó la comunidad: ver la nota de abajo) |
| Solo los tres axiomas estándar (TC017-c) | |
| Comparator mata 8 de 8 trampas sembradas (TC019-a) | |
| Una trampa honda se ve con dos guardianes juntos (TC020) | |
| Otro revisor, con-leche, acepta los 5 teoremas de `Main`: 1 468 414 declaraciones (TC021-c2) | |
| con-leche confirma que `Main` demuestra exactamente los 5 enunciados, y rechaza un enunciado cambiado (TC021-c3) | |

> [!NOTE]
> **La comunidad de Lean verificó esta prueba primero.** Entre el 20 y el 24 de noviembre de 2026, las comunidades de Lean y Mathlib revisaron la prueba de Alpöge con muchas más máquinas y revisores que los nuestros: el kernel de Lean, comparator, nanoda, lean4lean, con-leche y con-ron con `--compare`, con-agua y varios revisores independientes, además de formas equivalentes de RH y GRH. El 21 de noviembre publicaron una [declaración conjunta](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) que certifica el enunciado y la prueba. El resumen está en [math.mit.edu/~drew/grh](https://math.mit.edu/~drew/grh/) y la discusión, en el [Zulip de Lean](https://leanprover.zulipchat.com/#narrow/channel/658556-Riemann-Hypothesis/topic/Discussion.3A.20Alp.C3.B6ge.20Proves.20the.20Riemann.20Hypothesis/near/642355040).
> Nuestras corridas vinieron después, en una sola máquina de casa (12 hilos, 40 GB de RAM), desde nuestra propia build, y coinciden. Lo que aporta este repositorio no es un veredicto nuevo sino un **método de pruebas de software**: casos registrados antes de correrlos, con predicciones; trampas sembradas para probar a los guardianes; recibos sellados que cualquiera puede recalcular; y nuestros propios errores, escritos.

> [!IMPORTANT]
> **Qué no es.**
>
> - **No demuestra ni refuta la hipótesis de Riemann**, ni reclama ningún resultado del Premio del Milenio. No juzga las matemáticas de la nota de Alpöge: solo separa lo que medimos, lo que falta y lo que no podemos comprobar ([revisión de la nota](docs/alpoge/REVISION-remark.md)).
> - **No es una revisión independiente.** Las pruebas las diseñaron, escribieron y corrieron asistentes de IA (Claude Code, de Anthropic) a pedido de Cristian Guerra. Ningún matemático ha revisado este trabajo.
> - **Compilar no es demostrar.** En este mismo repositorio, `sorry` y teoremas de tipo `False` compilaron con exit 0.

## Explicado para alguien de 10 años

### Quién hace esto

Cristian Guerra Gómez, con un asistente de IA. Cristian es probador de software: su trabajo es buscar errores en los programas antes de que los use la gente. No es matemático.

La IA es Claude, la misma que ayudó a Levent Alpöge, el matemático que hizo la prueba (abajo te contamos). Por eso esta no es una revisión independiente: hace falta que otras personas lo repitan.

### La regla

Un número es primo si no puedes ordenarlo en 2 o más filas iguales, con 2 o más cosas en cada fila. Con 6 galletas sí puedes: 2 filas de 3. Con 7 no. El 1 no cuenta como primo. Los primeros primos son 2, 3, 5, 7, 11… En 1859, el matemático Bernhard Riemann escribió una regla que dice cómo están repartidos los primos. Las computadoras ya revisaron billones de casos y en todos se cumple.

Pero revisar muchos casos no es demostrar: una regla puede acertar 40 veces seguidas y fallar en la siguiente. Por eso la regla todavía se llama *hipótesis*: una idea que parece verdad, pero que nadie ha demostrado.

### Los ceros

La regla de Riemann habla de la función zeta. La función zeta es como una máquina: le das un número y te devuelve otro. Los «ceros» son los números a los que la máquina les responde 0. No son el número 0. Los números que se le dan a esta máquina son especiales: cada uno está hecho de dos números, como la calle y la carrera de una dirección en Medellín. Por eso se pueden dibujar como puntos en un mapa.

La regla de Riemann dice dónde están los ceros: todos los importantes, en una misma línea, la línea del ½ (hay otros ceros fáciles, en −2, −4, −6…, que no cuentan). La línea del ½ son todos los puntos de la «calle ½». Y saber dónde están los ceros dice cómo se reparten los primos. Lo puedes ver en las estaciones [La música de los primos](site/musica.html) y [El paisaje zeta](site/paisaje.html), donde la línea del ½ es una cuerda roja.

### Qué hizo Alpöge

En noviembre de 2026, el matemático Levent Alpöge, con ayuda de una IA, escribió una prueba gigante de la regla en Lean. Aquí «prueba» no es un examen: es una explicación, paso a paso, de por qué algo es verdad. También se le dice demostración. Lean es un lenguaje que una computadora puede revisar paso por paso. La prueba tiene 175 187 archivos y más de 17 millones de líneas.

Nadie puede leer tanto, así que hay que confiar en la computadora que la revisa. El archivo final, `Main.lean`, tiene 12 líneas y 5 teoremas. En Lean, `theorem` (teorema) es la palabra con la que se escribe una frase junto con su prueba. El primero de los 5 es la hipótesis de Riemann. Que Alpöge la escriba como teorema quiere decir que él dice que la demostró. Eso es justo lo que se está revisando.

### Qué hicimos nosotros

Revisamos a los revisores. Escondemos errores a propósito y miramos si los notan, como un cocinero que le pone sal de más a la sopa para ver si el que la prueba se da cuenta. Los errores son nuestros y van en copias o en tareas nuestras: no es que sospechemos de Alpöge. También preguntamos: ¿la regla que revisó la computadora es de verdad la misma que escribió Riemann?

### Cuatro ideas que ayudan

| Palabra | A qué se parece |
| --- | --- |
| **Compilar** | es como revisar que la tarea esté completa y se pueda leer. No quiere decir que las respuestas estén bien. |
| **El kernel** | es el profesor que revisa cada paso, uno por uno. Si el profesor dice que sí, cada paso sale del anterior. |
| **Un axioma** | es un «créeme»: algo que la prueba usa sin demostrarlo. Unos pocos están permitidos. Uno extra escondido sería hacer trampa. |
| **`sorry`** | es un espacio en blanco en la tarea. En inglés, «sorry» quiere decir «perdón», como quien dice «perdón, esta parte no la hice». Una prueba con un `sorry` no está terminada. |

**Hasta ahora:** el enunciado (la frase exacta que la prueba promete demostrar) es la regla de verdad. La prueba compila entera y usa solo los tres «créeme» permitidos.

### Lo que falta

Faltan dos revisiones. Una es Comparator, un programa que mira que la respuesta sea a la pregunta exacta. Comparator llama a dos profes: el de Lean y nanoda. La otra revisión les da la prueba directamente a 3 profes: nanoda, lean4lean y el de Lean. Las dos necesitan más memoria de la que tiene nuestra computadora.

¿Para qué, si el profe de Lean ya dijo que sí al compilar? Porque el profe de Lean también es un programa, y podría tener un error. O alguien podría colar una hoja sin que la mire (un truco que en Lean se llama `skipKernelTC`). Si otros profes, que aprendieron distinto, dicen lo mismo, es más difícil que todos se equivoquen en lo mismo. Ninguna de las dos revisiones que faltan cupo en la memoria.

### La memoria

La memoria no es el espacio para fotos del celular: es la mesa donde la computadora trabaja en este momento. Nuestra computadora grande, war, tiene 64 GB de memoria (un GB es una medida de cuánto cabe). A la parte donde corre Lean le dejamos 40 GB: esa es la mesa. ¿Por qué no los 64? Porque Windows, que maneja la computadora, también necesita su parte. Si se queda sin ella, se corta la conexión con la que le damos órdenes a war desde otra computadora. Si la mesa se llena, guarda cosas en el piso (el disco, donde se guardan cosas como las fotos), y todo va muy lento. En war, el piso presta otros 64 GB.

### En resumen

Todo lo que pudimos medir coincide con lo que dice Alpöge. Pero faltan revisiones importantes. Por eso todavía no sabemos si la prueba está bien, ni si está mal.

Más preguntas, con respuestas cortas: [Las preguntas que haría un niño de 10 años](site/prueba-gigante/index.html#preguntas). Las hizo una IA haciendo de niño, no un niño de verdad.

## Escenas para niños

Seis dibujos animados de 12 segundos, en bucle, para niños de primaria. Cada uno responde una pregunta de niño y dice el concepto en una frase al final. Las páginas están en [`site/escenas/`](site/escenas/index.html) (español) y [`site/escenas/en/`](site/escenas/en/index.html) (inglés), funcionan sin internet y respetan el modo oscuro y «menos movimiento». Las cifras salen de archivos del repo, con la ruta en un comentario de cada página. No dicen si la prueba de Alpöge está bien o mal: todavía se está revisando. Dibujos hechos por una IA (Claude) a pedido de Cristian Guerra; no reemplazan a matemáticos de verdad.

<table>
<tr>
<td width="50%" valign="top"><img src="docs/assets/escenas/galletas.gif" width="360" alt="Las galletas que no se dejan repartir"><br><b>1. «¿Qué es un número primo?»</b> Las galletas que no se dejan repartir.<br><sub><a href="site/escenas/galletas.html">Página</a> · <a href="site/escenas/en/galletas.html">en inglés</a> · <a href="docs/assets/escenas/galletas.mp4">MP4</a></sub></td>
<td width="50%" valign="top"><img src="docs/assets/escenas/monedas.gif" width="360" alt="La moneda bien balanceada (simulación, no son datos de primos)"><br><b>2. «¿Qué dice la regla de Riemann?»</b> La moneda bien balanceada (simulación, no son datos de primos).<br><sub><a href="site/escenas/monedas.html">Página</a> · <a href="site/escenas/en/monedas.html">en inglés</a> · <a href="docs/assets/escenas/monedas.mp4">MP4</a></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="docs/assets/escenas/equilibristas.gif" width="360" alt="Los equilibristas de la cuerda ½"><br><b>3. «¿Qué son los ceros, y por qué en ½?»</b> Los equilibristas de la cuerda ½.<br><sub><a href="site/escenas/equilibristas.html">Página</a> · <a href="site/escenas/en/equilibristas.html">en inglés</a> · <a href="docs/assets/escenas/equilibristas.mp4">MP4</a></sub></td>
<td width="50%" valign="top"><img src="docs/assets/escenas/dominos.gif" width="360" alt="La fila de dominós de Lean"><br><b>4. «¿Cómo revisa la computadora una demostración?»</b> La fila de dominós de Lean.<br><sub><a href="site/escenas/dominos.html">Página</a> · <a href="site/escenas/en/dominos.html">en inglés</a> · <a href="docs/assets/escenas/dominos.mp4">MP4</a></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="docs/assets/escenas/cocinero.gif" width="360" alt="El cocinero que pone sal a propósito (TC015: 3 de 10 trampas se escaparon)"><br><b>5. «¿Cómo sabemos que los revisores no se duermen?»</b> El cocinero que pone sal a propósito (TC015: 3 de 10 trampas se escaparon).<br><sub><a href="site/escenas/cocinero.html">Página</a> · <a href="site/escenas/en/cocinero.html">en inglés</a> · <a href="docs/assets/escenas/cocinero.mp4">MP4</a></sub></td>
<td width="50%" valign="top"><img src="docs/assets/escenas/demostrado.gif" width="360" alt="El semáforo de la prueba gigante: la pregunta y las 175 187 piezas, comprobadas; la idea de fondo, para personas"><br><b>6. «¿Entonces ya está demostrado?»</b> El semáforo de la prueba gigante: la pregunta está bien escrita; las 175 187 piezas compilan sin errores (B1-b); solo usa los 3 «créeme» de siempre (TC017-c); y otro revisor, con-leche, la aceptó (TC021-c2 y TC021-c3). Si la idea de fondo es correcta lo dicen matemáticos. Al día el 3-dic.<br><sub><a href="site/escenas/demostrado.html">Página</a> · <a href="site/escenas/en/demostrado.html">en inglés</a> · <a href="docs/assets/escenas/demostrado.mp4">MP4</a></sub></td>
</tr>
</table>

## Para niños: las estaciones

Nueve páginas para niños de primaria, en español y en inglés, en [`site/`](site/). Cada GIF muestra la página funcionando. En GitHub, el enlace al `.html` abre el código, no la página: para jugar con ella hay que bajar el repo y abrir `site/` con un servidor (`cd site && python3 -m http.server`), porque las páginas leen sus datos de `site/datos/`.

<table>
<tr>
<td width="50%" valign="top"><img src="docs/assets/ninos/index.gif" width="300" alt="Portada: la página en movimiento"><br><b><a href="site/index.html">Portada</a></b><br>Los ceros, como puntos amarillos en fila sobre una cuerda roja, y el mapa de las 8 estaciones.</td>
<td width="50%" valign="top"><img src="docs/assets/ninos/primos.gif" width="300" alt="Los primos: la página en movimiento"><br><b><a href="site/primos.html">1 · Los primos</a></b><br>Tachas los números que se pueden ordenar en 2 o más filas iguales, y quedan los primos.</td>
</tr>
<tr>
<td width="50%" valign="top"><img src="docs/assets/ninos/musica.gif" width="300" alt="La música de los primos: la página en movimiento"><br><b><a href="site/musica.html">2 · La música de los primos</a></b><br>Sumas ondas, una por cada cero, y una rampa se vuelve escalera.</td>
<td width="50%" valign="top"><img src="docs/assets/ninos/paisaje.gif" width="300" alt="El paisaje zeta: la página en movimiento"><br><b><a href="site/paisaje.html">3 · El paisaje zeta en 3D</a></b><br>Giras un paisaje de montañas y pozos. Los pozos están sobre la cuerda roja.</td>
</tr>
<tr>
<td width="50%" valign="top"><img src="docs/assets/ninos/guardianes.gif" width="300" alt="Los guardianes: la página en movimiento"><br><b><a href="site/guardianes.html">4 · Los guardianes</a></b><br>Rompemos el contador a propósito, y miras si el guardián grita o se queda dormido.</td>
<td width="50%" valign="top"><img src="docs/assets/ninos/huella.gif" width="300" alt="La huella: la página en movimiento"><br><b><a href="site/huella.html">5 · La huella digital</a></b><br>Escribes una frase, cambias una letra y la huella cambia casi toda.</td>
</tr>
<tr>
<td width="50%" valign="top"><img src="docs/assets/ninos/candados.gif" width="300" alt="Los candados: la página en movimiento"><br><b><a href="site/candados.html">6 · Candados de primos</a></b><br>Cierras un mensaje con dos primos, y un espía abre el candado si los primos se parecen.</td>
<td width="50%" valign="top"><img src="docs/assets/ninos/demostrado.gif" width="300" alt="¿Está demostrado?: la página en movimiento"><br><b><a href="site/demostrado.html">7 · ¿Está demostrado?</a></b><br>Una regla acierta 40 veces seguidas y falla en la siguiente. Revisar muchas veces no es demostrar.</td>
</tr>
<tr>
<td width="50%" valign="top"><img src="docs/assets/ninos/revisores.gif" width="300" alt="La prueba gigante: la página en movimiento"><br><b><a href="site/revisores.html">8 · La prueba gigante</a></b><br>Cambias ½ por ⅓ en la demostración de Alpöge: un guardián se queda callado y el otro grita.</td>
<td width="50%" valign="top"><b>La prueba gigante, explicada para niños:</b> <a href="site/prueba-gigante/index.html"><code>site/prueba-gigante/</code></a> (español) y <a href="site/giant-proof/index.html"><code>site/giant-proof/</code></a> (inglés), con <a href="site/prueba-gigante/index.html#preguntas">las preguntas que haría un niño de 10 años</a> (las hizo una IA haciendo de niño).</td>
</tr>
</table>

## Qué se revisó

Estado al 2026-12-02. El detalle está en [docs/HALLAZGOS.md](docs/HALLAZGOS.md).

| Pregunta | Respuesta |
| --- | --- |
| ¿El enunciado de Alpöge es la hipótesis de Riemann de verdad? | Sí. La regla que revisó la computadora es la regla de verdad.<br><br>**Respuesta técnica:** **Sí.** TC018: 14 de 14 como se predijo; cada símbolo del enunciado hace trabajo, menos una cláusula que sobra (demostrado en Lean, TC018-m3). TC023: 16 de 16 como se predijo; el `riemannZeta` de Mathlib es la única continuación derivable de la serie (demostrado en Lean).<br>→ [TC018](experiments/TC018/RESULTADOS.md), [TC018-m3](experiments/TC018-m3/RESULTADOS.md), [TC023](experiments/TC023/RESULTADOS.md) |
| ¿La prueba compila entera? | Sí: la tarea está completa y se puede leer, pero eso no quiere decir que esté bien. La primera vez se cortó; la segunda, con una mesa más grande (48 GB de memoria), terminó, pero con 48 a Windows le quedaba muy poco y la conexión con war se cortaba a ratos; por eso volvimos a 40.<br><br>**Respuesta técnica:** **Sí, en B1-b.** Los 175 187 módulos, exit 0 y 0 líneas `error:`, con Lean 4.33.1 y la caché oficial de Mathlib. B1 se cortó el 28-nov, muy probablemente porque WSL llegó a su tope de memoria, y B1-b lo terminó en 10,75 h. En total, unas 81 h y 109 GB.<br>→ [B1](experiments/B1/RESULTADOS.md) |
| ¿Usa solo los axiomas estándar? | Sí. Usa solo los tres «créeme» permitidos, y ningún espacio en blanco.<br><br>**Respuesta técnica:** **Sí (TC017-c).** Los 5 teoremas de `Main` usan solo `propext`, `Classical.choice` y `Quot.sound`, por `#print axioms` y recalculado desde las pruebas. Ninguna de las 1 905 921 constantes del proyecto declara un axioma ni depende de otro; nada depende de `sorryAx`.<br>→ [TC017](experiments/TC017/RESULTADOS.md) |
| ¿Comparator atrapa las trampas que sembramos? | Sí. Atrapó los 8 errores escondidos y dejó pasar la respuesta honesta.<br><br>**Respuesta técnica:** **Sí (TC019-a).** 9 de 9 como se predijo, en la Mac mini y sin sandbox: mató las 8 trampas, también el enunciado debilitado con el mismo nombre y `notation "RiemannHypothesis" => True`, y aceptó el control.<br>→ [TC019](experiments/TC019/RESULTADOS.md) |
| ¿`Main` demuestra exactamente el enunciado? | **Sí, según con-leche.** Comparamos la pregunta oficial con la respuesta de Alpöge, palabra por palabra, y coinciden; cuando cambiamos un número de la pregunta, con-leche lo notó. Comparator, que hace lo mismo, se quedó sin memoria antes de responder.<br><br>**Respuesta técnica:** **con-leche `--compare` acepta (TC021-c3):** «5 axioms justified by the solution Main (2660201 declarations accepted)», y rechaza el mutante M1 (`1 / 2` → `1 / 3`). → [TC021-c3](experiments/TC021-c/RESULTADOS-c3.md), [hallazgo 17](docs/HALLAZGOS.md#17-main-demuestra-exactamente-los-5-enunciados-con-leche-compara-el-desafío-con-la-solución-tc021-c3-3-dic). **Comparator: sin veredicto (TC019-b2).** Comparator guarda el export como texto en memoria; con 23,04 GB exportados y sin terminar llenó 64 GB de swap, y la corrida se paró a las 3,1 h. Es un límite de memoria, no un rechazo.<br>→ [TC019](experiments/TC019/RESULTADOS.md), [hallazgo 12](docs/HALLAZGOS.md#12-comparator-no-puede-revisar-main-en-war-el-export-no-cabe-en-memoria-tc019-b-y-tc019-b2-30-nov) |
| ¿Kernels independientes la aceptan? | **Uno sí.** Otro profe, con-leche, que lee la prueba sin hacer la copia gigante, la revisó entera y la aceptó. Los otros tres profes pasaron un examen chiquito, pero la copia de la prueba gigante no les cupo en la memoria.<br><br>**Respuesta técnica:** **con-leche acepta los 5 teoremas de `Main` (TC021-c2):** código 0, 1 468 414 declaraciones, 35 min 46 s; antes, en los controles, rechazó un mutante y una declaración que se saltó el kernel. → [TC021-c2](experiments/TC021-c/RESULTADOS-c2.md), [hallazgo 16](docs/HALLAZGOS.md#16-otro-revisor-acepta-la-prueba-de-alpöge-con-leche-revisa-los-5-teoremas-de-main-tc021-c2-3-dic). **Sin veredicto con los otros tres (TC021).** K0 vale: nanoda, lean4lean y el kernel de Lean aceptan un teorema bien tipado y rechazan uno mutado. El export de `Main` se atasca en 23 040 806 912 bytes, cuando la tabla de lean4export tiene que duplicarse en 402 653 184 expresiones.<br>→ [TC021](experiments/TC021/RESULTADOS.md), [hallazgo 13](docs/HALLAZGOS.md#13-el-export-de-main-no-cabe-en-war-lean4export-se-atasca-a-los-23-gb-tc021-1-dic) |
| ¿Una trampa escondida en el fondo de la prueba se vería? | Escondimos trampas nuestras en una copia, en una pieza honda. El teorema final necesita esa pieza, pero no usa la trampa ([la maleta](site/prueba-gigante/index.html#paso-5)). Mirar solo los «créeme» del teorema final no ve ninguna. Hacen falta dos revisiones: buscar «créeme» en todas las piezas, y que el profe vuelva a revisar todo desde cero.<br><br>**Respuesta técnica:** **TC020: 21 de 21 como se predijo.** `#print axioms` de los 5 teoremas no ve ninguna de las 3 trampas; `axiomas-entorno-c` (todo el entorno) ve los dos axiomas sembrados (T1, T2); `leanchecker` ve la declaración que se saltó el kernel (T3). Ningún guardián solo ve las 3; esos dos juntos, sí. T3 se repitió como TC020-c (la primera versión quitaba una línea de `BuildAid/D1.lean` que el build necesita).<br>→ [TC020](experiments/TC020/RESULTADOS.md) |
| ¿Qué afirma la nota de Alpöge que podamos comprobar? | Separamos sus frases en «medido», «falta» y «no lo podemos comprobar».<br><br>**Respuesta técnica:** 25 afirmaciones: 6 medidas y coinciden, 0 contradichas, 2 pendientes y 17 que no podemos comprobar.<br>→ [Revisión de la nota](docs/alpoge/REVISION-remark.md) |
| ¿`RiemannHypothesis` de Mathlib es el enunciado del Instituto Clay? | Sí. Dos formas de escribir la regla dicen lo mismo.<br><br>**Respuesta técnica:** **Sí (TC001).** La fórmula del plan y la frase 5 del texto de Clay equivalen a `RiemannHypothesis` de Mathlib v4.36.0, con solo los axiomas estándar. Nadie independiente revisó la transcripción.<br>→ [TC001](experiments/TC001/RESULTADOS.md) |
| ¿El primer millón de ceros coincide con la tabla de Odlyzko? | Sí. Dos calculadoras, una de ellas hecha por nosotros, encontraron los mismos ceros que la tabla publicada.<br><br>**Respuesta técnica:** **Sí.** Los ceros 1 a 10⁶ con FLINT: 0 fallos, diferencia máxima 3,03·10⁻⁹ (TC003, TC003C). Un motor propio sin FLINT: 999 351 ceros de t = 1000 al cero 10⁶, a ≤ 5·10⁻⁹ (TC003B, TC003D).<br>→ [TC003C](experiments/TC003C/RESULTADOS.md), [TC003D](experiments/TC003D/RESULTADOS.md) |

Hasta ahora **nada contradice** la nota de Alpöge. Para terminar las revisiones de `Main` hace falta más memoria (más para WSL o una máquina más grande), o un lean4export que cree su tabla del tamaño final desde el principio.

## Compruébalo tú

1. Instala [Python](https://www.python.org/downloads/) 3.9 o más reciente. No hace falta ningún otro paquete.
2. Clona este repositorio con git (sin git, 4 recibos de TC009 dan FALLA; ver [REPRODUCE](docs/REPRODUCE.es.md)).
3. Desde la carpeta del repositorio, corre:

   ```sh
   python3 verificar.py
   ```

   Hace seis chequeos (listas SHA-256, recibos, la raíz de Merkle, σ(5040), los 27 fallos de Robin hasta 5040 y el par de Lehmer), imprime OK o FALLA en cada uno y da una **huella** corta. Si tu huella coincide con la de otra persona para la misma versión de los datos, a las dos les dio exactamente lo mismo.

Qué hace cada chequeo, qué resultados solo se verifican por hash, cómo se corrió lo pesado en war y el estado actual de los chequeos en esta rama están en [docs/REPRODUCE.es.md](docs/REPRODUCE.es.md).

## Todas las pruebas hasta ahora

El 25-nov se ejecutó el [plan externo v1.0](plan-externo/v1.0/riemann_hypothesis_test_suite.md), después de corregirlo con su [revisión](plan-externo/v1.0/REVISION.md). Lo hicieron 7 agentes de IA en paralelo, cada uno con registro previo, controles, mutantes y recibos. Después vinieron las pruebas sobre la prueba de Alpöge. La matriz requisito por requisito está en [TRAZABILIDAD.md](TRAZABILIDAD.md); cada afirmación con su límite, en [CLAIMS.md](CLAIMS.md); los errores, en [FINDINGS.md](FINDINGS.md).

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
| [G2](experiments/G2/RESULTADOS.md) | ¿El guardián acepta listas de hashes ajenas y corridas repetidas sin dejar pasar trampas? | Sí, en G2-c: 7 de 7 casos como se predijo. G2 y G2-b se cayeron y quedan registradas. `verificar.py` dio 6 de 6 |
| [TC013](experiments/TC013/RESULTADOS.md) | ¿Los guardianes del espejo tamnd ven cambios a la prueba de Alpöge? | Cada uno deja pasar 2 de 6 mutantes (½ → ⅓ le pasa a `verify-source.sh`); el nuestro mata los 6; 21 de 21 predicciones |
| [TC014](experiments/TC014/RESULTADOS.md) | ¿Cuadran las cifras publicadas y sobra algún módulo? | 175 187 archivos, 17 374 215 líneas y 1 061 425 declaraciones; no sobra ningún módulo: esa predicción falló |
| [TC015](experiments/TC015/RESULTADOS.md) | ¿Los escáneres de texto ven los atajos sembrados? | Los dos dejan pasar 3 de 10 trampas en común, y el de tamnd una más; 22 de 22 predicciones |
| [TC016](experiments/TC016/RESULTADOS.md) | ¿El kernel de Lean 4.33.1 trae los parches de solidez? | Sí: la misma huella que 4.34.x. Los cambios posteriores no son de solidez, según su título (sin confirmar) |
| [TC018](experiments/TC018/RESULTADOS.md) | ¿Cada símbolo del enunciado de Alpöge hace trabajo? | 14 de 14 como se predijo, en TC018-b (TC018 se cayó en el resumen: F10). `(χ ≠ 1 ∨ s ≠ 1)` sobra: el valor basura `LFunction 1 1` nunca es 0, demostrado en Lean para todo N en [TC018-m3](experiments/TC018-m3/RESULTADOS.md) |
| [TC023](experiments/TC023/RESULTADOS.md) | ¿El `riemannZeta` de Mathlib que usa Alpöge es la zeta clásica? | 16 de 16 como se predijo: es la única continuación derivable de la serie (demostrado en Lean). Un error de 10⁻¹⁰ en la tabla sobrevive, como se predijo |
| [TC022a](experiments/TC022a/RESULTADOS.md) | ¿La caché oficial de Mathlib es lo mismo que compilar Mathlib desde la fuente? | Los 8 691 `.olean` públicos son idénticos byte a byte y `#print axioms` da lo mismo; difieren 10 `.olean.private` y 11 `.ilean` (lemas auxiliares privados con otra numeración). El build local es determinista y la diferencia viene del lado de la caché: no es la plataforma (ver TC022a-L) |
| [TC022a-L](experiments/TC022a-L/RESULTADOS.md) | ¿Esos 11 módulos, elaborados en Linux x86_64, salen iguales a la caché o a la Mac mini? | **Iguales a la Mac mini**, byte a byte y 2 de 2 veces, y distintos de la caché (se predijo lo contrario, con 0,55). La diferencia no es de plataforma: es algo de cómo se armó la caché, fuera de lo que registra Lake. [Video](evidence/TC022a-L/video/TC022a-L.mp4) |
| [TC017](experiments/TC017/RESULTADOS.md) | ¿La prueba de Alpöge usa solo los tres axiomas estándar? | **Sí (TC017-c, war, sobre B1-b):** los 5 teoremas de `Main` usan solo `propext`, `Classical.choice` y `Quot.sound`, por `#print axioms` y recalculado desde las pruebas; ninguna de las 1 905 921 constantes del proyecto declara un axioma ni depende de otro, y nada depende de `sorryAx`. H1 a H5 como se predijo; H7 falla: el guardián de TC011, sin las opciones del lakefile, no compila su copia de `CutMainCpt.lean` y ve `sorryAx` que la prueba no tiene (con las opciones, limpio). Hicieron falta tres corridas por dos cuellos de la herramienta (F22, F23). En la Mac mini, H6 falla por la regla (un auxiliar privado). [Video de la Mac mini](evidence/TC017-macmini-b/video/TC017-macmini-b.mp4) |
| [TC019](experiments/TC019/RESULTADOS.md) | ¿Comparator atrapa las trampas que se nos escaparon, y acepta `Main`? | TC019-a: 9 de 9 como se predijo, sin sandbox: mata las 8 trampas (también el enunciado debilitado con el mismo nombre y `notation "RiemannHypothesis" => True`) y acepta el control. [Video](evidence/TC019-a/video/TC019-a.mp4). Contra `Main`, **sin veredicto**: TC019-b no corrió Comparator (F25) y en TC019-b2 el export pasó de 23,04 GB sin terminar y llenó el swap |
| [TC021](experiments/TC021/RESULTADOS.md) | ¿Kernels que no compilaron la prueba la aceptan? | K0 vale (los tres kernels responden). **Sin veredicto sobre `Main`**: lean4export se atasca en 23 040 806 912 bytes, cuando su tabla tiene que duplicarse en 402 653 184 expresiones con todo en swap; parado a las 3 h 16 min con acuerdo de Cristian |
| [TC021-c3](experiments/TC021-c/RESULTADOS-c3.md) | ¿`Main` demuestra exactamente los enunciados del desafío? (TC019-c) | **Sí: con-leche `--compare` acepta** (5 de 5 teoremas justificados, 2 660 201 declaraciones de la solución) y **rechaza el mutante M1**. 4 de 4 como se predijo |
| [TC021-c2](experiments/TC021-c/RESULTADOS-c2.md) | ¿Otro revisor, que lee los `.olean` sin export, la acepta? | **Sí: con-leche acepta los 5 teoremas de `Main`** (1 468 414 declaraciones, código 0) y en los controles rechaza el mutante y la trampa sin kernel. La comparación con el enunciado (CMP) se frenó al 72 % por disco: sin veredicto |
| [TC020](experiments/TC020/RESULTADOS.md) | ¿Una trampa sembrada en el fondo del cierre de `Main` se vería? | 21 de 21 en las tres trampas. `#print axioms` del teorema final no ve ninguna; `axiomas-entorno-c` y `leanchecker` juntos ven las 3 |
| [TC024](experiments/TC024/RESULTADOS.md) | ¿Qué tan difícil es des-multiplicar un candado RSA? | Multiplicar p × q de 1024 bits tarda unos microsegundos; des-multiplicar crece explosivamente (tentativa hasta 60 bits, ρ hasta 108, FLINT hasta 250 en los topes). Extrapolado a 2048 bits: más que la edad del universo con nuestros métodos en un núcleo. Los candados mal hechos (p = q, p y q cercanos, p − 1 liso, un primo chico) se abren en segundos; el guardián G1 de TC009 deja pasar dos. El candado de la página no falla con lo que la interfaz permite; con entradas que no permite fallaba, y desde TC024-d las rechaza con aviso (69 de 69 como se predijo). [Video](evidence/TC024/video/tc024-candados.mp4) |
| [TC025](experiments/TC025/RESULTADOS.md) | ¿Un guardián de claves ve los candados débiles que G1 deja pasar? | Sí: el guardián G3 (tamaño de p y q y \|p − q\| y mcd(p − 1, e) de FIPS 186-5, más la lisura de p − 1, que va más allá de FIPS) rechaza los cuatro candados mal hechos de TC024 y acepta 5000 claves buenas, 0 falsas alarmas, en 2,6 ms por clave. Deja pasar, como se predijo, un p − 1 casi liso y e = 3; 178 de 178 celdas como se predijo |
| [B0](experiments/B0/RESULTADOS.md) | ¿Cuánto cuesta compilar la prueba de Alpöge? | 2 014 módulos en 28 min sin errores, con 10,2 GB de RAM. El límite es el disco: ~160 GB si se borran los `setup.json` |
| [B1](experiments/B1/RESULTADOS.md) | ¿La prueba de Alpöge compila entera? | **Sí, en B1-b:** los 175 187 módulos, exit 0 y 0 líneas `error:`; H1 a H5 PASS. B1 se cortó el 28-nov en 160 830 módulos (sin errores), muy probablemente porque WSL llegó a su tope de memoria, y B1-b lo terminó con 48 GB en 10,75 h. En total, unas 81 h y unos 109 GB. Compilar no es demostrar: los «créeme» escondidos los buscan TC017 a TC021 |
| [Nota de Alpöge](docs/alpoge/REVISION-remark.md) | ¿Qué afirma su nota y qué podemos comprobar? | 25 afirmaciones: 6 medidas y coinciden (A7 «sin suposiciones» y A12 «terminada» desde el 30-nov), 0 contradichas, 2 pendientes y 17 que no podemos comprobar. [Traducción no oficial](docs/alpoge/remark.es.md) |
| [Escenarios Gherkin](features/README.md) | ¿Cada resultado se puede leer como historia de usuario? | 232 escenarios en 26 archivos: 140 cumple, 17 sobrevive, 26 falla, 3 bloqueado, 21 pendiente, 8 medición y 17 no comprobable (cifras de `features/README.md`, que todavía muestra TC019-b, TC020 y TC021 como pendientes) |
| [Páginas para niños](site/index.html) | ¿Se puede explicar a un niño de primaria? | 9 páginas (portada y 8 estaciones) en español e inglés, con el paisaje zeta en 3D; 64 de 64 pruebas en Chromium ([revisión del 25-nov](site/pruebas/REVISION-2026-11-25.md)) |

**Guardián de recibos, cambio G1 (25-nov):** lo que por diseño no se versiona (binarios de Rust, tablas y salidas grandes) queda como aviso con su SHA-256. Los 4 recibos de TC009 cuyo script cambió después de correr se comprueban contra la versión que guarda git; sin git, como en un ZIP bajado de GitHub, esos 4 dan FALLA. Lo decidió Cristian, y el cambio se hizo con registro previo y trampas: [G1](experiments/G1/RESULTADOS.md). Ver también [FINDINGS.md](FINDINGS.md).

Corrección: hasta el 25-nov este README decía «Nada se ha corrido todavía», aunque A, B, B2 y C tenían resultados desde el 28-oct.

## Qué se audita

1. **El enunciado.** Que la definición formal en Lean (Mathlib) diga lo mismo que el texto oficial del Instituto Clay, con una prueba en Lean de que ambos enunciados son equivalentes. No se prueba la hipótesis; se prueba que los dos enunciados son el mismo problema.
2. **Los ceros verificados.** Recalcular con herramientas independientes y aritmética de intervalos una parte de los ceros ya verificados, y comparar con las tablas publicadas.
3. **Los verificadores.** Sembrar fallos en el código que cuenta ceros y en las pruebas, y comprobar si la verificación los detecta (WAR Paradigm: probar al que prueba).

El plan original está en [PLAN.md](PLAN.md). El método es el mismo del repositorio hermano [scientific-qa-evidence](https://github.com/criguex/scientific-qa-evidence): hipótesis registradas antes de correr, controles, intentos de refutación, reproducibilidad completa y errores propios publicados.

## Para saber más

| Si quieres… | Lee |
|---|---|
| Entender un término (kernel, axioma, Comparator, recibo, mutante…) | [Glosario](docs/GLOSSARY.es.md) |
| Leer lo que encontramos, en lenguaje claro | [docs/HALLAZGOS.md](docs/HALLAZGOS.md) |
| Revisar una afirmación contra su evidencia | [CLAIMS.md](CLAIMS.md) |
| Ver nuestros errores y las predicciones que fallaron | [FINDINGS.md](FINDINGS.md) |
| Seguir cada requisito hasta su prueba y su recibo | [TRAZABILIDAD.md](TRAZABILIDAD.md) |
| Saber qué publicó Alpöge y dónde podría fallar | [docs/CONTEXTO-ALPOGE.md](docs/CONTEXTO-ALPOGE.md) |
| Leer las pruebas como historias de usuario | [features/README.md](features/README.md) |
| Repetir los chequeos | [docs/REPRODUCE.es.md](docs/REPRODUCE.es.md) |
| Cambiar este repositorio | [CONTRIBUTING.es.md](CONTRIBUTING.es.md) |
| Encontrar cualquier archivo | [Mapa de la documentación](docs/README.es.md) |

**Español e inglés.** Este proyecto se escribió en español. Cada documento en español que le importa a un lector tiene al lado su versión en inglés como `*.en.md`; los que se escribieron primero en inglés tienen su versión en español como `*.es.md`. Si una traducción difiere de su original, vale el original. Los resultados de las pruebas (`experiments/*/RESULTADOS.md`), los registros previos (`prereg/`) y los escenarios Gherkin (`features/`) están solo en español.

## Autor, uso de IA y cita

- **Autor:** Cristian Guerra Gómez, Medellín, Colombia · [ORCID 0009-0001-7189-5214](https://orcid.org/0009-0001-7189-5214). Pidió este trabajo y tomó las decisiones que están en [FINDINGS.md](FINDINGS.md#decisiones-de-cristian-sobre-los-guardianes-25-nov).
- **Uso de IA:** asistentes de IA (Claude Code, de Anthropic) diseñaron, escribieron y corrieron las pruebas, redactaron los documentos e hicieron las páginas para niños, a pedido de Cristian. Cada resultado lo dice. Por eso nada de esto es una revisión ni una reproducción independiente.
- **Trabajo original:** Levent Alpöge, [remark.pdf](https://alpo.ge/remark.pdf) y el archivo de Lean en alpo.ge (hashes en [docs/CONTEXTO-ALPOGE.md](docs/CONTEXTO-ALPOGE.md)). Enunciado del problema: E. Bombieri, [Problems of the Millennium: the Riemann Hypothesis](https://www.claymath.org/wp-content/uploads/2022/05/riemann.pdf), Instituto Clay de Matemáticas.
- **Cómo citarlo:** ver [CITATION.cff](CITATION.cff). Todavía no tiene DOI.
- **Licencia:** el código (Python, Lean, shell, JavaScript y los flujos de GitHub) va con [Apache-2.0](LICENSE); los textos, datos, figuras, páginas, animaciones y videos, con [CC BY 4.0](LICENSE-CC-BY-4.0.txt). El material de terceros (la prueba de Alpöge, la tabla de Odlyzko, el texto de Clay y las herramientas citadas) conserva sus propios términos: ver [LICENSE_STATUS.es.md](LICENSE_STATUS.es.md).
