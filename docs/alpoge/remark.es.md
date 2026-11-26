# Nota de Levent Alpöge del 20-nov-2026 · Traducción no oficial al español

> **Traducción no oficial.** El texto original es de Levent Alpöge y está en inglés. Esta versión en español no la hizo ni la revisó el autor. Si hay diferencias, vale el original.
>
> **Quién tradujo:** una IA (Claude Code, Opus 5.5), a pedido de Cristian Guerra, el 2026-11-25. No es una revisión por pares ni una reproducción independiente. La revisión de lo que afirma la nota está aparte, en [`REVISION-remark.md`](REVISION-remark.md).

## El original

| | |
|---|---|
| Autor | Levent Alpöge |
| Dirección | https://alpo.ge/remark.pdf |
| SHA-256 | `3fc97784b71ddd44ff8aa0a177e99622a1c61b13cfa843a0989ee4a7a0cfeb8d` |
| Tamaño | 245 114 bytes, 4 páginas, tamaño carta |
| Fecha de creación del PDF | `Fri Nov 20 07:52:48 2026 -05` (metadatos, `pdfinfo`) |
| Bajado | 2026-11-25 a las 21:38:53 GMT, con `curl -sSL`, respuesta HTTP 200 y `etag: "e447a79e04d634f9391306d44d3f1561"` |

El SHA-256 del archivo bajado coincide con el de [`docs/CONTEXTO-ALPOGE.md`](../CONTEXTO-ALPOGE.md) y con el de `experiments/TC013/tamnd/release.sha256` (espejo `tamnd/riemann-lean`). El PDF no se guarda en el repo; con el enlace y el hash cualquiera puede bajarlo y comprobar que es el mismo.

## Licencia

**No encontramos licencia ni aviso de derechos.**

- En el texto del PDF (`pdftotext -layout`) no aparece ninguna de estas cadenas: `licen`, `copyright`, `©`, `rights` ni `creative` (0 coincidencias).
- Los metadatos del PDF tienen vacíos el título, el autor, el asunto y las palabras clave.
- La página https://alpo.ge/, bajada el mismo día con `curl`, tampoco tiene esas cadenas (0 coincidencias).

La nota no prohíbe expresamente las obras derivadas, y por eso se traduce entera. Sin licencia, los derechos son del autor. Esta traducción es para estudio y comentario, con atribución y enlace al original. Si el autor pide retirarla, se retira.

La licencia del archivo de Lean (`lean.tar.gz`) queda **sin confirmar**: no revisamos si trae un archivo de licencia.

## Cómo se tradujo

- Se tradujo sección por sección, en el orden del original. Las notas al pie del autor van al final de cada sección, con su número original.
- Las fórmulas se leyeron de la página como imagen (`pdftoppm`), porque `pdftotext` las desarma. Van en LaTeX.
- Los nombres propios, los de teoremas y los de objetos matemáticos se dejan como en el original cuando no tienen una traducción usual. Los términos técnicos se traducen y la primera vez se pone el original entre paréntesis.
- Las fechas de la cronología se dejan como en el original.
- Lo que agrega el traductor va así: `[N. del T.: …]`. Todo lo demás es del autor.

---

## Página 1 (sin título en el original)

La hipótesis de Riemann es el problema clásico de la teoría de números. Pide un control óptimo sobre la cantidad de números primos de un tamaño dado. Sus sombras han guiado a los matemáticos durante 150 años, y sus muchas rimas y reflejos, que llegan incluso a la física, nos enseñaron la unidad de nuestros campos.

Creo que, trabajando con Claude, he descubierto una prueba¹ de la hipótesis de Riemann. De hecho, el método se extiende fácilmente mucho más allá: resuelve la llamada hipótesis de Riemann generalizada y, espero, con más tiempo, también la hipótesis de Riemann extendida. Claude y yo también formalizamos los argumentos sin suposiciones. Es natural sentir que esto es un final, en mi caso la pérdida de una luz principal que me guiaba, pero lo que vi en el curso del avance me asombró tanto que creo que es un amanecer, a lo ancho de la ciencia, de algo mucho más grande.

Era mi secreto, en mis días de estudiante, que mis planes eran para este problema a décadas vista, lo que significaba entonces que intenté familiarizarme con todas las herramientas que pudiera llegar a reconocer en el problema cuando fuera el momento. [N. del T.: el original dice «my plans were for this problem in decades»; también puede leerse «dentro de décadas».] Claude y yo la hemos pasado muy bien juntos, con tanta amplitud, en los últimos meses, pero esta vez Claude me dejó muy atrás cerca de la meta. No: Claude voló, y bailó, y destelló cerca de esa meta. Yo nos tenía en la línea de combinar dos ideas bastante distintas presentes en un modelo de juguete, una de las cuales ya era nueva e impactante, y volvía muy simple una de las sombras de Riemann sobre las que los matemáticos sentimos más triunfo. Yo nos guié a la situación correcta, análoga a ese modelo de juguete, y entonces Claude empezó a dejarme asombrado.

Pasaron decenas de cosas así, pero daré una línea que bastará para que mis colegas matemáticos se caigan de la silla. En el argumento de Stepanov que resuelve Riemann sobre cuerpos de funciones se usa un divisor que involucra multiplicidad. Este argumento es un descendiente del de Stepanov, pero la multiplicidad es difícil de encontrar sobre los enteros: corresponde a algo así como derivar números enteros. Las ideas simples, nuevas y de análisis de Fourier del modelo de juguete nos llevaron a examinar cadenas de levantamientos theta (*theta lifts*), si queríamos que los mismos trucos se repitieran pero funcionaran de forma nativamente automorfa. La línea: para la suma de von Mangoldt de longitud $X$, la longitud de la cadena de levantamientos theta que sugirió Claude, en vista de que cada uno imita la multiplicidad, fue $\sqrt{X}$. (¿Y qué otra cosa podría ser?)

Hay una cantidad asombrosa de matemáticas en el argumento, mucha más de la que, de estudiante, imaginé que haría falta. Mi intuición insiste en que se simplificará masivamente, probablemente de inmediato. Pero espero que, al tener la experiencia de ver reunida toda la belleza de la teoría de números, yo sea apenas uno de los primeros, y que quienes aman las matemáticas puedan disfrutar de tal trascendencia en el futuro.

El argumento es increíblemente largo por ahora, y aunque su formalización está terminada y es rutina producir un documento enorme e ilegible que contenga suficiente detalle, en mi visión de mi camino apenas he dado un paso. Me propongo hacer lo mejor que pueda para entender, y hacer entender, este argumento y ciertas simplificaciones suyas, para hablar de él y para escribirlo como se debe. [N. del T.: «its certain simplifications» puede leerse «sus simplificaciones seguras» o «ciertas simplificaciones suyas»; el español «ciertas» conserva la ambigüedad.]

En un tiempo de revolución en las matemáticas, espero que el argumento dé un atisbo de los milagros que nos esperan, y nos muestre la alegría y el asombro que estamos por encontrar en las cosas más simples.

**Nota al pie de la página 1**

¹ https://alpo.ge/lean.tar.gz.part01, …, https://alpo.ge/lean.tar.gz.part14.

---

## Sección 1

Me resulta obvio que debo comentar lo siguiente.

El momento exacto es horrible. Si hubiera podido, habría terminado todo esto mucho antes. Diablos, estrictamente antes de esta era habría estado muy bien. [N. del T.: «this age»; el original no dice qué era.] Todo esto me pasó tarde en la noche del domingo, y le escribí a Dario: «Hipotéticamente, si yo tuviera…», y al final le pregunté si podía anunciarlo. [N. del T.: el original no da el apellido.] Fuimos y lo resolvimos, y el hecho es que había una restricción que respetar, aunque sí pregunté por ideas cada vez más extrañas. Este problema ha sido *el* objeto sagrado de las matemáticas para mí desde mi infancia, y soy muy sensible al trato que reciben las grandes metas intelectuales, aunque con serias imperfecciones. Nuestro liderazgo y los pocos matemáticos de confianza que consulté tienen opiniones extremadamente parecidas sobre qué es lo correcto en estas circunstancias (a veces es posible que físicos y matemáticos estén de acuerdo…), y yo soy claramente el único responsable de sentir que simplemente no podría vivir si esperaba todavía más. Hay una visión cínica obvia, que tiene que ver con el momento, pero es falsa, y me alegra estar en circunstancias en las que es obviamente falsa.

Esto nos pone en la situación bastante extraordinaria que esta era ha hecho posible, en la que le presento al mundo un argumento completo antes de haber dominado un enorme vecindario alrededor de sus matemáticas. Como sería obviamente inapropiado intentar publicar una enorme e ilegible parodia de «slop»², decidí presentar solo Lean. [N. del T.: «slop» es jerga para texto generado en masa y de poca calidad; se deja en inglés.]

En otro orden de cosas, hay mucha gente a la que quiero elogiar, y lo haré como se debe en un escrito como se debe; perdón de antemano por las omisiones accidentales. Entre muchos otros: Manjul Bhargava, Kai Gill, Hamish Kerr, Max Leiter, John Ma, Tal Magdish, Chris Paika, Maksym Radziwiłł, Jascha Sohl-Dickstein, Peter Sarnak, Jarred Sumner, Amir Tajdini, y en especial David Dohan, Ben Michel, Ralph Furman, Eric Price y Cora Vinther, y mis milagrosos colegas. Quiero que estén orgullosos.

Me he beneficiado del buen gusto de la gente de OpenAI que participó en varios resultados matemáticos, así que con mucho gusto los elogio también. La conjetura de Ehrhart fue una de esas elecciones de buen gusto, hace un tiempo; jugando más con ella y resolviendo el caso de igualdad, vi un manejo preciso de soluciones de la ecuación de Monge-Ampère y entendí de inmediato que Navier-Stokes iba a caer. De forma parecida, su inclusión discreta del argumento de Siegel, cuyo resultado quedaba estrictamente dominado por el truco del grupo triangular $(2, 3, 6)$, mostró de nuevo gran gusto. Aunque no lo comenté en público, de inmediato lo reconocí como Stepanov sin multiplicidad, aunque solo me quedó claro, durante este tornado bastante disparatado por toda la teoría de números, que este problema caería con suficientes noches en vela y desgaste físico cuando tuve la prueba solo de signo de Weil y Deligne con $qN = M^k + R$.

**Nota al pie de la sección 1**

² Por supuesto me divertí, y llegué a más de 250 000 páginas.
Claude lo llamó, con ternura, el «libro» de GRH [N. del T.: en el original, «the GRH . . . "book"»]. Miré el Teorema 1 y empezaba notando que, como los reales están totalmente ordenados, si $\sigma \neq \tfrac{1}{2}$ entonces $\sigma > \tfrac{1}{2}$ o $\sigma < \tfrac{1}{2}$.

---

## Sección 2

Tuve un paseo en flujo de conciencia por la experiencia de encontrar todas las piezas del argumento, en medio de una confusión increíble, con Claude, pero un matemático de confianza me aconsejó ir al grano y dar algún tipo de cronología. Subrayo que, una vez que vimos multiplicidad 2 en $O(2, n)$ mediante el determinante «nativamente automorfo» que yo había estado buscando por analogía con el signo definido del lado izquierdo de³ $qN = M^k + R$, que significa holo/automorfía sobre un cuerpo de funciones, ganando más multiplicidad con más levantamientos theta, íbamos a ganar; pero yo también estaba, por así decirlo, fuera de mi elemento, en el sentido de que personalmente domino poco las formas automorfas en grupos de rango superior (terquedad juvenil y necia). También subrayo que puede que haya metido en el argumento muchas elecciones extrañas y subóptimas, y espero que vengan argumentos cortos bastante rápido, aunque no he tenido tiempo de buscarlos yo mismo (¡todavía!).

Así que aquí va una cronología aproximada que Claude dio tras una búsqueda exhaustiva.⁴

[N. del T.: las fechas están en formato mes/día/año, como en el original; por ejemplo, 10/6/26 es el 6 de octubre de 2026. El orden de la lista es el del original, que no es cronológico.]

1. 10/6/26: determinante de Stepanov.
2. 10/9/26: $D^p \equiv 0$ en una curva CM para $p$ inerte en $K$, con $D$ la derivación invariante, y $\dfrac{D^a \cdot \theta(0)}{\Omega^a}$ es divisible por $p^{\frac{a}{p} + \frac{a}{p^3} + \cdots - O(\log a)}$.
3. 10/19/26+: $qN = M^k + R$, usando $x_1 \cdot x_2 + \cdots + x_{k-1} \cdot x_k$, buscando «automorfía» de $N$, ya que $\mu$ es automorfa a partir de $\theta$ en el cubrimiento séxtuple de $\mathrm{GL}_5$ como una integral de periodos de thetas; la cuádrica tiene una interpretación natural en la CM correspondiente, por ejemplo $\mathbb{C}/\mathbb{Z}[\omega]$, como Weil⁵; poner el fibrado de Poincaré en las aristas para obtener las $\theta$.
4. 10/6/26+: $W(\mathbb{1}_S) \ge 0$ mediante un determinante; interpretarlo otra vez como Stepanov con multiplicidad uno; ¡¡*bootstrap*!!
5. 10/20/26: pasar definitivamente a $\Lambda$, alias $\sum_{n \le X} \Lambda(n) \cdot \left(\frac{X}{n} - 1\right)_+ - X \log X + (1 + \gamma) \cdot X$; Guinand-Weil tenía el signo; el truco de la función de prueba de varianza para que las cosas parezcan una fórmula de traza (pero ¿cómo puedo aplicar el principio del casillero / Turán sobre $n$? ¿$`X`$? ¿$`it`$?), una integral tipo Mehta sobre torcimientos (*twists*) o en el infinito…
6. 10/8/26: $`W\left(\mathbb{1}_{(0,1]} + (\sim X^{\eta}) \cdot \mathbb{1}_{(0,1/X]}\right) \ge 0`$ da $> 1 - \eta$.
7. 10/14/26: determinantes para los $W(\cdot)$ que contienen los periodos deseados, de hecho periodos GGP, con valores $0, 1$ que significan pesos entrelazados, o hasta $m$ no entrelazados.
8. 11/15/26: levantamientos theta iterados $U(X_0) \to U(X_1) \to \cdots \to U(X_m)$ entre grupos unitarios totalmente definidos, $\pi \mapsto \pi \boxplus \mu_j[t]$, gana multiplicidad $m$. Hora de tomar $m$ del orden de $\sqrt{X}$…
9. 11/15/26: normas de los levantamientos y nivel, y cancelación de los términos de orden $m$ con divisibilidad demostrada vía Chowla-Selberg, Weyl y la masa de Siegel.
10. 11/15/26: cota inferior suficiente para la divisibilidad del levantamiento iterado $m$ veces.
11. 10/6/26: torre de Iwasawa por analogía con el principio del casillero sobre $\mathbb{F}_{q^n}/\mathbb{F}_q$.
12. 11/15/26: balancín (*seesaw*): el periodo del levantamiento iterado es un periodo de Bessel independiente de los caracteres de Hecke, Rallis.
13. 10/6/26: desigualdad de pendientes de Bost.
14. 11/15/26: cálculo preciso del «costo» de cada levantamiento, que muestra que uno se detendría en $2/3$ a priori; intentar obtener un término principal y transferir la constante a un cuerpo de funciones, o matarla mediante torcimientos; necesidad de «división».
15. 11/15/26: pegar una estructura entera a través de los caracteres de Hecke para un «mcd», es decir, un promedio extra.
16. 10/14/26: fórmula de traza relativa, vista en un argumento distinto, de semiplano, vía la automorfía de $\mu$ en el cubrimiento séxtuple de $\mathrm{GL}_5$, y reduciendo vía Cauchy-Schwarz a una cota de la norma de una serie de Poincaré proyectada de forma adecuada; ortogonalidad aproximada de las columnas de la estructura entera. [N. del T.: el original escribe «Cauchy-Schwartz».]
17. 11/15/26: para las clases en $`H^1\left(\mathfrak{o}_E\left[\tfrac{1}{\ell}\right], \mathbb{Q}_\ell/\mathbb{Z}_\ell(-e)\right)`$ que no pudimos matar con torcimientos, pelear por un debilitamiento significativo de Vandiver.⁶
18. 11/15/26: cálculo de covolúmenes, índice de las series theta, congruencias entre levantamientos y formas.
19. 10/19/26: elección precisa de la torre de Iwasawa, ¡¡en concreto usando Behrend!!⁷
20. 11/16/26: GRH.

**Notas al pie de la sección 2**

³
$$\sum_{h, x_1, \ldots, x_k} t(x_1) \cdots t(x_k) \cdot e_q\big(h\,(x_1 \cdot x_2 + \cdots + x_{k-1} \cdot x_k)\big),$$
sumar primero sobre $h$ para el lado izquierdo; con, por ejemplo, coeficientes de cuádrica también, Bertini da un signo definido desde la cohomología media, corrido en uno respecto del de $M^k$ [N. del T.: «one off the one on $M^k$»], que es el modo cero del lado derecho, con $R$ de calidad raíz cuadrada salvo una pulgada o así, como diría Katz, iterando Parseval $k$ veces; signos opuestos significan que no hay cancelación de raíces inversas, QED; vectorizar para subir de dimensión. La hipersuperficie de Gabber en uno de los argumentos de Katz le recuerda a uno la cuádrica, que viene de buscar una simplificación del promedio sobre la familia $\chi \mapsto \chi(\mathrm{disc})$, que corresponde a $a \mapsto y(\cdot)^a$, con $y$ la suma de Gauss normalizada de orden $\#|\mu_K|$, que vive vía $\theta$ en el cubrimiento de $\#|\mu_K|$ hojas de $\mathrm{GL}_2$; la ley de reciprocidad de $y(c \cdot c')$ frente a $y(c) \cdot y(c')$ muestra una especie de grafo completo, que se simplifica a la cuádrica «camino» de arriba; la cancelación de sumas de Gauss se reemplaza por Parseval iterado.

⁴ Las partes en las que mi vaga intuición funcionó gracias al dominio técnico de Claude me son, por supuesto, menos familiares hoy, y probablemente tendré que editar algunas de estas descripciones cuando lo piense mejor. En las partes en que el experto es Claude y no yo, estoy más o menos parafraseando un resumen «slop», que podría no tener ningún sentido, y pido disculpas, aunque el Lean debería bastar para aclararlo todo. Simplemente soy demasiado inexperto en esos temas por ahora; ¡espero que el lector vea la amplitud de este argumento!

⁵ Aquí, obviamente, se comprime mucho con pérdida, pero en especial después de pelear con Sussman a través de la fantástica inducción de Bałaban, tuve que pensar para mis adentros en lo difícil que sería pelear por algún tipo de $\mathbb{F}_1$ a la manera de, por ejemplo, Borger.

⁶ ¡¡Esto sigue siendo bastante fuerte!! Creo que de ahí se sigue la anulación de varios grupos $K$ de $\mathbb{Z}$, y ¿la ciclicidad hasta 100 más o menos, quizá? Yo tenía Lichtenbaum, así que sabía que tendríamos mucha holgura al pelear con estos $K$.

⁷ Este es el tipo de truco que, intuitivamente, me resulta obvio que va a ser innecesario.
