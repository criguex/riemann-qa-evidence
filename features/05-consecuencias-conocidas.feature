# language: es
# Requisito: REQ-RH-003 · Consecuencias conocidas (von Koch, Mertens, Robin) (TRAZABILIDAD.md). Casos del plan: TC-006, TC-007 y TC-008
# Registro previo: prereg/TC006-pi-contra-li.md (commit e000b9e); prereg/TC007-robin-hasta-1e9.md (commit 7ce2e98); prereg/TC008-tabla-x049.md (commit b1c04ab)
# Resultados: experiments/TC006/RESULTADOS.md, experiments/TC007/RESULTADOS.md, experiments/TC008/RESULTADOS.md
# Evidencia: evidence/TC006/, evidence/TC007/, evidence/TC008/
# Las cifras de memoria de TC006 se confirmaron después en la fuente: ver features/09-fuentes.feature (F1).

@HU-03 @REQ-RH-003
Característica: Las consecuencias conocidas de la hipótesis se cumplen en rangos finitos
  Como revisor de las consecuencias numéricas de la hipótesis
  Quiero comprobar la cota de Schoenfeld para π(x) y la desigualdad de Robin hasta donde alcance el cómputo
  Para tener evidencia medida, sabiendo que un rango finito no demuestra nada

  Antecedentes:
    Dado un contenedor Linux x86_64 con rustc 1.97.0, Python 3.13.18 y python-flint 0.9.0
    Y mpmath 1.3.0, no 1.4.1 como decía el encargo (FINDINGS.md, F1)

  @CA-03.1 @TC006 @cumple
  Esquema del escenario: π(x) cumple la cota de Schoenfeld en los puntos probados
    Cuando compruebo "<hipótesis>"
    Entonces observo "<observado>"
    Y el veredicto es PASS
    Y la evidencia queda en "evidence/TC006/tc006.json"
    Pero la cota se probó en enteros, no en x reales entre enteros

    Ejemplos:
      | hipótesis                                         | observado                                                          |
      | H1 · la criba y Lucy dan el mismo π(x)              | 89 puntos solapados (x ≤ 10¹¹), 0 discrepancias                    |
      | H2 · π(10^k) igual a la tabla, k = 1…12            | 12 de 12; π(10¹²) = 37 607 912 018                                 |
      | H3 · Schoenfeld en los puntos con x ≥ 2657         | 69 puntos, 0 violaciones; cociente máximo 0,972 en x = 2658        |
      | H4 · Schoenfeld en todo entero 2657 ≤ x ≤ 10⁶       | 997 344 enteros, 0 violaciones                                     |
      | H5 · el mayor x < 2657 que viola es 2656           | 2656 (cociente 1,0187)                                             |
      | H6 · la forma del plan (√x ln x)                   | 0 violaciones, 0 indeterminados                                    |

  @CA-03.2 @TC006 @cumple
  Esquema del escenario: Los controles de TC006 responden
    Dado el control "<control>"
    Cuando lo corro
    Entonces observo "<observado>"
    Y la evidencia queda en "evidence/TC006/tc006.json"
    Pero FLINT calcula li y es a la vez guardián; C3 usa mpmath como contraste

    Ejemplos:
      | control                                    | observado                                   |
      | C1 · envolvente x^0,3, más apretada         | 89 de 96 puntos violan; la primera en x = 10 |
      | C2 · cotas sintéticas 1,0001 y 0,9999       | viola / cumple / indeterminado              |
      | C3 · li de FLINT contra mpmath              | 0 puntos malos de 96                        |
      | C4 · numpy como tercera criba               | 67 puntos, 0 discrepancias                  |

  @CA-03.3 @TC006 @falla
  Escenario: La envolvente apretada falló antes de lo supuesto
    Dado el control C1, con la envolvente x^0,3
    Cuando lo corro
    Entonces falla primero en x = 10, no cerca de 10⁴ como se supuso al registrar
    Y la evidencia queda en "evidence/TC006/tc006.json"
    Pero el control respondió: bastaba con que fallara en algún punto

  @CA-03.4 @TC006 @cumple
  Esquema del escenario: Los mutantes de π, li y la constante mueren
    Dado el mutante "<mutante>"
    Cuando corro con puntos ≤ 10⁹
    Entonces fallan "<guardianes>" y el mutante queda KILLED
    Y la evidencia queda en "evidence/TC006/TC006-<id>.run.json"
    Pero "<nota>"

    Ejemplos:
      | id  | mutante                                   | guardianes       | nota                                                         |
      | MS1 | la criba pierde el primer impar del segmento | H1, H2, C4     | como se predijo                                              |
      | ML1 | Lucy cuenta el 1 como primo               | H1, H2, H3, C4   | H3 no estaba previsto                                        |
      | MB1 | 1/(8π) cambiado por 1/(80π)               | H3, H4           | H4 no estaba listado                                         |
      | ML2 | Li = li − li(2) en FLINT                  | C3, H5           | la cota sola (H3, H4, H6) no distingue li de Li: punto ciego |

  @CA-03.5 @TC006 @bloqueado
  Escenario: Demostrar en Lean que la hipótesis implica la cota de Schoenfeld
    Dado que el plan pide la parte formal de TC-006
    Cuando se busca cómo demostrarlo en Lean hoy
    Entonces queda BLOQUEADA (DEF-02)
    Y no hay corrida formal: la parte numérica queda en "evidence/TC006/tc006.json"
    Pero la parte numérica no demuestra la cota: solo la comprueba en un rango finito

  @CA-03.6 @TC007 @cumple
  Esquema del escenario: Robin se cumple entre 5041 y 10⁹
    Cuando compruebo "<hipótesis>"
    Entonces observo "<observado>"
    Y el veredicto es PASS
    Y la evidencia queda en "evidence/TC007/tc007.json"
    Pero Robin para todo n > 5040 equivale a la hipótesis: una comprobación hasta 10⁹ no la establece (DEF-11)

    Ejemplos:
      | hipótesis                                    | observado                                                              |
      | H1 · 0 violaciones en [5041, 10⁹]             | 0 violaciones, 0 dudosos, 0 indeterminados                             |
      | H2 · máximo entre 1,7550 y 1,7570 en n = 10080 | 1,7558143389252967 en n = 10080 (ya visto en una prueba de humo)      |
      | H3 · sympy da el mismo σ(n)                   | 110 000 valores, 0 discrepancias                                       |
      | H4 · la suma de σ(n) hasta 10⁹ es la exacta   | 822467034112360628 en ambas                                            |

  @CA-03.7 @TC007 @cumple
  Esquema del escenario: Los controles de Robin responden
    Dado el control "<control>"
    Cuando lo corro
    Entonces observo "<observado>"
    Y la evidencia queda en "<evidencia>"
    Pero en la corrida principal la ruta de bolas no se usó: no hubo casos dudosos

    Ejemplos:
      | control                                         | observado                                              | evidencia                     |
      | C1 · ruta de bolas, ε = 0,02 y N = 10⁸           | 2 dudosos (10080 y 55440), ambos cumplen; 0 violaciones | evidence/TC007/tc007-C1.json  |
      | C2 · los 27 fallos de MathWorld hasta 10⁵        | 27 encontrados; 0 faltan, 0 de más                     | evidence/TC007/tc007.json     |

  @CA-03.8 @TC007 @cumple
  Esquema del escenario: Los mutantes de σ y de la constante mueren
    Dado el mutante "<mutante>"
    Cuando corro con N = 10⁷
    Entonces fallan "<guardianes>" y el mutante queda KILLED
    Y la evidencia queda en "evidence/TC007/tc007-<id>.json"
    Pero la muestra de sympy (10⁴ valores) no ve M3: solo lo ve la suma global

    Ejemplos:
      | id | mutante                                           | guardianes          |
      | M1 | e^γ = 1,70                                          | H1, C2              |
      | M2 | σ sin n                                             | H2, H3, H4, C2      |
      | M3 | σ − 1 en el primer entero de cada segmento          | solo H4 (diferencia 76) |
      | M4 | sin el factor del primo grande                      | H3, H4              |

  @CA-03.9 @TC007 @falla
  Escenario: Se predijo que M1 haría fallar H2, y no lo hizo
    Dado el mutante M1, con e^γ cambiado por 1,70
    Cuando corro con N = 10⁷
    Entonces H2 sigue en PASS, porque la constante no entra en el cociente
    Y la predicción «KILLED por H1 y H2» falló en H2
    Y la evidencia queda en "evidence/TC007/tc007-M1.json"
    Pero el mutante murió igual, por H1 y C2

  @CA-03.10 @TC007 @bloqueado
  Escenario: La parte formal de Robin
    Dado que el plan pide la parte formal de TC-007
    Cuando se busca cómo demostrarla en Lean hoy
    Entonces queda BLOQUEADA (DEF-02)
    Y no hay corrida formal: la parte numérica queda en "evidence/TC007/tc007.json"
    Pero σ(5040) = 19 344 sí está revisado por el núcleo de Lean en TC002 ("evidence/TC002/TC002-lake.out")

  @CA-03.11 @TC008 @bloqueado
  Escenario: Rechazar una demostración de O(x^0,49) no prueba que sea falsa
    Dado que el plan toma el rechazo de una demostración de «π(x) − li(x) = O(x^0,49)» como evidencia de que es falso
    Cuando se revisa qué haría falta para refutarlo
    Entonces haría falta el teorema de Littlewood, que no está formalizado en Mathlib v4.36.0
    Y TC-008 queda BLOQUEADO en lo formal (DEF-12)
    Y en su lugar solo se publica la tabla de "evidence/TC008/tc008.md", sin hipótesis
    Pero que Littlewood no esté formalizado solo se comprobó en Mathlib, no fuera de ella

  @CA-03.12 @TC008 @medición
  Esquema del escenario: Se publica la tabla de |π(x) − li(x)| / x^0,49 como dato
    Dado los 92 puntos de TC006 con x ≥ 10
    Cuando calculo el cociente en x = <x>
    Entonces π(x) = <pi>, π(x) − li(x) = <diferencia> y el cociente es <cociente>
    Y la tabla completa queda en "evidence/TC008/tc008.md"
    Pero una tabla finita no refuta ni confirma un orden asintótico

    Ejemplos:
      | x    | pi             | diferencia  | cociente |
      | 10³  | 168            | −9,610      | 0,3256   |
      | 10⁶  | 78 498         | −129,5      | 0,1487   |
      | 10⁹  | 50 847 534     | −1 700,96   | 0,06617  |
      | 10¹⁰ | 455 052 511    | −3 103,59   | 0,03907  |
      | 10¹¹ | 4 118 054 813  | −11 587,62  | 0,04721  |
      | 10¹² | 37 607 912 018 | −38 262,80  | 0,05044  |

  @CA-03.13 @TC008 @cumple
  Escenario: La tabla coincide con mpmath y su mutante muere
    Dado el control C1, que recalcula con mpmath a 50 dígitos en 10⁶ y 10⁹
    Cuando lo corro
    Entonces la diferencia relativa es 1,95·10⁻²⁵ y 6,5·10⁻²⁶, por debajo de 10⁻²⁰
    Y el mutante M1 (exponente 0,5) hace fallar C1 con código 3 y queda KILLED
    Y la evidencia queda en "evidence/TC008/tc008.json"
    Pero esto no dice nada sobre la verdad de la hipótesis de Riemann
