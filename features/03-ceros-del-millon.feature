# language: es
# Requisito: REQ-RH-002 · Ceros certificados con aritmética de intervalos (TRAZABILIDAD.md). Caso del plan: TC-003
# Registro previo: prereg/TC003-millon-de-ceros-odlyzko.md (commit 7b47a14); prereg/TC003C-millon-de-ceros-completo.md (commit 11c3022); prereg/TC003B-motor-riemann-siegel.md (commit 22853f8); prereg/TC003D-motor-hasta-el-cero-un-millon.md (commit 257496d)
# Resultados: experiments/TC003/RESULTADOS.md, experiments/TC003C/RESULTADOS.md, experiments/TC003B/RESULTADOS.md, experiments/TC003D/RESULTADOS.md
# Evidencia: evidence/TC003/, evidence/TC003C/, evidence/TC003B/, evidence/TC003D/

@HU-02 @REQ-RH-002
Característica: El primer millón de ceros coincide con la tabla y con un motor propio
  Como revisor de los ceros de ζ
  Quiero comparar el millón de ceros de la tabla zeros6 de Odlyzko con FLINT y con un motor escrito desde cero
  Para que la coincidencia no dependa de una sola herramienta

  Antecedentes:
    Dado la tabla "zeros6.gz" de Odlyzko con SHA-256 "6acacb4707c429bf368f32823a8eef0e0737b6318d3e144c78975a4986d155da"
    Y python-flint 0.9.0 (FLINT 3.6.0) en un contenedor Linux en la nube

  @CA-02.1 @TC003 @cumple
  Esquema del escenario: FLINT y zeros6 coinciden en 314 000 ceros
    Dado el alcance registrado antes de correr: n = 1…300 000 y siete ventanas de 2000 ceros
    Cuando compruebo "<hipótesis>"
    Entonces observo "<observado>"
    Y la evidencia queda en "evidence/TC003/resumen.json"
    Pero TC003 deja el 69 % del millón sin comprobar; lo completa TC003C

    Ejemplos:
      | hipótesis                                         | observado                                                       |
      | H1 · \|tabla − FLINT\| ≤ 4·10⁻⁹ + radio             | 0 fallos; mayor diferencia 3,0336·10⁻⁹ (n = 999 569)             |
      | H2 · N(T) exacto en 15 extremos y N(600 269,678) = 10⁶ | los 15 extremos exactos; N(600 269,678) = 1 000 000            |
      | H3 · parte real ½ exacta (radio 0)                  | 314 000 de 314 000                                              |
      | H4 · radio de la parte imaginaria ≤ 10⁻¹⁰            | máximo 5,86·10⁻¹⁴                                               |
      | H5 · la tabla tiene 2 001 052 líneas crecientes      | 2 001 052, crecientes                                           |

  @CA-02.2 @TC003 @cumple
  Esquema del escenario: El comparador de TC003 no está dormido
    Dado que rompo la comparación así: "<trampa>"
    Cuando corro el comparador
    Entonces observo "<observado>"
    Y la evidencia queda en "evidence/TC003/resumen.json"
    Pero FLINT es herramienta y guardia a la vez: un error compartido por FLINT no se vería

    Ejemplos:
      | trampa                                                   | observado                                         |
      | C1 · un valor +10⁻⁶ (índice 4987, semilla 20261125)        | 1 fallo, en 4987                                  |
      | C2 · índices corridos en uno                              | 314 000 de 314 000; diferencia máxima 6,887       |
      | C3 · tolerancia 10⁻¹²                                     | 313 481 de 314 000 (99,83 %)                      |
      | C4 · T = 600 269,677, el límite del plan                  | 999999.000000000000: confirma DEF-09              |

  @CA-02.3 @TC003C @cumple
  Esquema del escenario: FLINT y zeros6 coinciden en los 687 000 ceros que faltaban
    Cuando compruebo "<hipótesis>"
    Entonces observo "<observado>"
    Y la evidencia queda en "evidence/TC003C/resumen.json"
    Pero el conteo exacto se comprobó en los extremos de cada tramo, no en cada cero

    Ejemplos:
      | hipótesis                                           | observado                                                    |
      | H1 · \|tabla − FLINT\| ≤ 4·10⁻⁹ + radio               | 0 fallos; mayor diferencia 3,0194·10⁻⁹ (n = 969 646)          |
      | H2 · N(T) exacto en 14 extremos y N(600 269,678) = 10⁶ | los 14 extremos con radio 0; N(600 269,678) = 1 000 000      |
      | H3 · parte real ½ exacta                              | 687 000 de 687 000                                           |
      | H4 · radio ≤ 10⁻¹⁰                                     | máximo 5,862·10⁻¹⁴                                           |
      | H5 · TC003 y TC003C juntos cubren n = 1…10⁶ sin solaparse | 313 000 + 687 000; intersección 0; unión 1 000 000         |

  @CA-02.4 @TC003C @cumple
  Esquema del escenario: El comparador de TC003C no está dormido
    Dado que rompo la comparación así: "<trampa>"
    Cuando corro el comparador
    Entonces observo "<observado>"
    Y la evidencia queda en "evidence/TC003C/resumen.json"
    Pero no es una reproducción independiente: la corrió su autor con ayuda de IA

    Ejemplos:
      | trampa                                                  | observado                                     |
      | C1 · un valor +10⁻⁶ (índice 309 973, semilla 20261125)    | 1 fallo, en 309 973                           |
      | C2 · índices corridos en uno                             | 687 000 de 687 000; diferencia máxima 1,798   |
      | C3 · tolerancia 10⁻¹²                                    | 685 874 de 687 000 (99,84 %)                  |
      | C4 · T = 600 269,677                                     | 999999.000000000000                           |

  @CA-02.5 @TC003B @cumple
  Esquema del escenario: El piloto del motor propio cumple antes del rango registrado
    Dado el motor de Riemann–Siegel en Rust, solo con la biblioteca estándar y sin FLINT
    Cuando corro el piloto "<criterio>"
    Entonces observo "<observado>"
    Y la evidencia queda en "evidence/TC003B/piloto.json"
    Pero las fórmulas de C₁ a C₄, θ y la cota de Gabcke son de memoria, sin confirmar en la fuente

    Ejemplos:
      | criterio                                                    | observado                                           |
      | P1 · cada término ayuda en [100, 200): mediana ≤ 0,5         | 0,114; 0,0096; 0,205; 0,063                         |
      | P1 · cada término ayuda en [200, 1000): mediana ≤ 0,5        | 0,059; 0,0051; 0,137; 0,025                         |
      | P2 · e₄ ≤ 0,017·t^(−11/4) + 10⁻¹² en [200, 1000)             | 80 de 80; el mayor e₄ es 0,70 de la cota            |
      | P3 · 570 ceros en [200, 1000), cada uno a ≤ 10⁻⁷ del archivo B2 | 570; peor diferencia 2,89·10⁻⁹                    |

  @CA-02.6 @TC003B @cumple
  Esquema del escenario: El motor propio encuentra los 99 351 ceros entre t = 1000 y 74 921
    Cuando compruebo "<hipótesis>"
    Entonces observo "<observado>"
    Y la evidencia queda en "evidence/TC003B/real.json"
    Pero el motor no es riguroso (f64 y doble-doble sin intervalos) y FLINT sigue arbitrando el conteo

    Ejemplos:
      | hipótesis                                                | observado                                        |
      | H0 · \|Z_motor − Z_FLINT\| ≤ cota de Gabcke en 296 puntos  | 296 de 296; mayor diferencia 3,6·10⁻¹¹          |
      | H1 · 99 351 ceros = 100 000 − 649                         | 99 351                                           |
      | H2 · todos a ≤ 4·10⁻⁹ de la tabla de Odlyzko              | 0 fallos; peor 2,994·10⁻⁹ (cero 42 358)          |
      | H3 · 301 ceros a ≤ 10⁻⁹ + radio de FLINT en vivo          | 0 fallos; peor 6,43·10⁻¹¹ (cero 694)             |
      | H4 · todos a ≤ 10⁻⁹ + radio de FLINT archivado (B2)       | 0 fallos de 99 351; peor 6,43·10⁻¹¹ (cero 694)   |

  @CA-02.7 @TC003B @cumple
  Esquema del escenario: Los seis controles del motor responden
    Dado el control "<control>"
    Cuando lo corro
    Entonces observo "<observado>"
    Y la evidencia queda en "evidence/TC003B/real.json"
    Pero los ceros con t < 1000 no están cubiertos

    Ejemplos:
      | control                                                   | observado                                        |
      | C1 · un cero corrido 10⁻⁷ (j = 1247, cero 1896)             | H2 y H4 fallan solo en ese índice               |
      | C2 · lista sin el primer cero                              | 99 350 de 99 350 fallan                          |
      | C3 · tolerancia 10⁻¹²                                      | 99 112 de 99 351 fallan                          |
      | C4 · lista sin un cero                                     | 99 350 ≠ 99 351                                  |
      | C5 · archivo B2 contra FLINT 3.6.0 en vivo                 | peor diferencia 7,2·10⁻¹⁵, dentro de los radios  |
      | C6 · autoprueba del motor                                  | pasa                                             |

  @CA-02.8 @TC003B @cumple
  Esquema del escenario: El conteo y la tabla matan los cinco mutantes del motor
    Dado el mutante "<mutante>"
    Cuando corro el motor en el rango registrado
    Entonces el conteo da "<conteo>" y la tabla marca "<tabla>"
    Y el mutante queda KILLED
    Y la evidencia queda en "<evidencia>"
    Pero solo se probaron estos cinco errores

    Ejemplos:
      | mutante                         | conteo               | tabla                     | evidencia                 |
      | M1 · sin C₁                      | 99 351: pasa         | 99 213 de 99 351 fallan   | evidence/TC003B/M1.json   |
      | M2 · sin corrección              | 98 529 (822 menos)   | 98 529 de 98 529 fallan   | evidence/TC003B/M2.json   |
      | M3 · θ con signo cambiado        | 138 480 (39 129 más) | 138 480 de 138 480 fallan | evidence/TC003B/M3.json   |
      | M4 · f32 en la suma principal    | 99 385 (34 más)      | 99 385 de 99 385 fallan   | evidence/TC003B/M4.json   |
      | M5 · suma hasta N − 1            | 95 875 (3476 menos)  | 95 875 de 95 875 fallan   | evidence/TC003B/M5.json   |

  @CA-02.9 @TC003B @sobrevive
  Escenario: Quitar C₁ pasa el conteo, como se predijo
    Dado el mutante M1, sin el término C₁
    Cuando miro solo el guardián de conteo
    Entonces cuenta 99 351 ceros, los mismos que la línea base
    Y sobrevive al conteo, como se predijo: es un punto ciego del conteo que la tabla cubre
    Y la evidencia queda en "evidence/TC003B/M1.json"
    Pero M1 pasa la tabla en 138 ceros (0,14 %): un guardián que mirara pocos ceros podría no verlo

  @CA-02.10 @TC003D @cumple
  Escenario: El motor extendido repite bit a bit lo que daba TC003B
    Dado el motor de TC003B con tres cambios registrados
    Cuando lo corro en [1000, 74 921)
    Entonces 99 351 de 99 351 líneas son iguales a las de TC003B
    Y la lista comprimida tiene el mismo SHA-256 que la de TC003B ("f096a1dd…")
    Y la evidencia queda en "evidence/TC003D/regresion.json"
    Pero es la misma máquina: el binario depende de la máquina (DEF-13)

  @CA-02.11 @TC003D @cumple
  Esquema del escenario: El motor propio encuentra los 999 351 ceros entre t = 1000 y el cero 10⁶
    Cuando compruebo "<hipótesis>"
    Entonces observo "<observado>"
    Y la evidencia queda en "evidence/TC003D/real.json"
    Pero el supuesto |Z′(γ)| ≥ 0,1 se cumplió con poco margen: la menor pendiente fue 0,110

    Ejemplos:
      | hipótesis                                                 | observado                                         |
      | H0 · \|Z_motor − Z_FLINT\| ≤ cota en 100 puntos             | 100 de 100; mayor diferencia 3,2·10⁻¹²            |
      | H1 · los 101 bloques coinciden con FLINT                   | 101 de 101; 999 351 ceros                         |
      | H2 · todos a ≤ 5·10⁻⁹ de zeros6                            | 0 fallos; peor 3,061·10⁻⁹ (cero 991 045)          |
      | H3 · 199 ceros a ≤ 10⁻⁹ + radio de FLINT en vivo           | 0 fallos; peor 1,14·10⁻¹⁰ (cero 999 924)          |
      | B1 · medianas e_K/e_(K−1) ≤ 0,5                            | los mismos valores que el piloto de TC003B        |
      | B2 · e₄ ≤ cota de Gabcke en 80 puntos                      | 80 de 80; 0,70 de la cota                         |

  @CA-02.12 @TC003D @cumple
  Esquema del escenario: Los siete controles del motor extendido responden
    Dado el control "<control>"
    Cuando lo corro
    Entonces observo "<observado>"
    Y la evidencia queda en "evidence/TC003D/real.json"
    Pero que no haya ceros fuera de la recta lo dice el conteo de FLINT, no el motor

    Ejemplos:
      | control                                          | observado                                          |
      | C1 · un cero corrido 10⁻⁷ (cero 886 267)           | falla solo en el cero 886 267                      |
      | C2 · lista sin el primer cero                     | 999 350 de 999 350 fallan                          |
      | C3 · tolerancia 10⁻¹²                             | 997 013 de 999 351 fallan                          |
      | C4 · lista sin el cero de C1                      | solo falla [534 000, 540 000): 10 843 contra 10 844 |
      | C5 · zeros6 contra FLINT                          | peor 2,47·10⁻⁹                                     |
      | C6 · autoprueba del motor                         | pasa en los tres procesos                          |
      | C7 · SHA-256 de zeros6.gz                         | igual al esperado                                  |

  @CA-02.13 @TC003D @falla
  Escenario: La constante de C₄ mal escrita se predijo SURVIVED y murió
    Dado el mutante M6, con la constante de C₄ mal escrita
    Cuando corro el motor en el rango completo
    Entonces la tabla falla en 2 ceros: el 693 (diferencia 6,83·10⁻⁹) y el 694 (7,31·10⁻⁹), ambos en t ≈ 1055
    Y B2 falla en 79 de 80 puntos y H0 falla en t = 3000, 9000 y 21 000
    Y el mutante queda KILLED, pero la predicción registrada decía SURVIVED: la predicción falló
    Y la evidencia queda en "evidence/TC003D/M6.json"
    Pero G2 lo mató solo por los dos ceros más bajos del rango; con un t₀ apenas mayor probablemente no lo habría visto (inferencia, no medida)

  @CA-02.14 @TC003D @cumple
  Escenario: Sin el doble-doble en la fase, dos ceros salen de tolerancia
    Dado el mutante M7, con la fase en f64
    Cuando corro el motor en el rango completo
    Entonces la tabla falla en 2 ceros: el 711 138 (diferencia 9,4·10⁻⁹) y el 999 405 (5,3·10⁻⁹)
    Y H0 falla en 98 de 100 puntos
    Y el mutante queda KILLED, como se predijo
    Y la evidencia queda en "evidence/TC003D/M7.json"
    Pero sin esos dos ceros de pendiente chica, M7 habría sobrevivido

  @CA-02.15 @TC003B @TC003D @pendiente
  Escenario: Las fórmulas del motor se confirman en la fuente primaria
    Dado las fórmulas de C₁ a C₄, θ y la constante de Gabcke, escritas de memoria
    Cuando haya acceso a la tesis de Gabcke (1979) y a Arias de Reyna, Math. Comp. 80 (2011)
    Entonces se comparan contra la fuente
    Pero hasta entonces el piloto y las comparaciones las ponen a prueba sin confirmarlas, y no hay evidencia de la fuente en evidence/TC003B/ ni en evidence/TC003D/
    # Pendiente en experiments/TC003B/RESULTADOS.md y experiments/TC003D/RESULTADOS.md, y «sin confirmar» en FINDINGS.md.
