# language: es
# Requisito: REQ-RH-002 · Ceros certificados con aritmética de intervalos (TRAZABILIDAD.md). Casos del plan: TC-004 y TC-005
# Registro previo: prereg/TC004-par-de-lehmer-malla-gruesa.md (commit 2d93465); prereg/TC005-certificados-y-cero-falso.md (commit 48fec23)
# Resultados: experiments/TC004/RESULTADOS.md, experiments/TC005/RESULTADOS.md
# Evidencia: evidence/TC004/, evidence/TC005/
# Ojo: experiments/TC004/RESULTADOS.md dice «mpmath 1.4.1 para G2», pero FINDINGS.md (F1) dice que pip lo había bajado a 1.3.0. No está aclarado en el repo.

@HU-02 @REQ-RH-002
Característica: Una malla gruesa no se salta ceros sin que nadie lo note, y un certificado falso no pasa
  Como revisor de los ceros de ζ
  Quiero ver si una búsqueda con paso grueso pierde el par de Lehmer y si un validador separado rechaza certificados alterados
  Para saber que los guardianes ven las dos formas de equivocarse: perder un cero o aceptar uno falso

  Antecedentes:
    Dado python-flint 0.9.0 (FLINT 3.6.0) en un contenedor Linux en la nube
    Y el par de Lehmer 6709–6710, separado por 0,0376984977261401884 según R0

  @CA-02.16 @TC004 @cumple
  Esquema del escenario: La malla pierde el par de Lehmer exactamente donde se predijo
    Dado la ventana [7003, 7008] con 20 desfases por paso
    Cuando busco cambios de signo de Z con paso h = <paso>
    Entonces pierden el par <pierden> de 20 desfases, en "<desfases>"
    Y en cada pérdida faltan 2 ceros y G4 señala los ceros 6709 y 6710
    Y la evidencia queda en "evidence/TC004/TC004-principal.json"
    Pero es una ventana de 5 unidades cerca de t ≈ 7005: no generaliza a otras alturas

    Ejemplos:
      | paso | pierden | desfases          |
      | 0,01 | 0       | ninguno           |
      | 0,05 | 5       | j = 1…5           |
      | 0,1  | 12      | j = 1…12          |
      | 0,2  | 16      | j = 0…6 y 11…19   |
      | 0,5  | 18      | j = 0…2 y 5…19    |

  @CA-02.17 @TC004 @cumple
  Esquema del escenario: El guardián de conteo ve cada pérdida y no da falsas alarmas
    Cuando compruebo "<hipótesis>"
    Entonces observo "<observado>"
    Y la evidencia queda en "<evidencia>"
    Pero FLINT es herramienta y guardián a la vez (G1, G4)

    Ejemplos:
      | hipótesis                                                   | observado                                    | evidencia                              |
      | H2 · G1 falla en las 51 pérdidas y en ninguna otra            | G1 falla si y solo si G4 falla, en las 100   | evidence/TC004/TC004-principal.json    |
      | H3 · ventana de control [7016, 7021]: 100 de 100 pasan        | 100 de 100 pasan                             | evidence/TC004/TC004-control.json      |
      | H4 · 0 evaluaciones indeterminadas                           | 0 en las 200 configuraciones                 | evidence/TC004/TC004-principal.json    |
      | H5 · θ contra mpmath.siegeltheta, 22 puntos                  | 22 de 22                                     | evidence/TC004/TC004-principal.json    |

  @CA-02.18 @TC004 @pendiente
  Escenario: Las bolas del par de Lehmer están aisladas
    Cuando mido la separación de los puntos medios de FLINT
    Entonces sale 0,0376985, dentro de [0,0376; 0,0378]
    Y la evidencia de los puntos medios queda en "evidence/TC004/TC004-principal.json"
    Pero el radio de las bolas no se guardó: la disyunción queda sin recibo en esta prueba
    # Veredicto en RESULTADOS: «parcial». R0 midió la separación con ± 6,8·10⁻²⁸.

  @CA-02.19 @TC004 @cumple
  Esquema del escenario: Los controles del escáner responden
    Dado el control "<control>"
    Cuando lo corro
    Entonces observo "<observado>"
    Y la evidencia queda en "<evidencia>"
    Pero C3 se evalúa con la corrida del mutante M3

    Ejemplos:
      | control                                 | observado                                   | evidencia                        |
      | C1 · malla fina h = 0,01                 | 20 de 20 pasan                              | evidence/TC004/TC004-principal.json |
      | C2 · h = 0,2, j = 0                      | 2 cambios de 4; G1 y G4 fallan              | evidence/TC004/TC004-M1.json     |
      | C3 · G2 con θ mutante (log 2π)           | falla en 22 de 22 puntos                    | evidence/TC004/TC004-M3.json     |

  @CA-02.20 @TC004 @cumple
  Esquema del escenario: Los guardianes matan los mutantes que cambian algo
    Dado el mutante "<mutante>"
    Cuando corro el escáner en la ventana principal
    Entonces fallan "<guardianes>" y el mutante queda KILLED
    Y la evidencia queda en "evidence/TC004/TC004-<id>.json"
    Pero M3 solo lo ve G2: G1 y G4 no ven un error de fase que no cambia el signo de Z

    Ejemplos:
      | id | mutante                                 | guardianes                         |
      | M1 | h = 0,2, j = 0                           | G1 y G4                            |
      | M3 | θ con log 2π                             | solo G2 (22 de 22 puntos)          |
      | M4 | solo cuenta cambios de + a −             | G1 y G4 (no ubica 6709 ni 6711)    |
      | M6 | el guardián usa b′ = 7008,5              | G1 (falsa alarma)                  |

  @CA-02.21 @TC004 @sobrevive
  Esquema del escenario: Dos mutantes equivalentes sobreviven, como se predijo
    Dado el mutante "<mutante>"
    Cuando corro el escáner en la ventana principal
    Entonces encuentra 4 de 4 cambios y ningún guardián falla
    Y el mutante queda SURVIVED, como se predijo
    Y la evidencia queda en "evidence/TC004/TC004-<id>.json"
    Pero "<por qué>"

    Ejemplos:
      | id | mutante                              | por qué                                                              |
      | M2 | indeterminado tomado como positivo    | aquí no hubo indeterminados; sería punto ciego si apareciera uno     |
      | M5 | descarta la última celda              | no hay ceros en [7007,99; 7008]                                      |

  @CA-02.22 @TC005 @cumple
  Esquema del escenario: El certificado de los primeros 1000 ceros pasa y es reproducible
    Dado el certificado con K = 1000 y T = 1419,919504, generado a 128 bits y validado a 192 con código separado
    Cuando compruebo "<hipótesis>"
    Entonces observo "<observado>"
    Y la evidencia queda en "<evidencia>"
    Pero FLINT genera y valida: no hay motor independiente (DEF-08)

    Ejemplos:
      | hipótesis                                   | observado                                                    | evidencia                         |
      | H1 · pasa V1 a V6, ancho ≤ 3·10⁻¹²            | PASS en V1…V6; ancho 10⁻¹² en los 1000                       | evidence/TC005/TC005-ninguno.json |
      | H2 · dos generaciones idénticas byte a byte  | el mismo SHA-256 en certificado.json y certificado2.json     | evidence/TC005/certificado.json   |

  @CA-02.23 @TC005 @cumple
  Escenario: El cero falso del plan es rechazado
    Dado el mutante M1, el cero falso σ = 0,500001 y t = 14,134725
    Cuando lo valido
    Entonces fallan V3, V4 y V5, justo los que se predijeron
    Y el mutante queda KILLED
    Y la evidencia queda en "evidence/TC005/TC005-M1.json"
    Pero que estos 1000 ceros estén en la recta ya se sabía

  @CA-02.24 @TC005 @cumple
  Esquema del escenario: Cada error sembrado lo atrapa el chequeo previsto
    Dado el mutante "<mutante>"
    Cuando lo valido
    Entonces fallan exactamente "<chequeos>"
    Y el mutante queda KILLED
    Y la evidencia queda en "evidence/TC005/TC005-<id>.json"
    Pero no se probaron mutantes que combinen dos errores

    Ejemplos:
      | id  | mutante                                         | chequeos |
      | M1b | solo σ = 0,500001                                | V3       |
      | M2  | entrada 500 corrida +10⁻⁶                        | V4       |
      | M3  | se borra la entrada 500 y se renumera            | V6       |
      | M3b | se borra la entrada 1000                         | V6       |
      | M4  | entrada 500 duplicada                            | V5, V6   |
      | M5  | entradas 500 y 501 intercambiadas                | V5       |
      | M6  | intervalos 500 y 501 que se tocan                | V5       |
      | M7  | un dígito cambiado sin recalcular el hash        | V1       |

  @CA-02.25 @TC005 @cumple
  Esquema del escenario: Los controles del validador responden
    Dado el control "<control>"
    Entonces observo "<observado>"
    Y la evidencia queda en "evidence/TC005/"
    Pero la completitud depende de que K lo fije quien valida, no el archivo

    Ejemplos:
      | control                                               | observado                                              |
      | C1 · línea base con código 0 y mutantes con código ≠ 0  | línea base 0; los 9 mutantes devuelven código 1        |
      | C2 · V4 falla con el intervalo corrido 10⁻⁶ (M2)       | V4 falla                                               |
