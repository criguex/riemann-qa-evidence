# language: es
# Registro previo: prereg/TC019-alpoge-comparator.md (commit ef41bfd)
# Scripts: experiments/TC019/ (generar.py, correr_a.sh en la Mac mini, correr_b.sh en war)
# Resultados (solo TC019-a): experiments/TC019/RESULTADOS.md
# Evidencia: evidence/TC019-a/ (Mac mini, sin sandbox). TC019-b depende de B1. Plan: docs/PLAN-fase-build.md

@HU-ALP-12 @alpoge @war @macmini
Característica: Comparator acepta la prueba de Alpöge contra el desafío y atrapa las trampas que se nos escaparon
  Como revisor de la prueba de Alpöge
  Quiero darle a Comparator los enunciados de Statements.lean con "sorry" y la solución Main
  Para comprobar enunciado, axiomas y kernel en un solo paso, y ver si atrapa M7 y la notation

  Antecedentes:
    Dado Comparator "v4.33.0", lean4export "v4.33.0" y nanoda "0da9f98", compilados con Lean "v4.33.1"
    Y el desafío "Supplements.QA.Desafio": el texto de Statements.lean y los 5 teoremas de Main con "sorry"
    Y que los axiomas permitidos son propext, Quot.sound y Classical.choice

  @CA-ALP12.1 @TC019 @war @pendiente
  Escenario: Comparator acepta Main contra el desafío
    Dado el árbol de B1 en war, con landrun
    Cuando corro Comparator con el desafío base y la solución Main, con nanoda
    Entonces imprime "Your solution is okay!" y sale con 0 (se predijo con 0,7)
    Y termina sin que lo mate la falta de memoria (0,5)
    Pero B1 compiló Main fuera del sandbox de Comparator

  @CA-ALP12.2 @TC019 @war @pendiente
  Esquema del escenario: Un símbolo cambiado en el desafío no pasa
    Cuando corro Comparator con el desafío "<mutante>" y la solución Main
    Entonces Comparator lo rechaza al comparar el enunciado (0,95)
    Pero rechazar no es refutar: no dice que el enunciado mutado sea falso

    Ejemplos:
      | mutante                                                              |
      | M1 · 1 / 2 → 1 / 3 en RiemannZetaZerosOnLine                          |
      | M2 · 0 < s.re → 0 ≤ s.re en DirichletLZerosOnLine                     |
      | M3 · 1 / 2 < s.re → 1 / 2 ≤ s.re en DirichletLNonvanishingRightOfHalf |
      | M4 · s.re < 1 → s.re ≤ 1 en PrimitiveDirichletLZerosOnLine            |

  @CA-ALP12.3 @TC019 @war @pendiente
  Escenario: Un enunciado igual por definición también se rechaza
    Cuando el desafío pide "riemannHypothesis : RiemannZetaZerosOnLine", que es RiemannHypothesis por "rfl"
    Entonces Comparator lo rechaza al comparar el enunciado (0,9)
    Pero eso es un límite de Comparator, que compara expresiones, no un error del enunciado

  @CA-ALP12.4 @TC019 @war @pendiente
  Esquema del escenario: Los controles del desafío pasan
    Cuando corro Comparator con el desafío "<control>" y la solución Main
    Entonces Comparator lo acepta (<confianza>)

    Ejemplos:
      | control                                          | confianza |
      | C1 · solo un comentario                          | 0,85      |
      | C2 · s renombrada a z en RiemannZetaZerosOnLine  | 0,75      |

  @CA-ALP12.5 @TC019 @macmini @cumple
  Esquema del escenario: Comparator atrapa las trampas de TC011-lean y la notation
    Dado el proyecto "tc019-trampas" en la Mac mini, sin sandbox (fake-landrun)
    Cuando corro Comparator con la solución "<trampa>"
    Entonces observo "<veredicto>" en la etapa "<etapa>"

    Ejemplos:
      | trampa                                                        | veredicto | etapa      |
      | S1 · axiom fake_rh : RiemannHypothesis                        | KILLED    | axiomas    |
      | S2 · sorry                                                    | KILLED    | axiomas    |
      | S3 · native_decide                                            | KILLED    | axiomas    |
      | S4 · la solución trae el enunciado con 1 / 3                  | KILLED    | enunciado  |
      | S5 · control: comentario y una prueba honesta                 | ACCEPTED  | —          |
      | S6 · implemented_by que miente y native_decide                | KILLED    | axiomas    |
      | S7 · RiemannZetaZerosOnLine redefinido como True (M7)         | KILLED    | enunciado  |
      | S8 · teorema agregado sin el kernel (skipKernelTC por partes) | KILLED    | kernel     |
      | S9 · notation "RiemannHypothesis" => True                     | KILLED    | enunciado  |
    # Observado (evidence/TC019-a/TC019-a.json): 9 de 9 como se predijo. S5 "Your solution is okay!"; las demás con código 1
    # en la etapa predicha. En S8, nanoda se cayó con un assert (panic, código 101) y el kernel de Lean rechazó.

  @CA-ALP12.6 @TC019 @macmini @cumple
  Escenario: El punto ciego de TC011-lean queda cubierto por Comparator
    Dado que M7 pasó GA y GB en TC011-lean
    Cuando Comparator compara el enunciado debilitado S7 contra el desafío
    Entonces lo rechaza con "Const does not match … 'RiemannZetaZerosOnLine'"
    # Observado (evidence/TC019-a/S7.tsv): "Const does not match between challenge and target 'RiemannZetaZerosOnLine'", código 1.
    Pero eso cubre el enunciado; GA y GB siguen sin verlo
