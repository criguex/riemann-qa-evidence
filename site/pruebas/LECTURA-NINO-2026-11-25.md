# Lectura de un niño de primaria · 25-nov-2026

> **Quién la hizo:** una IA (Claude Code, Opus 5.5) a pedido de Cristian Guerra. Hizo de lector de 10 años, en cuarto o quinto de primaria en Colombia. **No es una prueba con niños de verdad.** Sirve para encontrar huecos, pero no reemplaza sentar a un niño frente al sitio.
>
> **Cómo se leyó:** sin navegador. Se leyó el HTML como texto, en el orden de la portada (estaciones 1 a 8), con los datos de `site/datos/*.json` para saber qué cifras aparecen en pantalla. Los textos que arma el código se copian como saldrían en pantalla, en español y en una pantalla ancha. Rama leída: `alpoge-negativos` (`dc3d273`).
>
> **Qué es cierto hoy, según el repo:** `experiments/B0/RESULTADOS.md`, `docs/alpoge/REVISION-remark.md`, `FINDINGS.md`, `prereg/B1-build-completo-alpoge-war.md` (B1 está corriendo y todavía no tiene resultados en `evidence/`) y `docs/CONTEXTO-ALPOGE.md`.
>
> **Regla de las propuestas:** cada cifra sale de un archivo del repo, y se dice de cuál.

---

## Portada · `index.html`

**Lo que entendí.** «Hay una regla de los números primos que nadie ha probado. Las computadoras la revisaron un montón de veces y siempre sale bien, pero eso no cuenta. Los puntos amarillos son "ceros" y están todos en una cuerda roja.»

**Mis preguntas**

1. **«¿Qué es la función zeta? ¿Es una máquina?»**
   - Frase: «La regla habla de unos números especiales: los ceros de la función zeta.»
   - Arreglo: «Una función es como una máquina: le metes un número y te saca otro. La máquina zeta (ζ, una letra griega) tiene una regla especial. Un cero es un número que, si lo metes, la máquina saca 0.»
2. **«¿Por qué los ceros son "importantes" o "fáciles"? ¿Quién decide?»**
   - Frase: «Hay unos ceros «fáciles» en −2, −4, −6…, que no cuentan. Los importantes son los demás»
   - Arreglo: «Los fáciles ya se sabe dónde están: en −2, −4, −6… como escalones de dos en dos. Los otros son los misteriosos, y de esos trata la regla.»
3. **«¿Por qué ½ y no otro número?»** (no se explica en ninguna página)
   - Frase: «La línea σ = ½ (se lee «sigma igual a un medio»).»
   - Arreglo: «Los ceros misteriosos viven en una franja entre 0 y 1, y vienen en parejas, como en un espejo: si hay uno a la derecha del ½, hay otro igual a la izquierda. El ½ es justo el espejo. La regla dice que todos están pegados al espejo.» (TC-002 ya demostró en Lean que no hay ceros en el borde 0 ni de 1 hacia la derecha: `experiments/TC002/RESULTADOS.md`.)
4. **«¿Qué es la i? ¿Qué es Odlyzko? ¿Qué es evidence/A/zeros1.gz?»**
   - Frase (texto que arma el código): «Los primeros 30 ceros de la tabla de Odlyzko (evidence/A/zeros1.gz). Cada uno es ½ + i·t: está a la altura t, justo sobre la línea σ = ½.»
   - Arreglo: «Cada cero tiene dos coordenadas, como en batalla naval: de lado y de alto. De lado todos están en ½. De alto, el primero está en 14,13 (`site/datos/ceros.json`). Odlyzko es un matemático que hizo una lista con miles de ceros.» La ruta del archivo puede ir en un «Para grandes».
5. **«¿Cómo así que "corrieron" una demostración? ¿Las demostraciones corren?»**
   - Frase: «según quienes la corrieron, las computadoras aceptan la demostración, y las personas la siguen leyendo.»
   - Arreglo: «Esta demostración está escrita para Lean, un programa que la revisa paso por paso. "Correrla" es poner a Lean a revisarla. Según otras personas, Lean dijo que sí. Nosotros todavía la estamos revisando, y nadie sabe aún si está bien.»
   - Ojo: esta caja amarilla sale **antes** de explicar qué es la regla. El niño lee primero la noticia y después qué es un cero.
6. **«¿17 millones es mucho?»**
   - Frase: «Alguien publicó una demostración de 17 millones de líneas.»
   - Arreglo: «Si la imprimes, la pila de hojas mide unos 35 metros: más que un edificio de 11 pisos.» (Lo calcula la estación 8 con `site/datos/alpoge.json`: 17 374 215 líneas ÷ 50 por hoja × 0,1 mm.)
7. **«¿KILLED y SURVIVED son palabras en inglés? ¿Qué es WAR Paradigm? ¿Qué es QA?»**
   - Frases: «Atrapada (KILLED)», «Se escapó (SURVIVED)», «Su método se llama WAR Paradigm: probar al que prueba.»
   - Arreglo: dejar solo «atrapada» y «se escapó» para el niño, y poner el inglés en letra chiquita. «QA quiere decir revisar…» está bien explicado.
8. **«¿Qué es ese código larguísimo de abajo?»**
   - Frase (texto que arma el código): «✓ Datos revisados: la huella SHA-256 de datos/ceros.json es 053f4548… la misma que dice datos/SHA256SUMS.txt.»
   - Arreglo: en la portada todavía no se ha explicado la huella (es la estación 5). Mejor: «✓ Revisamos que los datos de esta página no se hayan dañado. (Cómo se hace: estación 5.)»
9. **«¿"Sigue abierta" como una puerta?»**
   - Frase (pie de todas las páginas): «No demuestra la hipótesis de Riemann ni dice si es verdadera: sigue abierta.»
   - Arreglo: «Nadie ha confirmado todavía si la regla es verdad.»

**Lo que sí entendí bien.** «Revisar muchas veces no es demostrar.» El mapa de estaciones con números. El glosario de «Palabras difíciles» (sobre todo «Guardián» y «Demostración»). «Nosotros no demostramos nada: revisamos a los revisores.»

**Ideas de GIF o dibujo**
- **Batalla naval de los ceros (8 s):** una cuadrícula con la cuerda roja en el medio. Caen fichas amarillas desde arriba, una por una, y todas aterrizan sobre la cuerda. Al final aparece un signo de interrogación arriba de todo: «¿y las que no hemos visto?».
- **La máquina zeta (5 s):** una máquina con una tolva. Entra un número y sale otro. Cuando entra un cero, sale un 0 y suena una campanita.

**Qué tanto entendí: 3 de 5.**

---

## Estación 1 · `primos.html`

**Lo que entendí.** «Un primo es un número de caramelos que solo puedo poner en una fila o de a uno. Tachando los múltiplos encuentro los primos, y del 1 al 100 hay 25. La escalera sube en cada primo y los primos se van poniendo más escasos.»

**Mis preguntas**

1. **«¿Por qué paró en el 11?»**
   - Frase (texto que arma el código): «Llegamos al 11. Su primer múltiplo sin tachar sería 11 × 11 = 121, y eso ya es más que 100. Así que todos los que quedan son primos»
   - Arreglo: «Los múltiplos más chiquitos del 11 (22, 33, 44…) ya los tachó otro número antes. El primero que queda sería 11 × 11 = 121, y la tabla solo llega a 100. Por eso ya terminamos.»
2. **«¿Pi no era 3,14?»**
   - Frase: «Los matemáticos llaman a esta escalera π(x), «pi de x»»
   - Arreglo: «Ojo: aquí π no es el 3,14 del círculo. Es otro π, un nombre para "cuántos primos hay hasta aquí".»
3. **«¿Qué es x?»**
   - Frase: «Mueve x: 30»
   - Arreglo: «x es el número hasta donde caminas.» O que el control diga «Camina hasta: 30».
4. **«¿Cómo saben que nunca se acaban?»**
   - Frase: «Los primos se van volviendo más escasos, pero nunca se acaban.»
   - Arreglo: «Hace muchísimo, un griego llamado Euclides demostró que siempre hay otro primo más grande. No lo revisó uno por uno: lo explicó para todos.» Además, eso prepara lo de la estación 7: demostrar es explicar para todos.
5. **«¿Quién es Riemann?»** (ninguna página lo presenta)
   - Frase: «Riemann descubrió que esta escalera se puede dibujar sumando ondas.»
   - Arreglo: «Bernhard Riemann fue un matemático alemán. Hace unos 160 años escribió la regla de este sitio.» (Los «160 años» están en `README.md`. La nota de Alpöge dice 150, y en `docs/alpoge/REVISION-remark.md`, A1, quedan sin confirmar: conviene que el sitio use una sola cifra.)

**Lo que sí entendí bien.** Los caramelos del 7 y del 6 son clarísimos. Los botones «Siguiente paso» y «Hacer todo», y tocar un número para ver «12 = 2 × 2 × 3». La escalera que se mueve con el dedo.

**Ideas de GIF o dibujo**
- **Caramelos que no se dejan repartir (6 s):** 7 caramelos intentan formar 2 filas y sobra 1, después 3 filas y sobra 1. Al final quedan en una sola fila con un chulito. Con 6 caramelos salen 2 filas de 3 perfectas.
- **La criba como colador (8 s):** la tabla del 1 al 100. Cae el 2 y se tachan sus múltiplos de rojo, después el 3, el 5 y el 7. Quedan brillando los 25 primos.

**Qué tanto entendí: 4 de 5.**

---

## Estación 2 · `musica.html`

**Lo que entendí.** «Si sumo muchas ondas, sale una escalera parecida a la de los primos. Con más ceros, la curva se parece más. Y los ceros suenan como notas.»

**Mis preguntas**

1. **«¿Cómo sale una onda de un número?»**
   - Frase: «Cada onda viene de un cero. Como en una canción, cada nota suma su parte.»
   - Arreglo: «Cada cero tiene una altura (el primero, 14,13; `site/datos/ceros.json`). Esa altura dice qué tan rápido sube y baja su onda, como una cuerda de guitarra que vibra más rápido o más lento.»
2. **«¿Esta escalera no es la misma de antes? ¿Por qué sube ½ en el 4?»**
   - Frases: «Es casi la misma de la estación 1. Sube 1 en cada primo. Pero Riemann le agregó escalones más pequeños en las potencias de primos:» y «4 = 2×2 → sube ½»
   - Arreglo: «4 es 2 × 2: el 2 aparece dos veces, por eso sube medio escalón. 8 es 2 × 2 × 2: sube un tercio. Riemann lo hizo así porque con esos escaloncitos la fórmula de las ondas queda exacta.» Tal vez basta con decir que son «escaloncitos de ayuda» y no esconderlos tras «potencias de primos».
3. **«¿Qué es J(x), FLINT y mpmath?»**
   - Frase: «A esta escalera se le llama J(x). La fórmula que la arma con ondas la escribió Riemann. Los valores salen de site/datos/musica.json, calculados con FLINT y mpmath por site/datos/generar_musica.py.»
   - Arreglo: pasar los nombres de programas y archivos a «Para grandes». Para el niño: «Una computadora hizo las cuentas.»
4. **«¿Cómo uso 0 ceros?»**
   - Frase: los botones «Ceros:» con 0, 1, 5, 10, 50 y 100. Al tocar 0: «Con 0 ceros: una rampa suave, sin escalones.»
   - Arreglo: está bien, pero el botón 0 podría decir «0 (solo la rampa)».
5. **«¿0,62 es mucho o poquito?»**
   - Frase (texto que arma el código, con 10 ceros): «En los puntos del medio entre dos números enteros (2,5; 3,5; … 99,5), la curva se aleja de la escalera como mucho 0,62.»
   - Arreglo: «Con 10 ceros, la curva se sale hasta 0,62 de escalón. Con 100 ceros, solo hasta 0,16: casi pegada.» (`site/datos/musica.json`, `control.error_maximo`.) Mejor con una barrita que se encoge al subir los ceros.

**Lo que sí entendí bien.** «Escucha los ceros» me encanta: «altura × 20 = vibraciones por segundo» y «El × 20 es un truco nuestro». Las tres ondas pequeñas una debajo de otra.

**Ideas de GIF o dibujo**
- **De rampa a escalera (10 s):** la gráfica empieza con 0 ceros (una rampa lisa). Cada segundo se suman más ondas (1, 5, 10, 50 y 100) y la curva se va «agarrando» a los escalones. Un contador abajo dice cuántos ceros van.
- **Cuerdas de guitarra (6 s):** tres cuerdas vibrando, una por cada uno de los tres primeros ceros. La del cero más alto vibra más rápido.

**Qué tanto entendí: 2 de 5.**

---

## Estación 3 · `paisaje.html`

**Lo que entendí.** «La función zeta es como un terreno con montañas y huecos. En los huecos (pozos) vale cero. Todos los pozos que se han encontrado están en la línea roja. Nadie sabe si más arriba hay uno fuera: esa es la pregunta de Riemann.»

**Mis preguntas**

1. **«¿Qué es |ζ(σ + it)|? ¿Y log₁₀?»**
   - Frases: «Paisaje de |ζ(σ + it)| para σ de −1 a 2 (de lado a lado) y t de 0 a 40 (hacia el fondo).» y (texto del código) «La altura es log₁₀|ζ|, recortada entre −2,0 y 1,6: el logaritmo aplasta las montañas para que quepan.»
   - Arreglo: «De lado a lado es σ y hacia el fondo es la altura t. Qué tan alto está el suelo dice qué tan grande es zeta. Las montañas eran tan altas que las aplastamos para que quepan en la pantalla.» Las fórmulas, a «Para grandes».
2. **«¿Qué es un polo?»**
   - Frase: «En σ = 1, t = 0 hay un polo: zeta sube y sube sin parar.»
   - Arreglo: se entiende bastante («sube sin parar»). Se puede agregar: «Es lo contrario de un pozo: una torre infinita.»
3. **«¿Qué es "2,1 × 10⁻¹⁰"?»**
   - Frase (texto que arma el código): «Pozo 1 · t = 14,134725142 |ζ| ≈ 2,1 × 10⁻¹⁰»
   - Arreglo: «Casi cero: 0,00000000021. Es como un grano de arena comparado con…» (sin cifra inventada, basta con escribir el número con todos sus ceros, o decir «casi cero, con 9 ceros después de la coma»).
4. **«¿3 billones es mucho? No sé leer ese número.»**
   - Frase (texto que arma el código): «Platt y Trudgian revisaron hasta la altura t = 3 000 175 332 800, y los primeros 12 363 153 437 138 ceros están todos en la cuerda (fuente: docs/INVENTARIO.md).»
   - Arreglo: «… revisaron más de 12 billones de ceros (un billón es un millón de millones).» La estación 7 ya lo dice así; aquí falta. (`site/datos/marcador.json`, `citas.record_platt_trudgian`.) ¿Quiénes son Platt y Trudgian? «Dos matemáticos que usaron computadoras.»
5. **«¿Qué franja? ¿Qué pasa si toco el botón?»**
   - Frase: «Mostrar la franja 0 a 1»
   - Arreglo: el botón aparece sin explicación. Agregar: «Todos los pozos importantes están entre estas dos rayas: la franja. La cuerda roja está justo en el medio.» Va de la mano con la pregunta «¿por qué ½?» de la portada.
6. **«¿Qué es FLINT, acb.zeta, STL, 26 314 triángulos?»**
   - Frase (texto que arma el código): «Cada punto del paisaje lo calculó FLINT con acb.zeta (script site/datos/generar_paisaje.py). Son 121 × 407 = 49 247 puntos»
   - Arreglo: «Una computadora calculó 49 247 puntos del terreno, uno por uno.» Lo demás, a «Para grandes». La versión para imprimir en 3D sí es buenísima para un niño: «¡Se puede imprimir en una impresora 3D! Mide 90 × 160 mm, como una tableta de chocolate grande.» (`site/datos/paisaje.json`, `stl.medidas_mm`; la comparación con la tableta es aproximada, se puede quitar.)

**Lo que sí entendí bien.** El recuadro amarillo «La cuerda floja roja» es lo mejor del sitio para entender la regla: «Nadie sabe si más arriba, muy lejos, hay algún pozo fuera de la cuerda. Esa pregunta es la hipótesis de Riemann.» También «Pero revisar muchos pozos no es demostrar que todos estén en la cuerda. Siempre faltarían los de más arriba.» Y las banderitas amarillas, más «Visita un pozo de cerca».

**Ideas de GIF o dibujo**
- **Canica en el paisaje (8 s):** una canica rueda por el terreno 3D y se cae en cada pozo, uno tras otro. Cada pozo se ilumina sobre la cuerda roja. Al final la cámara mira hacia el fondo (t más alto) y aparece neblina con un «¿?».
- **Vista desde arriba (5 s):** el mapa plano con la línea roja vertical y los 6 puntos amarillos encima, apareciendo de abajo hacia arriba.

**Qué tanto entendí: 3 de 5.**

---

## Estación 4 · `guardianes.html`

**Lo que entendí.** «Un guardián es un programa que vigila a otro. Para saber si está despierto, rompen algo a propósito. Si grita, bien; si no grita, hay que averiguar por qué. Hay un juego con mutantes y caritas que gritan.»

**Mis preguntas**

1. **«¿Qué es un "cambio de signo"?»** (se usa en el juego antes de explicarlo)
   - Frase (texto que arma el código): «Sin trampa: el contador vio 649 cambios de signo hasta t = 1000; FLINT cuenta 649 ceros y la tabla de Odlyzko tiene 649.»
   - Arreglo: poner la sección de la malla («La función Z cambia de signo en cada cero: pasa de arriba a abajo…») **antes** del juego de los mutantes. O agregar una frase: «Cada vez que la curva cruza la raya del 0, hay un cero. Contar cruces es contar ceros.»
2. **«¿Z es otra función? ¿No era zeta?»**
   - Frase: «La función Z cambia de signo en cada cero»
   - Arreglo: «Z es zeta "puesta derechita" sobre la cuerda roja: tiene los mismos ceros, pero es más fácil de dibujar.»
3. **«¿Qué es un mutante? ¿Como en las películas?»**
   - Frase: «Luego hicimos cinco copias rotas del contador: los mutantes.»
   - Arreglo: está bien explicado («copias rotas»). Se puede agregar: «Como un juguete al que le quitamos una pieza para ver si la alarma suena.»
4. **«¿Qué es "intervalo de Gram"?»**
   - Frase (texto que arma el código, mutante que sale primero): «Lo que rompimos, dicho como en el registro: Se salta el intervalo de Gram que contiene al cero número 100.»
   - Arreglo: la frase para niños de arriba («El contador se salta un pedacito del camino, justo donde vive un cero.») ya basta. La del registro puede ir cerrada en un «Para grandes».
5. **«¿Cuántas pruebas hay? ¿A, B, B2, C, R0, TC-001…?»**
   - Frases: las tarjetas «Prueba A», «Prueba B», «Prueba B2», «Prueba C», «Prueba R0» y la lista «Los 12 casos del plan externo», con textos como «Revisión del plan: Con corrección (DEF-01)».
   - Arreglo: un resumen de una línea antes de las tarjetas: «Hicimos 5 pruebas nuestras y 12 de un plan que nos dieron. Atrapamos casi todo lo que rompimos a propósito.» Los resúmenes de los 12 casos («N(T)», «3σ», «Merkle», «leanchecker», «Miller–Rabin») son para grandes.
6. **«Dice 12 de 12 hechos, pero uno dice bloqueada. ¿Entonces?»**
   - Frase (texto que arma el código): «Hechos: 12 de 12. Pendientes: 0. Todos tienen resultado.» Y en la lista: «TC-008 Una cota falsa que no se puede demostrar ⛔ bloqueada».
   - Arreglo: «Terminamos 11 de 12. Uno (TC-008) quedó bloqueado: necesitaba un teorema que Lean todavía no tiene.» Así lo dice la estación 7 y el commit `84d446a` («11 de 12 casos, TC-008 bloqueado»).
7. **«¿Por qué hay frases en inglés?»**
   - Frases (texto que arma el código): «Plan: «spacing Δt ≈ 0.00018»», «Plan: «ρ_falso = 0.500001 + 14.134725i»», «Plan: «Flip 1 bit in binary Arb zero-enclosure certificate»».
   - Arreglo: traducirlas para el niño y dejar el original en letra chiquita.
8. **«¿209 veces más grande quiere decir que el plan estaba mal?»**
   - Frase (texto que arma el código): «La prueba R0 midió la separación de verdad: 0,0376984977… Es 209 veces más grande de lo que decía el plan.»
   - Arreglo: «El plan decía que los dos ceros estaban casi pegados. Lo medimos y están 209 veces más separados. El plan se equivocó, y lo encontramos.» (`site/datos/marcador.json`, R0, H1.)

**Lo que sí entendí bien.** Las dos fichas de arriba (ATRAPADA y SE ESCAPÓ). Las caritas de los guardianes que abren la boca y dicen «¡GRITA!». La explicación de M1, que se escapa porque «no mueve los ceros». Las pisadas de la malla y «¡El guardián que cuenta grita: faltan 2! La malla se los saltó.» Los mensajes «Predicción antes de correr: … se cumplió».

**Ideas de GIF o dibujo**
- **Las pisadas que se saltan dos ceros (8 s):** la curva Z con los dos ceros muy juntos (6709 y 6710). Un muñequito da pasos grandes y salta por encima de los dos sin verlos. Una carita guardiana se pone roja y grita «¡faltan 2!». Después da pasos chiquitos y los pisa los dos.
- **El guardián dormido (6 s):** se rompe algo y la carita sigue con «zzz» (SURVIVED). Se rompe otra cosa y la carita abre la boca (KILLED).

**Qué tanto entendí: 2 de 5.**

---

## Estación 5 · `huella.html`

**Lo que entendí.** «Cada archivo tiene una huella de 64 letras y números. Si cambio una sola letra, la huella cambia casi toda. Así se sabe si alguien cambió algo a escondidas.»

**Mis preguntas**

1. **«¿Por qué la huella cambia tanto si solo cambié una letra?»**
   - Frase: «Si cambias una sola letra del archivo, la huella cambia por completo.»
   - Arreglo: «La huella es como una licuadora: revuelve todo. Si cambias una sola fresa, el batido sale de otro color.» (Es una comparación, sin cifras.)
2. **«¿Qué es "voltear un bit"?»** (el botón sale antes de la explicación)
   - Frase: el botón «Voltear un bit» aparece arriba, y «¿Qué es un bit?» viene después.
   - Arreglo: subir «¿Qué es un bit?» antes del botón, o poner en el botón un letrero chiquito: «cambiar el 0 o 1 más pequeñito».
3. **«¿Qué es un byte? ¿Y SHA-256?»**
   - Frase (texto que arma el código): «Dato curioso: el programa que fabricó el plan dice que el archivo pesa 16 249 bytes. Lo medimos: pesa 16 273. Contaba letras, no bytes.»
   - Arreglo: «Un byte son 8 bits: lo que ocupa una letra común. Algunas letras, como la ñ o la é, ocupan más.» La página ya dice «Cada letra común usa 8 bits», así que basta con unir las dos ideas. «SHA-256» es solo el nombre de la receta de la huella.
4. **«¿Esto qué tiene que ver con Riemann?»**
   - Frase: «Guardamos la huella de cada archivo importante. Si alguien cambiara una sola coma, la huella ya no sería la misma, y lo sabríamos.»
   - Arreglo: «En la estación 8 vas a usar esto: alguien cambia ½ por ⅓ en la demostración gigante, y la huella lo descubre.»
5. **«¿Para qué es Web Crypto?»**
   - Frase: «La huella la calcula tu propio navegador (Web Crypto). Lo que escribes no sale de esta página.»
   - Arreglo: quitar «(Web Crypto)» para el niño. «Lo que escribes no sale de esta página» sí sirve.

**Lo que sí entendí bien.** Escribir y ver las letras amarillas que cambian. «Cambiaron 60 de los 64 caracteres» (o el número que salga). El cuadrito que muestra la letra en ceros y unos antes y después. «Romper un dato a propósito» y «¡El guardián grita!».

**Ideas de GIF o dibujo**
- **Cambio una letra (6 s):** se escribe «Hola, Riemann». Abajo está la huella. Se cambia la «a» por otra letra y las 64 casillas se ponen amarillas casi todas a la vez, como un tablero que se voltea.
- **La licuadora (5 s):** entran las letras del texto, la licuadora gira y sale una tira de 64 fichas. Se cambia una sola letra y sale una tira totalmente distinta.

**Qué tanto entendí: 4 de 5.**

---

## Estación 6 · `candados.html`

**Lo que entendí.** «Multiplicar es fácil y "des-multiplicar" es difícil. Con eso se hacen candados. Escogí dos primos, cerré HOLA y lo abrí con la llave secreta. Si los primos se parecen, un espía lo abre rápido. Y si alguien demuestra la regla de Riemann, los candados no se abren.»

**Mis preguntas**

1. **«¿Qué son e, d y n? ¿Por qué 7 y 1783?»**
   - Frases (texto que arma el código, con 61 y 53): «n = 3233, e = 7», «d = 1783» y «Sale de p y q: (e × d) deja residuo 1 al dividir entre (p − 1) × (q − 1) = 3120»
   - Arreglo: «n es el candado. e es la llave para cerrar, y d la llave para abrir. d se saca con p y q, y por eso solo quien los conoce puede abrir.» La cuenta del residuo, a «Para grandes».
2. **«¿Qué es "número elevado a la e"?»**
   - Frase: «Para cerrar: número^e, y te quedas con el residuo de dividir entre n.»
   - Arreglo: «Multiplicas el número por sí mismo 7 veces (e = 7) y te quedas con lo que sobra al dividir entre 3233.» En cuarto se sabe qué es el residuo; las potencias todavía no.
3. **«¿Qué es la raíz cuadrada? No entiendo el truco de Fermat.»**
   - Frase: «Fermat descubrió un truco: empieza en la raíz cuadrada de n y busca un número a tal que a × a − n sea también un cuadrado, b × b.»
   - Arreglo: «Si los dos primos son casi iguales, el candado es casi un cuadrado perfecto. El espía empieza por el medio y en pocos pasos los encuentra.» Con un dibujo de baldosas: un cuadrado casi completo al que le falta una tirita.
4. **«¿Qué es RH? ¿Y "17 defectos" de qué?»**
   - Frase (texto que arma el código): «En nuestra revisión lo escribimos así: «La seguridad de RSA no depende de RH» (plan-externo/v1.0/REVISION.md). El plan externo suponía otra cosa. Revisión del plan: 3 de 4 están mal o mal planteadas; el plan tiene 17 defectos.»
   - Arreglo: «RH es la hipótesis de Riemann en inglés.» Ojo con la cifra: `FINDINGS.md` dice que ya son **18** defectos (17 de la revisión y DEF-18, hallado en TC002), pero `site/datos/marcador.json` (R0, `resultado_readme`) sigue diciendo 17.
5. **«Entonces, si Alpöge tiene razón, ¿internet sigue seguro?»** (la pregunta que el niño trae de la portada)
   - Arreglo: unir las dos ideas en el recuadro amarillo: «Aunque se confirme la demostración de la estación 8, los candados siguen cerrados: dependen de que des-multiplicar sea difícil.»
6. **«¿Qué es Miller–Rabin? ¿Y BigInt?»**
   - Frase: «Los dos candados se fabrican aquí mismo, con el test de Miller–Rabin; las cuentas usan números enteros exactos (BigInt).»
   - Arreglo: «Esta página busca primos gigantes con una prueba rápida y hace las cuentas sin redondear.» Los nombres, a «Para grandes».

**Lo que sí entendí bien.** Armar el candado y ver la tabla Letra · Número · Cerrado · Abierto. «¿Viste que la A (el 1) queda igual? Es porque 1 × 1 × 1… siempre da 1.» Me encantó. El espía que abre un candado y no el otro. «Si alguien la demuestra, ¿se abren los candados? No.»

**Ideas de GIF o dibujo**
- **Multiplicar es fácil, des-multiplicar no (8 s):** a la izquierda, 61 × 53 = 3233 sale de una vez. A la derecha, la flecha al revés: 3233 = ? × ?, y un reloj de arena se queda girando.
- **El espía (8 s):** dos candados iguales. En el de primos parecidos, el espía prueba 1 vez y ¡clic!, se abre. En el otro prueba y prueba, y el contador llega a 100 000 sin que se abra.

**Qué tanto entendí: 3 de 5.**

---

## Estación 7 · `demostrado.html`

**Lo que entendí.** «No está demostrado. Una regla puede funcionar 40 veces y fallar en la 41. Demostrar es explicar por qué funciona siempre, como lo de los números pares. Ellos revisaron muchas cosas, pero no la demostraron.»

**Mis preguntas**

1. **«¿Entonces alguien la demostró o no? Aquí dice que nadie, y en la estación 8 dice que sí.»** (la contradicción más importante del sitio)
   - Frases: «No demostramos la hipótesis de Riemann. Nadie lo ha hecho.» y «Para la cuerda roja de Riemann, nadie ha encontrado todavía una explicación así.» En la misma página: «El 20 de noviembre de 2026 un matemático publicó una demostración completa escrita en Lean.»
   - Arreglo: «No demostramos la hipótesis de Riemann. Nadie lo ha logrado de forma confirmada: en la estación 8 hay alguien que dice que sí, y todavía se está revisando.»
2. **«¿"Completa" quiere decir que ya está bien?»**
   - Frase: «un matemático publicó una demostración completa escrita en Lean»
   - Arreglo: quitar «completa». Que esté terminada es justo lo que falta comprobar (`docs/alpoge/REVISION-remark.md`, A12: «pendiente de B1 y TC017»). Mejor: «publicó una demostración escrita para Lean. Todavía se está revisando.»
3. **«¿Qué regla escribió Robin? No dice cuál.»**
   - Frase (texto que arma el código): «Robin escribió una regla sobre los divisores de cada número. Falla 27 veces entre 2 y 5040; la última es 5040, donde se pasa por 106,94.»
   - Arreglo: «Robin sumó los divisores de cada número (los de 6 son 1, 2, 3 y 6: suman 12) y dijo que esa suma nunca pasa de cierto tope. Se pasa 27 veces, la última en 5040.» (`site/datos/marcador.json`, `citas.robin`.)
4. **«¿Hasta dónde revisaron lo de Robin?»**
   - Frase (texto que arma el código): «En nuestra prueba R0 la revisamos de 5041 a 100 000 y no falló ni una vez.»
   - Arreglo: el dato está viejo. TC-007 la revisó hasta 10⁹ sin fallas (`site/datos/marcador.json`, caso TC-007: «Ninguna violación de la desigualdad de Robin entre 5041 y 10⁹»). Para el niño: «… y después, en otra prueba, hasta mil millones. Tampoco falló.»
5. **«¿Por qué solo salen las pruebas A, B, B2, C y R0? ¿Y lo de Alpöge?»**
   - Frase: la lista «Lo que hicimos».
   - Arreglo: agregar una línea: «Y de la demostración de Alpöge: comprobamos que habla de la regla de verdad, contamos sus 17 millones de líneas y rompimos a propósito a sus revisores (estación 8).»

**Lo que sí entendí bien.** La respuesta gigante «No.» El juego de n × n + n + 41, que acierta 40 veces seguidas y falla en el 40 (1681 = 41 × 41): es lo mejor para entender que revisar no es demostrar. Los dobles del 0 al 9. «más de 12 billones; un billón es un millón de millones». «Lo que no hicimos», sobre todo «No es una revisión independiente: la hizo el autor con ayuda de una IA. Falta que otra persona la repita.»

**Ideas de GIF o dibujo**
- **La regla que se cae (8 s):** fichas de dominó numeradas 0, 1, 2… Cada una tiene su número primo y un chulito verde. En la ficha 40 sale 1681 = 41 × 41 y la ficha se cae con una X roja.
- **Diez casos para infinitos números (6 s):** las 10 cifras 0 a 9 con su doble. Después pasan números gigantes y todos caen en una de las 10 cajitas: 0, 2, 4, 6 u 8.

**Qué tanto entendí: 4 de 5.**

---

## Estación 8 · `revisores.html` (la prueba de Alpöge)

**Lo que entendí.** «Un señor que se llama Alpöge dice que resolvió la regla, con ayuda de Claude. La escribió para Lean, un programa que revisa paso por paso. Es gigante: la pila de hojas sería más alta que un edificio de 11 pisos. Ellos no revisan las matemáticas: revisan a los que revisan. Y todavía no se sabe si está bien.»

**Mis preguntas**

1. **«¿Ustedes ya la revisaron? ¿Qué están haciendo ahora? ¿Por qué tarda tanto?»** (la página está desactualizada)
   - Frases: «Nosotros todavía no la hemos corrido.» y «El siguiente paso necesita un computador gigante: hacer que Lean revise los 17 millones de líneas en nuestro propio computador»
   - Arreglo, con cifras de `experiments/B0/RESULTADOS.md` y `prereg/B1-build-completo-alpoge-war.md`: «Ya empezamos. El 25 de noviembre pusimos a Lean a revisar durante media hora: alcanzó a revisar 2 014 de las 175 187 piezas, sin ningún error. Ahora está revisando todas. Revisa unas 62 a 68 piezas por minuto, así que calculamos entre 42 y 47 horas: casi dos días sin parar. No es un computador gigante, sino uno normal (war) que trabaja mucho rato. Lo difícil es el espacio: hay que ir borrando papelitos que ya no sirven para que quepa.»
2. **«Si Lean termina sin errores, ¿ya está demostrada?»**
   - Frase: «Las computadoras dicen que sí; las personas todavía no terminan de revisarla.»
   - Arreglo, según `prereg/B1-build-completo-alpoge-war.md` («Exit 0 no es «demostrado»»): «Aunque Lean termine sin errores, todavía no basta. En este proyecto ya vimos programas con trampa ("créeme") que terminaron sin errores. Después hay que preguntarle a Lean qué "créeme" usó, revisarla con otro revisor jefe distinto y comprobar que las piezas que bajamos de internet no estén cambiadas.» (TC017, TC021 y TC022.)
3. **«¿Claude ayudó a hacer la demostración, y Claude hizo esta página? ¿Se está revisando a sí mismo?»**
   - Frases: «La hizo junto con Claude, una inteligencia artificial.» y en el pie: «Todo esto fue hecho con ayuda de un asistente de IA (Claude), bajo la dirección de Cristian Guerra.»
   - Arreglo: decirlo en voz alta, porque el niño lo nota: «Ojo: Claude ayudó a Alpöge, y Claude también hizo esta página. Por eso esto no cuenta como una revisión independiente. Una IA no reemplaza a los matemáticos: la última palabra la tienen personas que lean y entiendan la demostración.» (`docs/alpoge/REVISION-remark.md`: «No es una revisión por pares ni una reproducción independiente».) El «con ayuda de» se queda corto: los recibos dicen que lo escribió y lo corrió una IA (`experiments/B0/RESULTADOS.md`, «Quién»).
4. **«¿Qué ya comprobaron que está bien?»** (la página no lo dice)
   - Arreglo, con `docs/alpoge/REVISION-remark.md`: «La nota de Alpöge dice 25 cosas. Comprobamos 4 y coinciden: que los archivos son los que publicó, que la línea principal sí es la regla de Riemann sobre la función zeta de verdad, que es larguísima y que solo publicó Lean. A 4 les falta que termine la revisión de Lean. Las otras 17 no las podemos comprobar nosotros, y eso no quiere decir que estén mal.» Lo de la zeta de verdad sale de TC018 y TC023 (A3), que no aparecen en ninguna página.
5. **«¿Qué dice esa línea rara con ∀, ℂ y ¬∃?»**
   - Frase: «∀ s : ℂ, riemannZeta s = 0 → (¬∃ n : ℕ, s = -2 * ((n : ℂ) + 1)) → s ≠ 1 → s.re = 1 / 2»
   - Arreglo: poner debajo una traducción: «Para todo número s: si zeta de s vale 0, y s no es uno de los ceros fáciles (−2, −4, −6…), y s no es 1, entonces s está en la cuerda roja: ½.»
6. **«¿Quién es Alpöge? ¿Qué es Anthropic?»**
   - Frase: «un matemático llamado Levent Alpöge, que trabaja en Anthropic (la empresa que hizo a Claude)»
   - Arreglo: está bien. Solo falta enlazarlo con la pregunta 3.
7. **«¿Qué es "sorry", "axiom", "notation", "skipKernelTC", "implemented_by"?»**
   - Frases: los botones de trampas («theorem trampa : False := by sorry», «@[instance] axiom trampa : Fact False», «notation "RiemannHypothesis" => True») y la tabla TC-015 («skipKernelTC», «native_decide», «implemented_by», «cambiar un run_cmd que ya estaba»).
   - Arreglo: «sorry» y «axiom» están muy bien explicados («créeme, lo hago después», «esto es verdad porque lo digo yo»). Faltaba decir el resultado en palabras: «A los dos buscadores se les escapan 3 de 10 trampas que escondimos» (`FINDINGS.md`, TC015). Los nombres raros de la tabla, a «Para grandes».
8. **«¿Si el revisor jefe tenía huecos, cómo sé que no tiene más?»**
   - Frase: «En 2026 el equipo de Lean le encontró huecos, y se los taparon con parches, como cuando arreglan una llanta pinchada.»
   - Arreglo: «No lo sabemos del todo. Por eso el plan es pedirle a otro revisor jefe, escrito por otras personas, que la revise también (TC021).» `docs/alpoge/REVISION-remark.md` (A4) agrega que la versión 4.33.1 «todavía tiene la reducción nativa dentro del kernel» (TC016), y la página no lo menciona.
9. **«¿Por qué dos años? ¿Quién paga el millón?»**
   - Frase: «El Instituto Clay, que ofrece un millón de dólares, todavía la tiene como problema abierto: espera a que la publique una revista de matemáticas y a que pasen dos años sin que nadie le encuentre errores.»
   - Arreglo: la idea se entiende. Pero la regla de «dos años» no tiene fuente en el repo: no aparece en `docs/INVENTARIO.md` ni en otros documentos. El «millón de dólares» solo aparece en el docstring de Mathlib citado en `plan-externo/v1.0/REVISION.md` (DEF-01). Conviene citar la fuente o decir «espera a que pase un tiempo sin que nadie le encuentre errores».
10. **«¿Qué es 4.33.1? ¿Por qué hay tantas versiones?»**
    - Frase: «Revisamos si la versión de Lean que usó Alpöge (4.33.1) ya tenía los parches.»
    - Arreglo: «Lean, como un juego, tiene actualizaciones. Alpöge usó la 4.33.1, que ya traía los parches.» La tabla de huellas de 8 letras se entiende si se pinta igual el color de las que son iguales.

**Lo que sí entendí bien.** El título «Alguien dice que la resolvió». «Lean, un programa que revisa una demostración paso por paso, sin saltarse ninguno.» La pila de hojas junto al edificio de 11 pisos y a «tú». El botón «Romper: ½ → ⅓» con el guardián de la lista que se queda callado («Como una profe que solo mira que tu cuaderno tenga tu nombre en la portada») y el de las huellas que grita. «Adivinamos mal, y te lo contamos.» La sección «¿Entonces ya está demostrada?» con «Todavía no se sabe.» Y «Nadie puede leer 17 millones de líneas en una semana.»

**Ideas de GIF o dibujo**
- **La barra de progreso de Lean (10 s):** 175 187 cajitas grises en una cuadrícula. Se pintan de verde 2 014 (B0, «0 errores»). Luego avanza una barra con un relojito: «revisando… unas 42 a 47 horas». Al final, en vez de «¡Demostrado!», aparece un letrero: «Terminó. Ahora: ¿qué "créeme" usó?».
- **El candado de las 3 llaves (8 s):** un cofre con tres candados, «Lean revisa todo», «solo los 3 "créeme" de siempre» y «otro revisor jefe está de acuerdo». Se abre el primero a medias (B0, en curso). Los otros dos siguen cerrados. Debajo, una cuarta cerradura grande: «matemáticos que la leen».
- **½ → ⅓ (6 s):** la línea de Lean con el «1 / 2» brillando. Una mano lo cambia por «1 / 3». El guardián de la lista sigue con «zzz» y el de las huellas salta gritando «¡ALTO!».

**Qué tanto entendí: 3 de 5.**

---

## Resumen

### Notas por página

| Estación | Página | Nota |
|---|---|---|
| Portada | `index.html` | 3 |
| 1 | `primos.html` | 4 |
| 2 | `musica.html` | 2 |
| 3 | `paisaje.html` | 3 |
| 4 | `guardianes.html` | 2 |
| 5 | `huella.html` | 4 |
| 6 | `candados.html` | 3 |
| 7 | `demostrado.html` | 4 |
| 8 | `revisores.html` | 3 |

### Las 10 preguntas más importantes, en orden

1. **«¿Entonces alguien la demostró o no?»** La estación 7 dice «No demostramos la hipótesis de Riemann. Nadie lo ha hecho.» y, en la misma página, «un matemático publicó una demostración completa escrita en Lean». Hay que quitar «completa» y cambiar «Nadie lo ha hecho» por «nadie lo ha logrado de forma confirmada».
2. **«¿Ustedes ya la revisaron? ¿Por qué tarda casi dos días?»** La estación 8 dice «Nosotros todavía no la hemos corrido» y habla de «un computador gigante». Ya pasó B0: 2 014 de 175 187 piezas, 0 errores. B1 está corriendo, y B0 calcula entre 42 y 47 horas en war.
3. **«Si Lean termina sin errores, ¿ya está demostrada?»** No: «Exit 0 no es «demostrado»» (B1). Faltan TC017 (qué «créeme» usa), TC021 (otro revisor jefe) y TC022 (piezas bajadas de internet).
4. **«¿Claude ayudó a hacer la prueba y Claude hizo esta página? ¿Se revisa a sí mismo?»** Ninguna página lo dice. Tampoco dice con claridad que una IA no reemplaza a los matemáticos, ni que esto no es una revisión independiente (solo la estación 7, de pasada).
5. **«¿Qué es la función zeta? ¿Qué es un cero?»** No se explica la función en ninguna página: solo «un punto donde la función zeta vale 0».
6. **«¿Por qué ½ y no otro número?»** No se explica. Falta la idea de la franja y del espejo.
7. **«¿Qué ya comprobaron de la prueba de Alpöge?»** Que la línea principal sí es la regla de Riemann sobre la zeta de verdad (TC018 y TC023), y que 4 de las 25 afirmaciones de la nota coinciden con lo medido. Nada de eso está en el sitio.
8. **«¿Cómo que "corrieron" una demostración?»** La portada lo dice antes de explicar qué es Lean.
9. **«¿Qué dice la línea rara con ∀ y ℂ?»** Falta una traducción en palabras debajo del código de la estación 8.
10. **«¿Qué es un cambio de signo? ¿Qué es la función Z?»** El juego de los mutantes los usa antes de explicarlos (estación 4).

### Arreglos que sirven para todas las páginas

- Un **«Para grandes»** plegable en cada página para rutas (`evidence/…`, `site/datos/…`), huellas, nombres de programas (FLINT, mpmath, acb.zeta, BigInt, Web Crypto) y citas en inglés.
- El pie de huella de datos («✓ Datos revisados: la huella SHA-256…») sale en la portada y en las estaciones 1 a 4 antes de que se explique en la 5. Para el niño: «✓ Revisamos que los datos no se dañaron».
- Presentar a la gente la primera vez que aparece: Riemann, Odlyzko, Platt y Trudgian, Robin, Fermat, Alpöge.
- Dos cifras para cuadrar con el repo: los defectos del plan (el sitio dice 17 y `FINDINGS.md` dice 18) y «Hechos: 12 de 12» en la estación 4 (son 11 hechos y 1 bloqueado).

### ¿El sitio dice bien que la prueba de Alpöge todavía no está confirmada?

**Casi.** La estación 8 lo dice bien: el título es «Alguien dice que la resolvió», tiene «Todavía no se sabe», «Las personas todavía la están leyendo», el Instituto Clay la tiene como abierta y el pie dice «No decimos si la demostración de Alpöge está bien o mal». El glosario de la portada también: «las personas todavía la revisan».

Hay tres huecos:

1. **La estación 7 se contradice:** «demostración completa» y «Nadie lo ha hecho» en la misma página.
2. **Lo que se lee primero suena a «sí»:** la portada («las computadoras aceptan la demostración») y la caja de la estación 8 («las computadoras dicen que la demostración está bien»). Un niño se queda con «está bien». Mejor: «Otras personas dicen que Lean la acepta. Nosotros todavía lo estamos comprobando, y aunque Lean diga que sí, faltan pasos y faltan personas que la entiendan.»
3. **Falta el estado de hoy:** qué se comprobó (los archivos, el enunciado, el conteo y los parches del kernel), qué está corriendo (B1, unas 42 a 47 h) y qué falta después (TC017, TC019, TC021 y TC022). Tampoco dice en ninguna parte que Claude ayudó a la prueba y también hizo la revisión.
