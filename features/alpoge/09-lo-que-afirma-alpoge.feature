# language: es
# Fuente: https://alpo.ge/remark.pdf (SHA-256 3fc97784b71ddd44ff8aa0a177e99622a1c61b13cfa843a0989ee4a7a0cfeb8d)
# Traducción no oficial: docs/alpoge/remark.es.md
# Revisión: docs/alpoge/REVISION-remark.md
# Sin registro previo: es una lectura de la nota contra la evidencia que ya existe, no un experimento nuevo.
# La hizo una IA (Claude Code, Opus 5.5) a pedido de Cristian Guerra. No es una revisión por pares ni una reproducción independiente.

@HU-ALP-NOTA @alpoge
Característica: Lo que afirma Alpöge en su nota se separa en medido, pendiente y no comprobable
  Como revisor de la prueba de Alpöge
  Quiero poner cada afirmación de su nota del 20-nov-2026 frente a la evidencia del repo
  Para saber qué ya medimos, qué falta medir y qué no está a nuestro alcance

  Antecedentes:
    Dado la nota "remark.pdf" de alpo.ge, de 4 páginas, con SHA-256 "3fc97784…eb8d", igual al de docs/CONTEXTO-ALPOGE.md
    Y su traducción no oficial en "docs/alpoge/remark.es.md"
    Y la evidencia de TC013, TC014, TC015, TC016, TC018, TC023, B0, B1-b, TC017-c, TC020, TC021-c2 y TC021-c3

  @A1 @no-comprobable
  Escenario: A1 · La hipótesis de Riemann pide control óptimo sobre los primos y guía a los matemáticos desde hace 150 años
    Dado que la nota lo dice como contexto en el primer párrafo
    Cuando busco un caso del repo que lo mida
    Entonces no hay ninguno, y la cifra de 150 años queda sin confirmar
    Pero no comprobable no quiere decir falso

  @A2 @TC013 @cumple
  Escenario: A2 · La prueba está en las 14 partes que enlaza la nota 1
    Dado la nota 1, que enlaza "lean.tar.gz.part01" a "part14"
    Cuando bajo las partes, las uno y calculo los hashes
    Entonces hay 14 partes y unidas dan "lean.tar.gz" de 239 275 554 bytes con SHA-256 "9631b4f0…49c7fc"
    Y el árbol tiene 175 190 archivos, igual archivo por archivo al manifiesto de tamnd
    Y la evidencia queda en "evidence/TC013/TC013.json" y en "docs/CONTEXTO-ALPOGE.md"
    Pero que el archivo sea el que se enlaza no dice nada de si la prueba es correcta

  @A3 @TC018 @TC023 @cumple
  Escenario: A3 · Lo que se prueba es la hipótesis de Riemann
    Dado "Main.lean" con "theorem riemannHypothesis : RiemannHypothesis := rhOfAll", sin premisas
    Cuando reviso el enunciado con los mutantes de TC018 y la zeta con TC023
    Entonces "RiemannHypothesis" es la definición de Mathlib y "RiemannZetaZerosOnLine = RiemannHypothesis := rfl" compila
    Y cambiar 1/2 por 1/3 o quitar «no trivial» da enunciados que Lean refuta
    Y el "riemannZeta" de Mathlib es la zeta clásica, con los 100 primeros ceros a menos de 4,99·10⁻¹⁰ de la tabla de Odlyzko
    Y la evidencia queda en "evidence/TC018-b/TC018.json", "evidence/TC023/lean.tsv" y "evidence/TC023/numeros.json"
    Pero esto mide el enunciado, no la prueba

  @A4 @B1 @TC017 @TC020 @TC021 @cumple
  Escenario: A4 · Es una prueba: Lean la acepta entera
    Dado que B1-b compiló los 175 187 módulos con exit 0 y 0 líneas "error:"
    Y que TC017-c recalculó los axiomas desde las pruebas: solo "propext", "Classical.choice" y "Quot.sound"
    Cuando con-leche, un revisor escrito aparte del kernel de Lean, revisa los 5 teoremas de "Main" y todo lo que usan (TC021-c2, 3-dic)
    Entonces acepta las 1 468 414 declaraciones, con código 0
    Y con "--compare" confirma que "Main" demuestra los 5 enunciados del desafío con el mismo tipo, y rechaza el mutante M1 (TC021-c3)
    Y la evidencia queda en "experiments/TC021-c/RESULTADOS-c2.md", "experiments/TC021-c/RESULTADOS-c3.md" y "evidence/TC021-c2/"
    Pero Comparator, nanoda y lean4lean siguen sin veredicto por memoria (TC019-b2, TC021), y la caché envenenada de TC022 no se corrió
    Pero aunque dos revisores la acepten, que las matemáticas sean correctas lo tienen que revisar personas

  @A5 @B1 @TC017 @TC018 @TC021 @cumple
  Escenario: A5 · El método resuelve la hipótesis de Riemann generalizada
    Dado que en Lean la GRH son tres definiciones del autor sobre funciones L de Dirichlet, sin equivalente en Mathlib
    Y que TC018 mató los mutantes M4 y M5 y halló que la cláusula "(χ ≠ 1 ∨ s ≠ 1)" sobra en matemáticas
    Cuando mido los tres teoremas de Dirichlet de "Main.lean" como A4 y A7
    Entonces compilan, usan solo los tres axiomas estándar y con-leche los acepta (TC021-c2)
    Y demuestran exactamente sus enunciados de "Statements.lean" (TC021-c3)
    Y la evidencia queda en "evidence/TC018-b/TC018.json" y "experiments/TC021-c/RESULTADOS-c3.md"
    Pero la nota dice «GRH» sin más, y lo que está en Lean es solo para funciones L de Dirichlet

  @A6 @no-comprobable
  Escenario: A6 · Con más tiempo espera también la hipótesis de Riemann extendida
    Dado que es una expectativa sobre el futuro
    Cuando leo los cinco teoremas de "experiments/TC018/entradas-alpoge/Main.lean"
    Entonces ninguno es sobre otra función que ζ o las L de Dirichlet, lo que cuadra con que no está hecha
    Pero una expectativa no se puede medir

  @A7 @TC015 @TC016 @TC017 @TC020 @cumple
  Escenario: A7 · Los argumentos están formalizados sin suposiciones
    Dado que los cinco teoremas de "Main.lean" no tienen premisas
    Y que los dos escáneres de texto dan 0 "sorry", "axiom" y "native_decide"
    Pero esos escáneres dejan pasar 3 de 10 trampas y "CutCptCopy" crea declaraciones que no están en el texto
    Cuando corro "#print axioms" sobre el build de B1-b y recalculo los axiomas de todo el entorno desde las pruebas (TC017-c, 30-nov)
    Entonces los cinco teoremas usan solo "propext", "Classical.choice" y "Quot.sound"
    Y ninguna de las 1 905 921 constantes del proyecto declara un axioma ni depende de otro, incluidas las que crea "CutCptCopy"
    Y la evidencia queda en "evidence/TC017-c/" y "experiments/TC017/RESULTADOS.md"
    Pero los axiomas dicen de qué depende la prueba, no si el kernel la revisó bien (TC021) ni si una trampa en el fondo se vería (TC020)

  @A8 @no-comprobable
  Escenario: A8 · Claude lo superó cerca de la meta y él guio hasta la situación análoga al modelo de juguete
    Dado que es sobre el proceso entre el autor y Claude
    Cuando busco un registro publicado de ese proceso
    Entonces no hay ninguno
    Pero no comprobable no quiere decir falso

  @A9 @no-comprobable
  Escenario: A9 · El método imita la multiplicidad de Stepanov con una cadena de levantamientos theta de longitud √X que sugirió Claude
    Dado que es matemática de fondo y una parte del proceso
    Cuando busco un caso del repo que lo mida
    Entonces no hay ninguno, y si el árbol de Lean tiene esa cadena queda sin confirmar
    Pero no evaluamos las matemáticas

  @A10 @no-comprobable
  Escenario: A10 · El argumento tiene muchísimas matemáticas y se simplificará masivamente
    Dado que es una opinión y una expectativa
    Cuando busco cómo medirlo
    Entonces no hay forma
    Pero no comprobable no quiere decir falso

  @A11 @TC014 @cumple
  Escenario: A11 · El argumento es increíblemente largo
    Cuando cuento el árbol de "lean/src"
    Entonces hay 175 187 archivos ".lean", 17 374 215 líneas y 1 061 425 declaraciones contadas sobre el texto
    Y los 175 187 módulos están en el cierre de imports de "Main"
    Y la evidencia queda en "evidence/TC014/TC014.json"
    Pero «increíblemente» es un juicio; lo medido son las cifras

  @A12 @B1 @TC017 @cumple
  Escenario: A12 · La formalización está terminada
    Dado que B0 compiló 2 014 módulos sin errores y que el texto no tiene "sorry"
    Cuando B1-b compila los 175 187 módulos y TC017-c recalcula los axiomas de todo el entorno
    Entonces compila entera, con 0 líneas "error:", y ninguna constante depende de "sorryAx" ni de un axioma del proyecto
    Y la evidencia queda en "experiments/B1/RESULTADOS.md" y "experiments/TC017/RESULTADOS.md"
    Pero compilar con código 0 no es «demostrado»: aquí ya compilaron "sorry" y teoremas de tipo False

  @A13 @no-comprobable
  Escenario: A13 · Es rutina producir un documento enorme e ilegible con suficiente detalle
    Dado que ese documento no está publicado
    Cuando busco cómo medirlo
    Entonces no hay forma
    Pero no comprobable no quiere decir falso

  @A14 @no-comprobable
  Escenario: A14 · Las circunstancias del anuncio: el domingo, Dario, la restricción y la visión cínica
    Dado que son hechos internos y opiniones sin registro público
    Cuando reviso solo el calendario
    Entonces el 15-nov-2026 fue domingo y el paso «GRH» de la cronología es del lunes 16
    Pero eso solo dice que las fechas cuadran entre sí, no que lo demás sea cierto

  @A15 @TC013 @TC014 @cumple
  Escenario: A15 · Decidió presentar solo Lean
    Dado que en alpo.ge están las 14 partes y la nota, sin paper
    Cuando comparo el total de archivos del árbol con los ".lean"
    Entonces hay 175 190 archivos y 175 187 son ".lean"
    Y la evidencia queda en "evidence/TC013/TC013.json", "evidence/TC014/TC014.json" y "experiments/TC013/tamnd/SOURCE.md"
    Pero qué son exactamente los 3 archivos restantes queda sin confirmar, y no podemos descartar un documento que no se publicó

  @A16 @no-comprobable
  Escenario: A16 · El documento llegó a más de 250 000 páginas y Claude lo llamó el «libro» de GRH
    Dado que el documento no está publicado
    Cuando busco cómo medirlo
    Entonces no hay forma
    Pero no comprobable no quiere decir falso

  @A17 @no-comprobable
  Escenario: A17 · Opiniones sobre resultados de OpenAI: Ehrhart, Navier-Stokes y el argumento de Siegel
    Dado que son opiniones y matemática de fondo fuera de este repo
    Cuando busco un caso del repo que las mida
    Entonces no hay ninguno
    Pero no juzgamos esas opiniones

  @A18 @no-comprobable
  Escenario: A18 · Tenía una prueba solo de signo de Weil y Deligne con qN = M^k + R
    Dado que es matemática de fondo, con un esbozo en la nota 3
    Cuando busco un caso del repo que la mida
    Entonces no hay ninguno, y si está formalizada en el árbol queda sin confirmar
    Pero no evaluamos las matemáticas

  @A19 @no-comprobable
  Escenario: A19 · Con multiplicidad 2 en O(2, n) y más levantamientos theta «íbamos a ganar»
    Dado que es matemática de fondo y una apreciación del momento
    Cuando busco cómo medirlo
    Entonces no hay forma
    Pero no evaluamos las matemáticas

  @A20 @no-comprobable
  Escenario: A20 · Domina poco las formas automorfas en grupos de rango superior
    Dado que es una autodescripción
    Cuando busco cómo medirlo
    Entonces no hay forma
    Pero no comprobable no quiere decir falso

  @A21 @no-comprobable
  Escenario: A21 · Puede haber elecciones subóptimas y vendrán argumentos cortos; el truco de Behrend será innecesario
    Dado que son expectativas
    Cuando busco cómo medirlas
    Entonces no hay forma
    Pero no comprobable no quiere decir falso

  @A22 @no-comprobable
  Escenario: A22 · La cronología la dio Claude tras una búsqueda exhaustiva y es aproximada
    Dado que no hay historial publicado de git ni de las conversaciones
    Cuando leo la cronología de la sección 2
    Entonces no va en orden de fecha: el paso 6 (10/8/26) va después del 5 (10/20/26)
    Pero el autor ya avisa que es aproximada y que parafrasea un resumen que «podría no tener ningún sentido»

  @A23 @no-comprobable
  Esquema del escenario: A23 · Los 20 pasos de la cronología
    Dado el paso "<paso>" con fecha "<fecha>"
    Cuando busco un caso del repo que lo mida
    Entonces no hay ninguno, y si el árbol de Lean tiene un módulo para ese paso queda sin confirmar
    Pero no evaluamos las matemáticas

    Ejemplos:
      | paso                                                           | fecha     |
      | A23.1 · Determinante de Stepanov                               | 10/6/26   |
      | A23.2 · D^p ≡ 0 en una curva CM; divisibilidad de D^a·θ(0)/Ω^a | 10/9/26   |
      | A23.3 · qN = M^k + R con la cuádrica «camino»                  | 10/19/26+ |
      | A23.4 · W(1_S) ≥ 0 con un determinante                         | 10/6/26+  |
      | A23.5 · Suma de Λ; signo de Guinand-Weil                       | 10/20/26  |
      | A23.6 · W(1_(0,1] + (~X^η)·1_(0,1/X]) ≥ 0 da > 1 − η           | 10/8/26   |
      | A23.7 · Determinantes con periodos GGP                         | 10/14/26  |
      | A23.8 · Levantamientos theta iterados, m del orden de √X       | 11/15/26  |
      | A23.9 · Chowla-Selberg, Weyl y la masa de Siegel               | 11/15/26  |
      | A23.10 · Cota inferior de la divisibilidad                     | 11/15/26  |
      | A23.11 · Torre de Iwasawa por analogía con F_(q^n)/F_q         | 10/6/26   |
      | A23.12 · Balancín: periodo de Bessel (Rallis)                  | 11/15/26  |
      | A23.13 · Desigualdad de pendientes de Bost                     | 10/6/26   |
      | A23.14 · «Costo» de cada levantamiento: 2/3 a priori           | 11/15/26  |
      | A23.15 · Estructura entera a través de los caracteres de Hecke | 11/15/26  |
      | A23.16 · Fórmula de traza relativa                             | 10/14/26  |
      | A23.17 · Clases en H^1 y debilitamiento de Vandiver            | 11/15/26  |
      | A23.18 · Covolúmenes y congruencias                            | 11/15/26  |
      | A23.19 · Torre de Iwasawa con Behrend                          | 10/19/26  |
      | A23.20 · GRH (el resultado es A5)                              | 11/16/26  |

  @A24 @no-comprobable
  Escenario: A24 · «El Lean debería bastar para aclararlo todo»
    Dado que establecer el resultado es A4, medida el 3-dic
    Cuando pregunto si 17 374 215 líneas aclaran el argumento a quien lo lee
    Entonces no hay forma de medirlo
    Pero no comprobable no quiere decir falso

  @A25 @no-comprobable
  Escenario: A25 · El debilitamiento de Vandiver implicaría la anulación de varios grupos K de ℤ
    Dado que es matemática de fondo, dicha con dudas («creo», «quizá»)
    Cuando busco un caso del repo que la mida
    Entonces no hay ninguno
    Pero no evaluamos las matemáticas
