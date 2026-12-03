# language: es
# Registro previo: prereg/TC014-alpoge-cifras-y-cierre-de-imports.md (commit be3942f)
# Resultados: experiments/TC014/RESULTADOS.md
# Evidencia: evidence/TC014/

@HU-ALP-2 @alpoge
Característica: Las cifras publicadas de la prueba de Alpöge cuadran y todo el archivo está en el camino de Main
  Como revisor de la prueba de Alpöge
  Quiero contar archivos, líneas y declaraciones y calcular qué módulos importa Main de verdad
  Para saber qué parte del archivo hay que auditar y si las cifras de la prensa son ciertas

  Antecedentes:
    Dado el árbol lean/src extraído de "lean.tar.gz" de alpo.ge (SHA-256 "9631b4f0…49c7fc")
    Y el MacBook Pro de Cristian (macOS 26.6.2 arm64, Python 3.14.7)
    Y el recibo "evidence/TC014/TC014.run.json" dice "cambios_sin_commit: true" por evidencia de TC013 y TC016 sin commitear; cierre.py sí estaba commiteado

  @CA-ALP2.1 @TC014 @cumple
  Esquema del escenario: Las cifras y los imports cuadran
    Cuando compruebo "<hipótesis>"
    Entonces observo "<observado>" y el veredicto es PASS
    Y la evidencia queda en "evidence/TC014/TC014.json"
    Pero las declaraciones son un conteo textual, no el conteo del entorno compilado

    Ejemplos:
      | hipótesis                                                 | observado                                     |
      | H1 · 175 187 archivos .lean y 17 374 215 líneas            | 175 187 y 17 374 215                          |
      | H2 · entre 0,9 M y 1,2 M declaraciones                     | 1 061 425                                     |
      | H3 · 0 imports sin resolver                               | 0; externos usados: Mathlib, Lean y Batteries |
      | H5 · CutCptCopy está en el cierre de Main                  | sí                                            |

  @CA-ALP2.2 @TC014 @falla
  Escenario: Se predijo que había módulos que Main no usa, y no hay ninguno
    Dado la predicción H4: el cierre de imports desde Main tiene menos de 175 187 módulos
    Cuando calculo el cierre desde Main
    Entonces el cierre tiene 175 187 módulos y 0 quedan fuera
    Y la predicción falló
    Y la evidencia queda en "evidence/TC014/TC014.json"
    Pero el cierre de imports no es el cierre de dependencias de las declaraciones: un módulo importado puede no aportar nada al teorema

  @CA-ALP2.3 @TC014 @cumple
  Esquema del escenario: La herramienta del cierre ve los cambios
    Dado el control "<control>"
    Cuando calculo el cierre
    Entonces da "<observado>", como se esperaba
    Y la evidencia queda en "evidence/TC014/TC014.json"
    Pero C2 y C3 se hicieron cambiando en memoria la lista de imports de Main, no sobre una copia del árbol como decía el registro: prueban el cálculo, no la lectura del archivo

    Ejemplos:
      | control                                                 | observado                                     |
      | C1 · árbol sintético de 6 módulos                        | cierre desde A = {A, B, C, D}; 1 sin resolver |
      | C2 · sin import Supplements.Kernels.MainTheoremsAll      | cierre = {Main, Statements}                   |
      | C3 · con import Supplements.NoExiste                     | 1 sin resolver más                            |

  @CA-ALP2.4 @TC014 @pendiente
  Escenario: La cifra de declaraciones revisadas por nanoda
    Dado la cifra de terceros «1 484 729 declaraciones revisadas por nanoda» (Waterloo)
    Cuando haya build
    Entonces se podrá comprobar
    Pero hoy no tiene recibo: no está en evidence/TC014/
    # Sigue INCONCLUSIVE sin build (experiments/TC014/RESULTADOS.md).
