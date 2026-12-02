# Glosario

Las palabras que se usan en este repositorio. Cada término empieza con una frase que entiende alguien de 10 años, en cursiva, y después da la definición técnica. Traducción de [GLOSSARY.md](GLOSSARY.md); si difieren, vale el original en inglés.

## Las matemáticas

**Número primo.** *Un número es primo si no puedes ordenarlo en 2 o más filas iguales, con 2 o más cosas en cada fila. Con 6 galletas sí puedes: 2 filas de 3. Con 7 no. El 1 no cuenta como primo.* Un número entero mayor que 1 cuyos únicos divisores son 1 y él mismo.

**Demostración, prueba, demostrar.** *Aquí «prueba» no es un examen: es una explicación, paso a paso, de por qué algo es verdad.* Una cadena de pasos, cada uno permitido por las reglas, que va de hechos aceptados al enunciado. En Lean, un término cuyo tipo es el enunciado.

**Teorema.** *En Lean, `theorem` es la palabra con la que se escribe una frase junto con su prueba. Que Alpöge escriba la hipótesis de Riemann como teorema quiere decir que él dice que la demostró. Eso es justo lo que se está revisando: escribir `theorem` no la deja demostrada.* Una declaración con un enunciado y su prueba. El `Main.lean` de la prueba de Alpöge tiene 12 líneas y 5 teoremas; el primero es `riemannHypothesis` ([contexto](CONTEXTO-ALPOGE.md)).

**Hipótesis.** *Una idea que parece verdad, pero que nadie ha demostrado todavía.* Un enunciado que se propone sin prueba.

**Hipótesis de Riemann (RH).** *Una regla sobre dónde están los ceros de la función zeta: todos los importantes, en la línea del ½ (hay otros ceros fáciles, en −2, −4, −6…, que no cuentan). Saber dónde están los ceros dice cómo se reparten los primos. Nadie la había demostrado.* El enunciado de que todos los ceros no triviales de la función zeta de Riemann tienen parte real ½. En Mathlib es la definición `RiemannHypothesis`. El texto oficial del problema es la descripción de E. Bombieri para el Instituto Clay de Matemáticas ([docs/INVENTARIO.md](INVENTARIO.md)).

**Función zeta, ceros.** *Una máquina que recibe un número y devuelve otro; los ceros son las entradas en las que devuelve exactamente 0. No son el número 0: son los números que hacen que la respuesta sea 0.* ζ(s) = Σ n^(−s) para Re s > 1, extendida al resto del plano complejo. Los ceros «triviales» son −2, −4, −6…; los otros, los no triviales, son de los que habla la RH. En Lean, `riemannZeta` (TC023 comprueba que es la clásica).

**Hipótesis de Riemann generalizada (GRH), funciones L de Dirichlet.** *La misma regla, para otras máquinas de la misma familia que la función zeta.* El enunciado análogo para las funciones L de los caracteres de Dirichlet. Mathlib no tiene una definición; los tres enunciados de Dirichlet de la prueba de Alpöge son suyos ([contexto](CONTEXTO-ALPOGE.md)).

**Valor basura.** *Lo que muestra una calculadora cuando le preguntas algo que no tiene respuesta, como dividir por cero.* El valor que Mathlib le da a una función en un punto donde no está definida en el sentido usual, como `riemannZeta 1` o `LFunction 1 1`. TC018-m3 demuestra en Lean que `LFunction 1 1` nunca es 0.

**Instituto Clay de Matemáticas.** *La organización que publicó el texto oficial del problema y ofrece un premio a quien lo resuelva. El premio no lo da una computadora: lo decide el Instituto, con sus propias reglas.* Su enunciado oficial del problema es la descripción de E. Bombieri ([docs/INVENTARIO.md](INVENTARIO.md)). Este repositorio no reclama ningún resultado del Premio del Milenio.

**Tablas de Odlyzko, FLINT.** *Una lista famosa de ceros, y una calculadora en la que se puede confiar con muchas cifras.* Las tablas de ceros que publicó Odlyzko (`zeros1`, `zeros6`), y FLINT, una biblioteca que calcula con aritmética de intervalos (cada resultado trae su cota de error). TC003 y TC003C las comparan.

## Lean y sus herramientas

**Lean.** *Un lenguaje en el que cada paso de una demostración se escribe tan preciso que una computadora lo puede revisar.* Un asistente de pruebas y lenguaje de programación. La prueba de Alpöge usa `leanprover/lean4:v4.33.1`.

**Mathlib.** *Una biblioteca enorme y compartida de matemáticas que Lean ya revisó.* La biblioteca comunitaria de matemáticas en Lean. La prueba de Alpöge depende del commit `0df444a` de Mathlib; las pruebas anteriores de este repo usaron v4.36.0.

**Enunciado.** *La frase que prometes demostrar, antes de empezar.* El tipo de un teorema: lo que afirma. En la prueba de Alpöge los enunciados están en `Statements.lean`, que importa solo Mathlib.

**Compilar, build, Lake.** *Revisar que la tarea esté completa y se pueda leer. No quiere decir que las respuestas estén bien.* Lake es la herramienta de compilación de Lean; `lake build` elabora cada archivo y hace que el kernel revise cada declaración. Un build con exit 0 no basta por sí solo: `sorry` y los axiomas también compilan.

**`.olean`.** *La tarea ya revisada, guardada para que nadie la tenga que revisar otra vez.* El archivo compilado que Lean escribe por cada módulo. También guarda datos como la lista de axiomas que usa cada constante. `.olean.private` guarda las partes privadas y `.ilean` información para el editor.

**Caché de Mathlib (la Mathlib que se baja de internet).** *La biblioteca Mathlib, ya revisada y lista para usar. No es copiarse la tarea: es usar la biblioteca ya revisada, como usar un diccionario en vez de escribirlo uno mismo. Los 175 187 archivos de Alpöge sí se compilaron aquí, pieza por pieza (B1).* Archivos `.olean` de Mathlib ya compilados que Lake puede bajar en vez de compilarlos. B1 la usó, por decisión de Cristian. TC022a encontró que sus archivos públicos son idénticos a un build desde la fuente, pero algunos archivos privados no.

**Kernel.** *El profesor que revisa cada paso, uno por uno.* La parte pequeña de Lean que da el sí o el no final sobre cada declaración. El resto de Lean puede tener errores sin dañar el veredicto, siempre que el kernel esté bien.

**Axioma.** *Un «créeme»: algo que la prueba usa sin demostrarlo.* Un enunciado que se acepta sin prueba. Los tres axiomas estándar de Lean son `propext`, `Classical.choice` y `Quot.sound`; una prueba que use otro tiene que explicarlo.

**`#print axioms`.** *Preguntarle a la tarea qué «créeme» usó. Solo muestra los que usó: un «créeme» guardado en otra pieza, que nadie usa, no aparece. Es como unas tijeras olvidadas en un bolsillo de la maleta: quien solo revisa lo que se usó en el viaje no las ve; hay que revisar toda la maleta (todas las piezas) (hallazgo 14).* El comando de Lean que lista los axiomas de los que depende una constante. El hallazgo 1 mostró que lee una lista guardada al compilar y no recorre la prueba; por eso TC017 recalculó los axiomas desde las pruebas con su propia herramienta, `axiomas-entorno`. El hallazgo 14 (TC020-b) mostró que no ve un axioma falso compilado dentro del cierre de imports de `Main` que el teorema no usa; un recorrido de todo el entorno (`axiomas-entorno-c`) sí lo ve.

**`sorry`, `sorryAx`.** *Un espacio en blanco en la tarea. En inglés, «sorry» quiere decir «perdón», como quien dice «perdón, esta parte no la hice».* `sorry` es lo que Lean usa para marcar una prueba que falta; compila, con una advertencia, y deja una dependencia del axioma `sorryAx`. Una prueba que depende de `sorryAx` no está terminada.

**`native_decide`.** *Dejar que una calculadora responda en vez del profesor.* Una táctica que confía en código compilado en vez de en el kernel. En Lean 4.33.1 cada uso deja un axioma nuevo llamado `<teorema>._native.native_decide.ax_1_1`, no `Lean.ofReduceBool` (hallazgo 3).

**Export, lean4export.** *Copiar toda la tarea en una lista simple que otros profesores puedan leer.* lean4export escribe las constantes de las que depende un teorema, con su tipo y su valor, en un archivo de texto que otros kernels pueden leer. Aquí: commit `15f6055` (tag v4.33.0). El export de `Main` pasó de 23 GB sin terminar (hallazgo 13).

**Cierre.** *Todo lo que usa un teorema, y todo lo que usan esas cosas, hasta el fondo.* El conjunto de constantes de las que depende una declaración, directa o indirectamente. El cierre de los 5 teoremas de `Main` tiene 1 478 243 constantes (TC017-c) y más de 402 millones de expresiones (TC021).

**Comparator.** *Un programa que mira que la respuesta sea a la pregunta exacta (la frase que prometiste demostrar, y no una más fácil) y llama a dos profes para que revisen.* Una herramienta de Lean FRO que toma un enunciado fijo (el desafío) y una prueba (la solución), exporta la solución y la revisa con el kernel de Lean y con nanoda, permitiendo solo los axiomas autorizados. Aquí: commit `3927ad3` (tag v4.33.0). Guarda todo el export en memoria, y por eso no pudo terminar con `Main` (hallazgo 12).

**landrun, sandbox.** *Un cuarto cerrado donde se corre un programa para que no pueda tocar nada más.* landrun limita lo que un proceso puede leer y escribir usando Landlock de Linux. Comparator lo pide; en la Mac mini, TC019-a corrió sin él (`fake-landrun.sh`), y quedó declarado.

**nanoda.** *Un profesor de otro colegio, que aprendió por su cuenta. Importa porque, si dos profes que aprendieron distinto dicen lo mismo, es más difícil que los dos se equivoquen en lo mismo.* Un kernel para Lean escrito aparte, en Rust (`nanoda_lib` `0da9f98`). Lee el export. En TC019-a rechazó una solución mala cayéndose (`panicked … assertion failed`) en vez de con un mensaje de error.

**lean4lean.** *Un profe-programa escrito en otro lenguaje de programación, que aprendió del mismo libro que el profe de Lean.* Un kernel de Lean escrito en Lean (`f38a450`, rama `arena-v4.33.0`). Su README dice que está derivado directamente de la implementación en C++, así que cuenta solo como parcialmente independiente (registro previo de TC021).

**con-leche, con-ron.** *Dos profesores más que todavía no hemos podido invitar.* Kernels verificados que Lean FRO anunció en octubre de 2026. Vienen con versiones de Lean posteriores a v4.33.1, y no se comprobó si leen este export. Terceros dicen que aceptan la prueba de Alpöge; nosotros no lo hemos medido.

**`leanchecker --fresh`.** *El mismo profesor revisando la tarea otra vez desde una hoja en blanco.* Una herramienta de Lean que vuelve a revisar archivos `.olean` terminados desde cero. Usa otra vez el kernel de Lean, así que no es un kernel independiente.

## El método de QA

**Guardián.** *El que prueba la sopa y tiene que notar cuando está mala.* Cualquier comprobación cuyo trabajo es atrapar un fallo: una lista de hashes, `verificar.py`, un escáner de texto, una lista blanca de axiomas, Comparator.

**Mutante, pruebas de mutación.** *Una copia con un error escondido a propósito, para ver si el que prueba la sopa se da cuenta.* Una copia de código, datos, un enunciado o una prueba cambiada a propósito (por ejemplo ½ → ⅓). Si un guardián la detecta, el mutante «muere». Así se prueba a los que prueban (el paradigma WAR de [PLAN.md](../PLAN.md)).

**PASS, KILLED, SURVIVED, EQUIVALENT, INFRA.** *Bien, atrapado, se escapó, inofensivo, y «la computadora no pudo terminar (memoria, tiempo)», que no quiere decir que se haya roto.* PASS: una versión correcta pasó, como debía. KILLED: un mutante fue atrapado. SURVIVED: un mutante pasó; se publica, nunca se esconde. EQUIVALENT: el mutante no cambia el significado. INFRA: el paso no pudo decidir porque falló la infraestructura (por ejemplo, sin memoria), y eso no es un veredicto.

**Control.** *Una prueba en la que ya sabes la respuesta correcta, para comprobar que la prueba misma funciona.* Un caso con un resultado conocido que se corre junto al real. Si el control falla, la prueba no vale (como pasó en B).

**Registro previo.** *Escribir tu predicción antes de mirar, para no poder cambiarla después.* Un archivo en `prereg/` con las hipótesis, las predicciones (muchas veces con una probabilidad), los controles y las reglas, commiteado en git antes de correr. `tools/evidencia.py` se niega a correr si no está commiteado.

**Recibo.** *El tiquete que prueba qué se corrió, con qué, y qué salió.* Un archivo `*.run.json` que escribe `tools/evidencia.py`: el comando, las entradas y salidas con su SHA-256, el código de salida, la máquina, los tiempos y el commit del registro previo. `verificar.py` revisa cada recibo.

**Hash, SHA-256.** *Como la huella digital de un dedo, pero de un archivo: cambias una letra y cambia casi toda la huella.* Un resumen de 256 bits de los bytes de un archivo. El repositorio lo usa para mostrar que un archivo es el que quedó registrado.

**Manifiesto de Merkle, raíz de Merkle.** *Una sola huella para todos los archivos juntos, armada con las huellas de cada uno.* `tools/merkle.py` lista el SHA-256 de cada archivo bajo `evidence/`, `experiments/`, `prereg/` y `plan-externo/` (`trazabilidad/MANIFIESTO.sha256`) y los combina en una sola raíz (`trazabilidad/merkle.json`). La ruta del archivo entra en cada hoja, así que renombrar un archivo cambia la raíz.

**Versión de los datos, huella.** *Dos códigos cortos: qué datos revisaste, y qué te dio.* `verificar.py` imprime los dos. La versión de los datos sale de los archivos de datos; la huella la combina con el resultado de los seis chequeos. Dos personas con la misma versión de los datos y la misma huella obtuvieron exactamente el mismo resultado.

**Gherkin, historia de usuario.** *Contar cada prueba como una historia corta: dado esto, cuando pasa aquello, entonces tiene que pasar esto.* Los escenarios de `features/` usan `Dado` / `Cuando` / `Entonces` / `Pero`, con etiquetas como `@cumple` o `@falla` ([features/README.md](../features/README.md)).

**Probador de software, QA.** *Alguien cuyo trabajo es buscar errores en los programas antes de que los use la gente. Cristian es uno; no es matemático.* QA (aseguramiento de la calidad) revisa un software contra lo que promete, con pruebas diseñadas para hacerlo fallar. Este repositorio aplica ese método a la evidencia sobre la hipótesis de Riemann.

**Revisión independiente, reproducción independiente.** *Alguien que no somos nosotros, con su propia computadora, revisando lo mismo.* Una comprobación hecha por una persona que no es el autor y que no depende de su configuración. Todo lo de este repositorio lo corrieron asistentes de IA a pedido de Cristian Guerra, así que nada es independiente.

## Las máquinas

**Memoria (RAM), GB.** *La memoria no es el espacio para fotos del celular: es la mesa donde la computadora trabaja en este momento. Un GB (gigabyte) es una medida de cuánto cabe: más o menos mil millones de letras. En war le dejamos a Lean 40 de los 64 GB, porque Windows, que maneja la computadora, también necesita su parte: si se queda sin ella, se corta la conexión con la que le damos órdenes a war.* La RAM es la memoria de trabajo de una máquina; un GB son 10⁹ bytes. En war, WSL tiene 40 GB de los 64 GB de RAM, más 64 GB de swap (`experiments/TC021/RESULTADOS.md`). B1-b corrió con 48 GB; con 48 GB, a Windows le quedaba muy poca memoria libre y sshd cortaba las conexiones, así que el tope volvió a 40 GB (`docs/TRASPASO.md`, FINDINGS F26).

**war.** *war y guerra son los nombres de dos computadoras de Cristian. war es la grande, donde corre lo pesado.* Una máquina Windows con 64 GB de RAM que corre Linux con WSL. Allí corrieron B0, B1-b, TC015, TC017-c, TC019-b2 y TC021.

**guerra.** *war y guerra son los nombres de dos computadoras de Cristian. guerra es la otra, para probar cosas en Linux.* Una segunda máquina Windows con WSL (Ubuntu 24.04). Allí corrieron TC022a-L, TC024 y TC025.

**Mac mini.** *Una computadora más pequeña, para lo que solo necesita Mathlib.* Una Apple M2 Pro con 16 GB. Allí corrieron TC017-macmini-b, TC018, TC019-a, TC022a y TC023.

**Linux, WSL, swap, memoria comprometida.** *Linux es otro sistema para manejar computadoras, como Windows o el de tu celular. WSL es Linux viviendo dentro de Windows. El swap es memoria extra prestada del disco: el piso. La memoria comprometida es memoria ya prometida (apartada): la que Windows ya les prometió a los programas.* WSL es el Subsistema de Windows para Linux; su tope de memoria se fija en `.wslconfig`. El swap es espacio de disco que se usa como memoria lenta; un programa que vive en el swap puede dejar de avanzar (hallazgo 13). La memoria comprometida es la que Windows les prometió a los programas; en war, sshd cortó las conexiones cuando quedaba poca, aunque hubiera memoria física libre (FINDINGS F26).
