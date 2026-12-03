# language: es
# Registro previo: prereg/TC018-alpoge-mutantes-del-enunciado.md (commit 1cf6e7f); M3d: prereg/TC018-m3-caso-N-mayor-que-1.md (commit 92bd255)
# Resultados: experiments/TC018/RESULTADOS.md; M3d: experiments/TC018-m3/RESULTADOS.md
# Evidencia: evidence/TC018-b/ (la buena) y evidence/TC018/ (la que se cayó en el resumen); videos en evidence/TC018/video/; M3d: evidence/TC018-m3/ (video en evidence/TC018-m3/video/)

@HU-ALP-6 @alpoge @macmini
Característica: Cada símbolo del enunciado de Alpöge hace trabajo, o se sabe cuál sobra
  Como revisor de la prueba de Alpöge
  Quiero cambiar un símbolo de cada enunciado de Statements.lean y pedirle a Lean que refute el mutante
  Para saber si el enunciado dice lo que parece, sin depender de la prueba que lo demuestra

  Antecedentes:
    Dado "Statements.lean" de Alpöge, copiado byte a byte (SHA-256 "79ef7ca7…47bf", igual al manifiesto de tamnd 54f24d40)
    Y la versión de Lean "4.33.1" y Mathlib en el commit "0df444a", con la caché oficial
    Y la Mac mini de Cristian (Apple M2 Pro, 10 núcleos, 16 GB, Darwin 25.2.0)
    Y una guarda que falla si un teorema puente depende de "rhOfAll", "allChi", "claimAll" o "critAll", o de un módulo fuera de Mathlib y del proyecto
    Y que cada teorema puente solo cuenta si su "#print axioms" es propext, Classical.choice y Quot.sound
    Y que la función Z de Hardy se copió de Mathlib v4.36.0, porque 0df444a no la trae

  @CA-ALP6.1 @TC018 @cumple
  Esquema del escenario: Los controles responden
    Cuando corro el control "<control>"
    Entonces observo "<observado>", como se predijo
    Y la evidencia queda en "evidence/TC018-b/TC018.json"
    Pero un control que pasa no dice nada sobre la prueba de Alpöge

    Ejemplos:
      | control                                                        | observado                                                        |
      | C0 · Statements.lean original compila                          | exit 0 (Statements en 90 s) y los 5 hashes iguales a los de tamnd |
      | C1 · RiemannZetaZerosOnLine = RiemannHypothesis := rfl          | compila, guarda OK, axiomas estándar                             |
      | C2 · la guarda ve los señuelos                                 | C2a, C2b, C2c y la guarda original fallan; el control C2e pasa   |
      | C3 · las versiones del manifiesto son las de Alpöge            | coinciden los 9 paquetes                                         |
      | K-EQ · 1 / 2 cambiado por 2⁻¹                                  | EQUIVALENT                                                       |

  @CA-ALP6.2 @TC018 @cumple
  Escenario: M2 · Sin «no trivial» el enunciado es falso
    Dado el mutante M2 de "RiemannZetaZerosOnLine" sin la cláusula de ceros triviales
    Cuando le pido a Lean que demuestre su negación
    Entonces Lean la demuestra con ζ(−2) = 0 ("m2_refutado")
    Y el veredicto es KILLED, como se predijo

  @CA-ALP6.3 @TC018 @cumple
  Escenario: M4 · Con 0 ≤ Re s el enunciado de Dirichlet es falso
    Dado el mutante M4 de "DirichletLZerosOnLine" con "0 ≤ s.re"
    Cuando le pido a Lean que demuestre su negación con N = 2, χ trivial y s = 0
    Entonces Lean la demuestra porque el factor de Euler (1 − 2^(−s)) se anula en s = 0 ("m4_refutado")
    Y el veredicto es KILLED, como se predijo
    Pero esto también muestra que "0 < s.re" sí trabaja: el enunciado incluye caracteres no primitivos

  @CA-ALP6.4 @TC018 @cumple
  Esquema del escenario: La recta movida y el borde ½ caen con un cero que certifica FLINT
    Dado el mutante "<mutante>"
    Cuando Lean demuestra "si Z(14)·Z(15) < 0, el mutante es falso"
    Y FLINT da Z(14) = −0,10562626777988… y Z(15) = 0,71994239134213…, con el producto entero bajo 0 a 128 bits
    Entonces el veredicto es KILLED condicional, como se predijo
    Pero el signo de Z lo decide FLINT, no el núcleo de Lean

    Ejemplos:
      | mutante                                                   |
      | M1 · RiemannZetaZerosOnLine con s.re = 1 / 3              |
      | M5 · DirichletLNonvanishingRightOfHalf con 1 / 2 ≤ s.re   |

  # Estado al 2026-11-25 (noche): EQUIVALENT demostrado en Lean (TC018-m3, evidence/TC018-m3/TC018-m3.json).
  # En TC018-b el caso N ≥ 2 había quedado INDECIDIDO en Lean, como se predijo entonces.
  @CA-ALP6.5 @TC018 @TC018-m3 @cumple @equivalente
  Escenario: M3 · Quitar (χ ≠ 1 ∨ s ≠ 1) solo toca un valor basura, y ese valor nunca es 0
    Dado el mutante M3 de "DirichletLNonvanishingRightOfHalf" sin "(χ ≠ 1 ∨ s ≠ 1)"
    Cuando le pido a Lean que lo compare con el original
    Entonces Lean demuestra "M3 ↔ (original ∧ ∀ N, LFunction (1 : DirichletCharacter ℂ N) 1 ≠ 0)"
    Y Lean demuestra el caso N = 1, que es ζ(1) ≠ 0
    Y en TC018-b el caso N ≥ 2 quedó INDECIDIDO en Lean, como se predijo entonces
    Y FLINT, por el límite que define ese valor en Mathlib, lo da distinto de 0 para N = 1 a 30 (agregado sin predicción)
    Y en TC018-m3 Lean calcula el valor basura para todo N y demuestra que es positivo para N ≥ 2, como se predijo
    Y Lean demuestra "M3 ↔ original" (m3_equivalente) con solo propext, Classical.choice y Quot.sound
    Y la evidencia está en "evidence/TC018-m3/TC018-m3.run.json", con código 0 y 3 de 3 filas como se predijo
    Pero el valor depende de la convención x/0 = 0 de Mathlib 0df444a, no de la función L

  @CA-ALP6.6 @TC018 @falla
  Escenario: La primera corrida se cayó en el resumen
    Dado la corrida registrada "TC018"
    Cuando todos los pasos de Lean y FLINT terminan con el código esperado
    Entonces "resumen.py" se cae con "ValueError" por una tupla que perdió su "False" en un reemplazo de texto
    Y el recibo "evidence/TC018/TC018.run.json" queda con código 1 y "resultados_faltantes"
    Y la corrida se repite como "TC018-b" con un script nuevo, sin tocar la primera
    Pero el chequeo 2 de "verificar.py" va a fallar por ese recibo hasta que Cristian decida qué hacer
