# language: es
# Registro previo: prereg/A-odlyzko-zeros1.md (commit 8e9e56a); prereg/B-error-de-la-tabla.md y prereg/C-mutar-el-contador.md (commit 342b44d); prereg/B2-error-de-la-tabla-decimal.md (commit 90ad8ca)
# Resultados: experiments/A/RESULTADOS.md, experiments/B/RESULTADOS.md, experiments/B2/RESULTADOS.md, experiments/C/RESULTADOS.md
# Evidencia: evidence/A/, evidence/B/, evidence/B2/, evidence/C/
# Corridas del 2026-10-28, antes del plan externo. En TRAZABILIDAD.md, A cubre TC-003 en parte, B y B2 lo apoyan y C se parece a TC-005.

@HU-00 @previas
Característica: La tabla de Odlyzko y nuestro contador de ceros merecen confianza
  Como revisor de las pruebas numéricas
  Quiero comparar la tabla pública de ceros de Odlyzko con un cálculo riguroso y sembrarle errores a nuestro contador de ceros
  Para saber qué puedo usar como referencia antes de ejecutar el plan externo

  Antecedentes:
    Dado la tabla "zeros1.gz" de Odlyzko con los primeros 100 000 ceros y SHA-256 "0d17d50f8b2a8bd128219ea03c8bce55d7d947ec8f27d7f56f30973c2e91bad0"
    Y python-flint 0.6.0 en un Mac con Apple Silicon

  @CA-00.1 @A @cumple
  Esquema del escenario: Los 100 000 primeros ceros de la tabla coinciden con FLINT
    Cuando compruebo con FLINT a 64 bits que "<hipótesis>"
    Entonces observo "<observado>"
    Y la evidencia queda en "evidence/A/real.json"
    Pero esto no dice nada sobre la hipótesis de Riemann: solo que una tabla publicada y una herramienta independiente coinciden

    Ejemplos:
      | hipótesis                                                    | observado                              |
      | H1 · los 100 000 valores están a ≤ 3·10⁻⁹ + radio de FLINT    | 0 fallos; mayor diferencia 2,998·10⁻⁹  |
      | H2 · zeta_nzeros(74921) es exactamente 100 000                | 100000.000000000000                    |
      | H3 · hay 100 000 líneas estrictamente crecientes              | 100 000, crecientes                    |

  @CA-00.2 @A @cumple
  Esquema del escenario: El comparador de A no está dormido
    Dado que rompo la comparación así: "<trampa>"
    Cuando corro el comparador
    Entonces observo "<observado>"
    Y la evidencia queda en "<evidencia>"
    Pero un control que falla a propósito solo muestra que el comparador mira, no que la tabla sea exacta

    Ejemplos:
      | trampa                                                              | observado                         | evidencia          |
      | C1 · un valor alterado en 10⁻⁶ (índice 81 009, semilla 20261028)     | 1 fallo, en el índice 81 009      | evidence/A/C1.json |
      | C2 · índices corridos en uno                                         | 99 999 de 99 999 fallan           | evidence/A/C2.json |
      | C3 · tolerancia de 10⁻¹², por debajo del redondeo                    | 99 465 de 100 000 fallan          | evidence/A/C3.json |

  @CA-00.3 @B @falla @inválida
  Escenario: La prueba B no vale porque su control falló
    Dado una tabla perfecta hecha con los valores de FLINT redondeados a 9 decimales
    Cuando mido en coma flotante cuántos ceros pasan de 5·10⁻¹⁰ + radio
    Entonces la predicción era 0 y salieron 156 de 100 000, con máximo 5,020·10⁻¹⁰
    Y la prueba B se declara inválida, como decía su registro
    Y la causa, encontrada después, es la coma flotante de 64 bits: error de diseño nuestro, no de la tabla ni de FLINT
    Y la evidencia queda en "evidence/B/C1.json"
    Pero los números que B midió sobre la tabla real no sostienen ninguna conclusión

  @CA-00.4 @B2 @cumple
  Escenario: Con decimales exactos el control de B2 sí responde
    Dado la misma tabla perfecta, ahora en "Decimal" con 40 cifras
    Cuando mido cuántos ceros pasan de 5·10⁻¹⁰ + radio
    Entonces salen 0 casos, con máximo 4,99989·10⁻¹⁰ y media 1,6·10⁻¹²
    Y la evidencia queda en "evidence/B2/C1.json"
    Pero B2 se registró después de ver los datos de B, y así lo declara

  @CA-00.5 @B2 @cumple
  Esquema del escenario: El error de la tabla no tiene sesgo y a veces supera al redondeo
    Cuando mido en decimal exacto "<hipótesis>"
    Entonces observo "<observado>"
    Y la evidencia queda en "evidence/B2/real.json"
    Pero no explica de dónde sale el error extra, y la tabla cumple la precisión que declara (3·10⁻⁹)

    Ejemplos:
      | hipótesis                                                       | observado                     |
      | H1 · la media de la diferencia está entre ±10⁻¹⁰                 | 2,5·10⁻¹²                     |
      | H2 · la fracción por encima de 5·10⁻¹⁰ + radio está entre 0 y 50 % | 22 955 de 100 000 (23,0 %)   |

  @CA-00.6 @B2 @falla
  Escenario: La predicción de que el error crece con la altura no se cumplió
    Cuando mido la correlación de Spearman entre n y el tamaño del error
    Entonces la predicción era mayor que 0,1 y salió 0,015
    Y la hipótesis H3 se publica como no cumplida
    Y la evidencia queda en "evidence/B2/real.json"
    Pero solo vale para estos 100 000 ceros

  @CA-00.7 @C @cumple
  Escenario: El contador de ceros sin mutar coincide con las tres referencias
    Dado nuestro contador de ceros por cambios de signo de Z(t), hasta T = 1000
    Cuando lo corro sin cambios
    Entonces cuenta 649 ceros, igual que FLINT riguroso y que la tabla de Odlyzko
    Y hay 0 evaluaciones indeterminadas y pasan los cuatro guardias K1 a K4
    Y la evidencia queda en "evidence/C/ninguno.json"
    Pero FLINT es herramienta y guardia a la vez: un error compartido por FLINT no se vería

  @CA-00.8 @C @cumple
  Esquema del escenario: Los guardias matan cada error sembrado que mueve los ceros
    Dado el mutante "<mutante>"
    Cuando corro el contador
    Entonces observo "<observado>"
    Y fallan los guardias "<guardias>"
    Y el mutante queda KILLED, como se predijo
    Y la evidencia queda en "<evidencia>"
    Pero solo se probaron estos cinco errores

    Ejemplos:
      | mutante                                      | observado                                       | guardias        | evidencia           |
      | M2 · se salta el intervalo de Gram del cero 100 | 648                                          | K1, K2, K4      | evidence/C/M2.json  |
      | M3 · precisión de 6 bits                     | 1 cambio y 5 896 evaluaciones indeterminadas    | K1, K2, K3, K4  | evidence/C/M3.json  |
      | M4 · θ(t) con log(2π)                        | 738                                             | K1, K2, K4      | evidence/C/M4.json  |
      | M5 · solo puntos de Gram (k = 1)             | 605                                             | K1, K2, K4      | evidence/C/M5.json  |

  @CA-00.9 @C @sobrevive
  Escenario: Cambiar el signo de Z en todas partes no se ve, como se predijo
    Dado el mutante M1, que multiplica Z(t) por −1
    Cuando corro el contador
    Entonces cuenta 649 cambios de signo y ningún guardia falla
    Y el mutante queda SURVIVED, como se predijo: es un mutante equivalente
    Y la evidencia queda en "evidence/C/M1.json"
    Pero muestra un límite real: los guardias miran dónde están los ceros, ninguno mira el valor de Z
