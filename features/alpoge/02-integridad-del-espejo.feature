# language: es
# Registro previo: prereg/TC013-alpoge-integridad-y-guardianes-del-espejo.md (commit 20c2c4e)
# Resultados: experiments/TC013/RESULTADOS.md
# Evidencia: evidence/TC013/
# Los puntos ciegos se resumen en FINDINGS.md, «Puntos ciegos de guardianes ajenos».

@HU-ALP-1 @alpoge
Característica: Los guardianes del espejo tamnd ven los cambios a la prueba de Alpöge
  Como revisor de la prueba de Alpöge
  Quiero sembrar cambios en una réplica del espejo tamnd/riemann-lean y ver cuál de sus guardianes los nota
  Para saber si «la copia es igual al original» quiere decir lo que dice

  Antecedentes:
    Dado el archivo de alpo.ge "lean.tar.gz" de 239 275 554 bytes con SHA-256 "9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc"
    Y los scripts y manifiestos de tamnd/riemann-lean en el commit "54f24d40"
    Y tres guardianes: verify-source.sh de tamnd, el CI de tamnd (sha256sum -c) y el nuestro, que compara contra el original de alpo.ge en las dos direcciones
    Y el MacBook Pro de Cristian (macOS 26.6.2 arm64, Python 3.14.7)

  @CA-ALP1.1 @TC013 @cumple
  Escenario: Sin cambios, los tres guardianes dan OK
    Dado la réplica sin cambios
    Cuando corro los tres guardianes
    Entonces los tres terminan con exit 0
    Y el árbol de alpo.ge tiene 175 190 archivos y coincide archivo por archivo con el manifiesto de tamnd: 0 modificados, 0 faltantes, 0 agregados
    Y la evidencia queda en "evidence/TC013/TC013.json"
    Pero esto no dice nada sobre la corrección matemática de la prueba ni sobre RH

  @CA-ALP1.2 @TC013 @cumple
  Esquema del escenario: Nuestro guardián mata cada cambio
    Dado el mutante "<mutante>" sobre un clon de la réplica
    Cuando corro nuestro guardián
    Entonces el mutante queda KILLED, como se predijo
    Y la evidencia queda en "evidence/TC013/TC013.json"
    Pero no se probó qué pasa si cambian a la vez el original de alpo.ge y el espejo

    Ejemplos:
      | mutante                                                  |
      | M1 · 1 / 2 cambiado por 1 / 3 en Statements.lean          |
      | M2 · M1 más la línea de files.sha256 reescrita            |
      | M3 · archivo intruso lean/src/Intruso.lean                |
      | M4 · Main.lean renombrado a Main2.lean                    |
      | M5 · Main.lean borrado                                    |
      | M6 · CRLF en Main.lean                                    |

  @CA-ALP1.3 @TC013 @sobrevive
  Esquema del escenario: verify-source.sh deja pasar un contenido cambiado y dice que todo está igual
    Dado el mutante "<mutante>"
    Cuando corro verify-source.sh de tamnd
    Entonces termina con exit 0 e imprime «ok: lean/ is the same as the release»
    Y el mutante queda SURVIVED, como se predijo
    Y la evidencia queda en "evidence/TC013/TC013.json"
    Pero la frase es falsa: el script solo compara la lista de nombres del lean/ local, nunca su contenido

    Ejemplos:
      | mutante                                             |
      | M1 · Statements.lean con s.re = 1 / 3                |
      | M6 · CRLF en Main.lean                               |

  @CA-ALP1.4 @TC013 @sobrevive
  Esquema del escenario: El CI de tamnd no ve un manifiesto reescrito ni un archivo agregado
    Dado el mutante "<mutante>"
    Cuando corro "sha256sum -c manifests/files.sha256" como lo describe SOURCE.md
    Entonces pasa y el mutante queda SURVIVED, como se predijo
    Y la evidencia queda en "evidence/TC013/TC013.json"
    Pero "<por qué>"

    Ejemplos:
      | mutante                                        | por qué                                                                 |
      | M2 · M1 más su línea de files.sha256 reescrita  | el manifiesto vive en el mismo repo: solo uno anclado afuera lo atrapa  |
      | M3 · archivo intruso lean/src/Intruso.lean      | sha256sum -c solo revisa lo que lista                                   |

  @CA-ALP1.5 @TC013 @cumple
  Esquema del escenario: Cada guardián de tamnd mata lo que el otro deja pasar
    Dado el mutante "<mutante>"
    Cuando corro "<guardián>"
    Entonces el mutante queda KILLED, como se predijo
    Y la evidencia queda en "evidence/TC013/TC013.json"
    Pero el CI de GitHub de tamnd no se corrió: se reprodujo el comando de su SOURCE.md

    Ejemplos:
      | mutante                         | guardián           |
      | M1 · 1 / 2 cambiado por 1 / 3    | el CI de tamnd     |
      | M2 · manifiesto reescrito        | verify-source.sh   |
      | M3 · archivo intruso             | verify-source.sh   |
      | M4 · Main.lean renombrado        | los dos            |
      | M5 · Main.lean borrado           | los dos            |
      | M6 · CRLF en Main.lean           | el CI de tamnd     |

  @CA-ALP1.6 @TC013 @cumple
  Escenario: Cambiar solo las fechas no da falsa alarma
    Dado el mutante M7, que solo cambia la fecha de todo lean/
    Cuando corro los tres guardianes
    Entonces los tres dan PASS
    Y las predicciones quedan 21 de 21 acertadas
    Y la evidencia queda en "evidence/TC013/TC013.json"
    Pero ningún sobreviviente es un error de la prueba de Alpöge: el original y la copia son idénticos hoy
