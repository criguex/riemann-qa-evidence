# language: es
# Requisito: REQ-RH-004 · Simulación criptográfica y huecos entre primos (TRAZABILIDAD.md). Casos del plan: TC-009 y TC-010
# Registro previo: prereg/TC009-densidad-primos-y-monitores.md (commit 4a82802); prereg/TC009-d2-modelo-sin-rejilla-chica.md (commit 0e96c55, escrito después de ver TC009-d); prereg/TC010-miller-rabin-y-cota-de-bach.md (commit 8509223)
# Resultados: experiments/TC009/RESULTADOS.md, experiments/TC010/RESULTADOS.md
# Evidencia: evidence/TC009/, evidence/TC010/
# FINDINGS.md (F2): la repetición d2 se agregó al mismo script que ya habían usado a, b, c y d. Desde G1 da aviso, porque git tiene la versión que corrió cada recibo.
# Las fuentes que salieron de memoria se confirmaron después: ver features/09-fuentes.feature (F1 y F2).

@HU-04 @REQ-RH-004
Característica: Los primos de tamaño RSA se comportan como dice la teoría y los monitores ven las trampas
  Como revisor de la parte criptográfica del plan
  Quiero medir la densidad real de primos grandes, probar monitores y guardianes con generadores rotos y comprobar la cota de Bach en un rango finito
  Para separar lo que se midió de lo que es un modelo, sabiendo que la seguridad de RSA no depende de la hipótesis

  Antecedentes:
    Dado un contenedor Linux x86_64 con Python 3.13.18, gmpy2 2.2.1 y python-flint 0.9.0 (FLINT 3.6.0)
    Y un generador SHAKE-256 con semilla fija, que no es un generador de claves real

  @CA-04.1 @TC009 @cumple
  Esquema del escenario: La densidad de primos de 1024 y 2048 bits está dentro de 3σ
    Cuando compruebo "<hipótesis>"
    Entonces observo "<observado>"
    Y la evidencia queda en "evidence/TC009/TC009-a.json"
    Pero es una sola muestra, sin repetir; la de 1024 bits quedó a +2,1σ

    Ejemplos:
      | hipótesis                                    | observado                                       |
      | H1 · 1024 bits con \|z\| < 3                   | 317 primos; esperados 281,90; z = +2,09         |
      | H2 · 2048 bits con \|z\| < 3                   | 74 primos; esperados 70,46; z = +0,42           |
      | H3 · BPSW = FLINT y Miller-Rabin de 25 rondas | 0 discrepancias y 0 fallos en 150 000 candidatos |
      | H4 · sin duplicados                          | 0 en ambos                                      |

  @CA-04.2 @TC009 @cumple
  Esquema del escenario: El monitor de proporción ve los generadores con sesgo grueso
    Dado el generador "<generador>"
    Cuando corro el monitor CRYPTO_PRIME_BIAS_ALERT con umbral |z| > 3
    Entonces observo "<observado>"
    Y la evidencia queda en "evidence/TC009/TC009-b.json"
    Pero en M3 la alerta del z no estaba garantizada; lo que lo mata es el detector de duplicados

    Ejemplos:
      | generador                       | observado                                                  |
      | C-b1 · línea base               | z = +1,82; 0 duplicados; sin alerta                         |
      | M1 · múltiplos de 3             | 0 primos; z = −7,52; alerta: KILLED                         |
      | M3 · 500 distintos × 40         | 19 500 duplicados: alerta; z = +19,15: KILLED               |

  @CA-04.3 @TC009 @cumple
  Esquema del escenario: Con un generador cribado, el monitor ingenuo da falsa alarma, como se predijo
    Dado un generador cribado hasta B = 1000
    Cuando lo vigila "<monitor>"
    Entonces observo "<observado>"
    Y la evidencia queda en "evidence/TC009/TC009-b.json"
    Pero sin saber la cota de criba del generador, el monitor de proporción no sirve para generadores reales

    Ejemplos:
      | monitor                                       | observado                              |
      | el monitor ingenuo (B = 1)                     | z = +38,49; alerta (falsa alarma)      |
      | el monitor ajustado (B = 1000)                 | z = −0,17; sin alerta                  |
      | el monitor ajustado sobre la base sin cribar   | z = −15,04; alerta                     |

  @CA-04.4 @TC009 @cumple
  Esquema del escenario: Los controles de claves débiles responden
    Dado el control "<control>"
    Cuando lo corro
    Entonces observo "<observado>"
    Y la evidencia queda en "evidence/TC009/TC009-c.json"
    Pero G1 y G2 son guardianes mínimos, no una validación FIPS

    Ejemplos:
      | control                                   | observado                                      |
      | C-c1 · claves aleatorias pasan G1          | 158 de 158                                     |
      | C-c2 · Fermat con 10007·10009             | recupera (10007, 10009) en la iteración 1      |
      | C-c3 · Pollard con 2311·1019 y B = 11      | 2311; con 1019·1031 da 1                       |
      | C-c4 · 20 claves aleatorias               | Fermat 0 de 20; Pollard 0 de 20                |

  @CA-04.5 @TC009 @cumple
  Esquema del escenario: La condición |p − q| > 2⁹²⁴ atrapa las claves con primos cercanos
    Dado claves con "<mutante>"
    Cuando aplico el guardián G1 y el ataque de Fermat con 2²⁰ iteraciones
    Entonces G1 las rechaza y Fermat "<fermat>"
    Y el mutante queda KILLED por G1
    Y la evidencia queda en "evidence/TC009/TC009-c.json"
    Pero G1 es más estricto que el ataque barato: rechaza claves que Fermat no rompe

    Ejemplos:
      | mutante                          | fermat                                   |
      | M4 · \|p − q\| ≈ 2⁶⁴ (20 claves)   | recupera 20 de 20, en 1 iteración como máximo |
      | k = 500                          | recupera, en 1 iteración                 |
      | k = 520                          | recupera, en 9 664 iteraciones            |
      | k = 530, 540 y 560               | no recupera ninguno en 2²⁰ iteraciones    |

  @CA-04.6 @TC009 @sobrevive
  Escenario: Las claves con p − 1 liso pasan el guardián de distancia
    Dado 5 claves cuyo p − 1 es liso
    Cuando aplico el guardián G1
    Entonces G1 deja pasar 5 de 5: el mutante M5 queda SURVIVED frente a G1, como se predijo
    Y Pollard p − 1 con B = 2²⁰ factoriza 5 de 5, unos 2,2 s cada una: KILLED por G2
    Y la evidencia queda en "evidence/TC009/TC009-c.json"
    Pero es un punto ciego por diseño de G1, que solo mira la distancia |p − q|

  @CA-04.7 @TC009 @cumple
  Esquema del escenario: El modelo de la fórmula explícita converge y respeta la envolvente
    Dado el MODELO contrafactual con la fórmula explícita
    Cuando compruebo "<hipótesis>"
    Entonces observo "<observado>"
    Y la evidencia queda en "evidence/TC009/TC009-d.json"
    Pero es un modelo: los primos reales no cambian

    Ejemplos:
      | hipótesis                                            | observado                                          |
      | H5 · E_K decrece y E₁₀₀₀₀₀ ≤ E₁₀/10                    | E₁₀ = 0,1395 … E₁₀₀₀₀₀ = 0,003954                    |
      | H6 · ψ verdadero dentro de la envolvente              | 0 violaciones; cociente máximo 0,918 en n = 96      |
      | H7 · modelo sano con máximo R < 1                     | máximo R = 0,769 en x = 100,58; 0 alertas           |

  @CA-04.8 @TC009 @falla
  Escenario: El par falso alertó, pero mucho antes de lo predicho
    Dado el mutante M6, un par de ceros falso con β = 0,75
    Cuando corro el modelo de TC009-d en la rejilla desde 10²
    Entonces alerta en 1056 de 4000 puntos con máximo R = 4,51
    Pero la primera alerta fue en x = 100,0 y se había predicho entre 10⁶ y 10¹⁰: esa parte de la predicción falló
    Y la evidencia queda en "evidence/TC009/TC009-d.json"

  @CA-04.9 @TC009 @falla @inválida
  Escenario: El control con el par sobre la recta alertó, y M6 quedó inválido
    Dado el control C-d2, un par sobre la recta (β = 0,5), que no debía alertar
    Cuando corro el modelo de TC009-d
    Entonces alerta en 1 punto: R = 1,0006 en x = 100,58
    Y el control no respondió, así que M6 queda INVÁLIDO como estaba registrado
    Y la evidencia queda en "evidence/TC009/TC009-d.json"
    Pero H5, H6 y H7 de TC009-d no dependen de ese control y quedan

  @CA-04.10 @TC009 @cumple
  Esquema del escenario: Con la rejilla desde 10⁴ el control responde y el par falso muere
    Dado el registro nuevo TC009-d2, que declara lo visto en TC009-d
    Cuando corro el modelo con "<caso>"
    Entonces observo "<observado>"
    Y la evidencia queda en "evidence/TC009/TC009-d2.json"
    Pero cambiar la rejilla después de ver datos es un cambio post hoc, y así se declara

    Ejemplos:
      | caso                              | observado                                                        |
      | H7b · modelo sano                  | máximo R = 0,151; 0 alertas                                      |
      | C-d2b · par sobre la recta         | máximo R = 0,218; 0 alertas: el control responde                 |
      | M6b · par falso con β = 0,75       | alerta en 1306 puntos; primera en x = 7,23·10⁷: KILLED           |
      | β = 0,55                           | máximo R = 0,227; sin alerta                                     |
      | β = 0,6                            | máximo R = 0,256; sin alerta                                     |
      | β = 0,9                            | alerta desde x = 10⁴; máximo R = 276                             |

  @CA-04.11 @TC010 @cumple
  Esquema del escenario: La cota de Bach se cumple en todos los impares compuestos menores que 2³²
    Cuando compruebo "<hipótesis>"
    Entonces observo "<observado>"
    Y la evidencia queda en "<evidencia>"
    Pero la cota de Bach es condicional a GRH: aquí solo se comprueba un rango finito

    Ejemplos:
      | hipótesis                                             | observado                                                | evidencia                     |
      | H1 · menor testigo ≤ 2 ln² n en todo impar compuesto    | 0 violaciones en 1 944 203 427 compuestos impares        | evidence/TC010/TC010-a.out    |
      | H2 · máximo del menor testigo: 11 en 3 215 031 751       | 11 en n = 3 215 031 751                                  | evidence/TC010/TC010-a.out    |
      | H2 · máximo de w/(2 ln² n): 0,207134 en n = 9            | 0,207134 en n = 9                                        | evidence/TC010/TC010-a.out    |
      | H3 · primos impares menores que 2³²                     | 203 280 220                                              | evidence/TC010/TC010-a.out    |
      | H4 · Python independiente = Rust hasta 10⁷              | 0 diferencias en 162 pares                               | evidence/TC010/TC010-b.json   |
      | H5 · los cinco pseudoprimos fuertes                     | los cinco compuestos; todos con w ≤ 2 ln² n              | evidence/TC010/TC010-c.json   |

  @CA-04.12 @TC010 @cumple
  Esquema del escenario: Los controles de TC010 responden
    Dado el control "<control>"
    Cuando lo corro
    Entonces observo "<observado>"
    Y la evidencia queda en "evidence/TC010/"
    Pero las implementaciones de Rust y de Python las escribió el mismo autor

    Ejemplos:
      | control                                   | observado                                    |
      | C1 · lista de Rust con un par alterado     | 1 diferencia, en n = 4033                    |
      | C2 · cota 0,05·ln² n, más apretada         | 178 violaciones hasta 10⁷; primera en n = 9  |
      | C3 · criba contra fmpz.is_prime            | 0 diferencias en impares < 10⁵               |
      | C4 · criba de Rust contra criba de numpy   | 664 578 en ambas                             |

  @CA-04.13 @TC010 @cumple
  Esquema del escenario: Un oráculo trivial mata los Miller-Rabin con pocas bases
    Dado el mutante "<mutante>"
    Cuando lo comparo con la criba y con fmpz.is_prime
    Entonces observo "<observado>" y el mutante queda KILLED
    Y la evidencia queda en "evidence/TC010/TC010-c.json"
    Pero no dice que 12 o 13 bases sean seguras en general

    Ejemplos:
      | mutante                      | observado                                             |
      | MA · solo base 2              | primer fallo 2047; 16 errores en n < 10⁵              |
      | MB · 12 primeras bases        | falla 318665857834031151167461 y 3317044064679887385961981 |
      | MC · 13 primeras bases        | falla solo 3317044064679887385961981                  |
      | MD · 4 primeras bases         | falla 3215031751 y los otros tres grandes             |
      | ME · Fermat base 2            | primer fallo 341; 78 errores en n < 10⁵               |
      | MF · sin el bucle de cuadrados | primer fallo 5; 4 783 primos mal clasificados        |

  @CA-04.14 @TC010 @sobrevive
  Esquema del escenario: Tres mutantes sobreviven porque el conjunto de prueba no los distingue
    Dado el mutante "<mutante>"
    Cuando lo comparo con la criba y con fmpz.is_prime
    Entonces da 0 errores y queda SURVIVED
    Y la predicción era "<predicción>"
    Y la evidencia queda en "evidence/TC010/TC010-c.json"
    Pero se clasifica como punto ciego del conjunto de prueba, no como bug de Miller-Rabin

    Ejemplos:
      | mutante                          | predicción          |
      | MG · bases a ≤ ln² n              | SURVIVED            |
      | MH · bases a ≤ ln n               | sin predicción firme |
      | MI · 14 primeras bases (hasta 43) | sin predicción firme |
