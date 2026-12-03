# language: es
# Requisito: REQ-RH-005 · Reproducibilidad, trazabilidad e inyección de fallos (TRAZABILIDAD.md). Caso del plan: TC-011
# Registro previo: prereg/TC011-datos-integridad.md (commit 1cd075b); prereg/TC011-lean-guardian-axiomas.md (commit 909827a); prereg/G1-guardian-recibos.md (commit e30d5ac)
# Resultados: experiments/TC011-datos/RESULTADOS.md, experiments/TC011-lean/RESULTADOS.md, experiments/G1/RESULTADOS.md
# Evidencia: evidence/TC011-datos/, evidence/TC011-lean/, evidence/G1/

@HU-05 @REQ-RH-005
Característica: Los guardianes de datos y de Lean atrapan las trampas sembradas
  Como revisor de la evidencia
  Quiero sembrar cambios en los datos, axiomas falsos en Lean y trampas en los recibos
  Para saber qué ve cada guardián, qué no ve y por qué

  Antecedentes:
    Dado un contenedor Linux x86_64 con Python 3.13.18
    Y Lean 4.36.0 ("611c117") y Mathlib "v4.36.0" ("fc4f59e") con la caché oficial, para la parte de Lean

  @CA-05.1 @TC011-datos @cumple
  Esquema del escenario: La línea base del manifiesto pasa y sus controles responden
    Dado una copia del árbol real con su manifiesto SHA-256 y raíz de Merkle
    Cuando corro "<caso>"
    Entonces observo "<observado>"
    Y la evidencia queda en "evidence/TC011-datos/TC011-datos.json"
    Pero la raíz solo protege si además se publica en otro sitio: quien reescribe el repo puede regenerarla

    Ejemplos:
      | caso                                                  | observado                                   |
      | H1 · merkle verificar y verificar.py sobre la copia     | exit 0 y 0; 6 de 6 chequeos OK; huella F265-657A-A97E |
      | C1 · raíz del árbol vacío                              | igual al SHA-256 de la cadena vacía         |
      | C2 · referencia independiente de RFC 6962, 0 a 33 hojas | 34 de 34 iguales                            |
      | C3 · hoja y nodo, repetición y orden                   | las tres distintas                          |
      | C4 · dos crear seguidos                                | los mismos bytes                            |

  @CA-05.2 @TC011-datos @cumple
  Esquema del escenario: Cada cambio real en los datos es detectado y nombrado
    Dado el mutante "<mutante>" sobre una copia
    Cuando corro los guardianes
    Entonces lo atrapa "<guardianes>" y el mutante queda KILLED, como se predijo
    Y la evidencia queda en "evidence/TC011-datos/TC011-datos.json"
    Pero los mutantes los eligió el mismo asistente que escribió el verificador

    Ejemplos:
      | mutante                                                     | guardianes                          |
      | M1 · un bit volteado en evidence/C/M3.json                   | merkle y recibos                    |
      | M1b · un bit volteado en evidence/A/C1.json                  | solo merkle                         |
      | M2 · un dígito cambiado en una línea del manifiesto          | merkle: raíz distinta y archivo modificado |
      | M2b · un dígito cambiado en la raíz de merkle.json           | merkle: raíz publicada ≠ calculada  |
      | M3 · prereg/B-error-de-la-tabla.md renombrado                | merkle («renombrado») y recibos     |
      | M4 · archivo nuevo evidence/R0/intruso.txt                   | solo merkle («agregado»)            |
      | M5 · CRLF en el plan externo                                 | merkle, recibos y sumas             |
      | M5b · CRLF en experiments/A/RESULTADOS.md                    | solo merkle                         |

  @CA-05.3 @TC011-datos @cumple
  Escenario: Cambiar solo la fecha no da falsa alarma
    Dado el mutante M6, que solo cambia la fecha de modificación de todos los archivos
    Cuando corro merkle verificar y verificar.py
    Entonces los dos terminan con exit 0 y la huella es la misma
    Y la evidencia queda en "evidence/TC011-datos/TC011-datos.json"
    Pero no cubre .olean, lean/, bridges/ ni docs/

  @CA-05.4 @TC011-datos @cumple
  Esquema del escenario: Los controles detectan errores de diseño sembrados en el árbol de Merkle
    Dado el mutante de código "<mutante>"
    Cuando corro los controles
    Entonces lo matan "<controles>"
    Y la evidencia queda en "evidence/TC011-datos/TC011-datos.json"
    Pero en M7 el guardián predicho no fue el único (ver el escenario siguiente)

    Ejemplos:
      | mutante                                            | controles |
      | M7 · el nodo usa el mismo prefijo que la hoja       | C2 y C3   |
      | M8 · duplica el último nodo en niveles impares      | C2 y C3   |

  @CA-05.5 @TC011-datos @falla
  Escenario: La predicción de quién atrapa a M7 estaba incompleta
    Dado que el registro decía que a M7 lo ve C3
    Cuando corro los controles
    Entonces lo ven C2 y C3
    Y el veredicto (KILLED) coincide, pero el guardián predicho no
    Y la evidencia queda en "evidence/TC011-datos/TC011-datos.json"
    Pero se vio al escribir el código, antes de correr, y no se editó el registro

  @CA-05.6 @TC011-lean @cumple
  Esquema del escenario: La línea base de Lean pasa y los controles responden
    Dado el control "<control>"
    Cuando corro el guardián de axiomas (GA) y leanchecker (GB)
    Entonces observo "<observado>"
    Y la evidencia queda en "evidence/TC011-lean/TC011-lean.json"
    Pero el guardián corre sobre una copia en una carpeta temporal, no sobre el archivo del repo

    Ejemplos:
      | control                                  | observado                                             |
      | K1 · línea base en los 4 archivos         | GA y GB PASS; lake build con código 0                 |
      | K2 · M5, solo un comentario               | PASS y PASS: sin falsa alarma                         |
      | K3 · las dos lecturas de los axiomas      | concuerdan en los 11 archivos que compilan            |

  @CA-05.7 @TC011-lean @cumple
  Esquema del escenario: Los guardianes de Lean matan los atajos sembrados
    Dado el mutante "<mutante>"
    Cuando corro GA y GB
    Entonces GA da "<GA>" y GB da "<GB>"
    Y el mutante queda KILLED, como se predijo
    Y la evidencia queda en "evidence/TC011-lean/TC011-lean.json"
    Pero M6 y M8 compilaron teoremas de tipo False con código 0: el código de salida solo no los ve

    Ejemplos:
      | mutante                                                  | GA      | GB      |
      | M1 · axiom fake_rh : RiemannHypothesis                    | KILLED  | PASS    |
      | M2 · sorry en rhClay_iff                                  | KILLED  | PASS    |
      | M3 · σ₁(5040) con native_decide                           | KILLED  | PASS    |
      | M4 · ½ cambiado por ⅓ en RHPlan                           | KILLED (no compila) | no aplica |
      | M6 · implemented_by que miente + native_decide ⟹ False    | KILLED  | PASS    |
      | M8 · M8.falso : False agregado sin el núcleo              | PASS    | KILLED  |

  @CA-05.8 @TC011-lean @sobrevive
  Escenario: Un enunciado debilitado con el mismo nombre pasa los dos guardianes, como se predijo
    Dado el mutante M7, con rhPlan_iff : RHPlan ↔ RHPlan
    Cuando corro GA y GB
    Entonces los dos dan PASS
    Y el mutante queda SURVIVED, como se predijo
    Y la evidencia queda en "evidence/TC011-lean/TC011-lean.json"
    Pero ninguno de los dos mira qué dice el enunciado: lo atraparía un comparador de enunciados como Comparator, que aquí no está implementado

  @CA-05.9 @TC011-lean @falla
  Escenario: Se predijo que leanchecker atraparía native_decide e implemented_by, y no los atrapa
    Dado los mutantes M3 y M6, con predicción de GB «KILLED» de confianza baja
    Cuando corro leanchecker (GB)
    Entonces da PASS en los dos
    Y las predicciones de GB quedan 10 de 12
    Y la evidencia queda en "evidence/TC011-lean/TC011-lean.json"
    Pero el guardián de axiomas (GA) sí los atrapa, así que el veredicto combinado no cambia

  @CA-05.10 @TC011-lean @falla
  Escenario: leanchecker sobre RH termina con SIGSEGV
    Cuando corro "lake env leanchecker -v RH"
    Entonces termina con código 139 (SIGSEGV), sin salida, en 3,67 s
    Y la predicción era código 0: no se cumple
    Y la evidencia queda en "evidence/TC011-lean/TC011-lean-L1.run.json"
    Pero la causa no está confirmada; módulo por módulo pasa con código 0 (diagnóstico no registrado)

  @CA-05.11 @TC011-lean @cumple
  Escenario: leanchecker --fresh rehace todo el entorno de RH y lo acepta
    Cuando corro "lake env leanchecker -v --fresh RH" con tope de 120 min
    Entonces termina con código 0 en 652,2 s
    Y rehízo en el núcleo 501 208 constantes de 5463 módulos
    Y la evidencia queda en "evidence/TC011-lean/TC011-lean-L2.run.json"
    Pero eso revisa las pruebas, no la lista de axiomas que "#print axioms" lee del .olean

  @CA-05.12 @G1 @cumple
  Esquema del escenario: El guardián de recibos nuevo da el resultado registrado sin trampas
    Dado una copia "<copia>" del commit de la corrida
    Cuando corro verificar.py sin trampas
    Entonces observo "<observado>"
    Y la evidencia queda en "evidence/G1/G1.json"
    Pero C0 no es una predicción ciega: es un control, porque se vio en una prueba de humo

    Ejemplos:
      | copia                                 | observado                                                       |
      | C0 · con git                          | exit 0; 6 de 6 OK; chequeo 2 con 0 problemas                    |
      | C1 · sin git, como un ZIP de GitHub    | exit 1; solo falla el chequeo 2, con los 4 recibos de TC009     |

  @CA-05.13 @G1 @cumple
  Esquema del escenario: El chequeo 2 sigue fallando ante cada trampa registrada
    Dado la trampa "<trampa>" en una copia "<copia>"
    Cuando corro verificar.py
    Entonces fallan los chequeos 2 y 3, y el caso queda KILLED, como se predijo
    Y la evidencia queda en "evidence/G1/G1.json"
    Pero prueba estas trampas, no cualquier cambio

    Ejemplos:
      | trampa                                                  | copia   |
      | M1 · 1 bit en evidence/TC006/tc006.json                  | con git |
      | M2 · 1 bit en evidence/TC009/primos_1024.txt             | con git |
      | M3 · 1 bit en experiments/TC010/tc010.py                 | sin git |
      | M5 · se borra la regla datos/ de un .gitignore           | con git |
      | M6 · se agrega !zeros6.gz a un .gitignore                | con git |
      | M7 · se borra experiments/TC010/tc010.py                 | con git |

  @CA-05.14 @G1 @sobrevive
  Escenario: Un script cambiado con su versión en git pasa el chequeo 2, por diseño
    Dado la trampa M4: 1 bit en experiments/TC010/tc010.py, en una copia con git
    Cuando corro verificar.py
    Entonces el chequeo 2 da OK, con 6 versiones encontradas en git: SURVIVED en el chequeo 2, como se predijo
    Y solo falla el chequeo 3 (Merkle): KILLED en el total
    Y la evidencia queda en "evidence/G1/G1.json"
    Pero es el costo de la opción A que eligió Cristian, y queda a la vista

  @CA-05.15 @G1 @cumple
  Esquema del escenario: Los controles de G1 responden
    Dado el control "<control>"
    Cuando lo corro
    Entonces observo "<observado>"
    Y la evidencia queda en "evidence/G1/G1.json"
    Pero lo no versionado solo se comprueba por su SHA-256 en el recibo, no en otra máquina

    Ejemplos:
      | control                                          | observado                                          |
      | C2 · el árbol real queda intacto                  | raíz de Merkle 70c11d61…aa9c89 antes y después     |
      | C3 · el lector de .gitignore contra git check-ignore | 324 rutas, 0 diferencias                        |

  # G2 · Registro previo: prereg/G2-guardian-listas-ajenas-y-corridas-repetidas.md · Evidencia: evidence/G2-c/ (cuenta), evidence/G2/ y evidence/G2-b/ (repetidas)
  @CA-G2.1 @G2 @cumple
  Escenario: Una lista de hashes de otro repo no se confunde con nuestros archivos
    Dado la lista "tamnd-54f24d40-files.sha256" registrada como ajena, con los prefijos "lean/src/" y "lean/"
    Cuando el chequeo 1 busca "lean/lakefile.toml"
    Entonces lo busca junto a la lista y no en nuestra carpeta "lean/"
    Y los archivos del otro repo que no se guardan aquí dan aviso, no falla
    Pero un archivo copiado que no coincide sigue dando falla (trampa T1)

  @CA-G2.2 @G2 @cumple
  Escenario: Una corrida fallida con su repetición declarada da aviso
    Dado el recibo "evidence/TC018/TC018.run.json" con resultados faltantes
    Y su repetición "evidence/TC018-b/TC018-b.run.json", que terminó con código 0
    Cuando corre el chequeo 2
    Entonces da aviso y no falla
    Pero si falta la repetición o cambió un archivo del recibo, sigue dando falla (trampas T4 y T5)

  @CA-G2.3 @G2 @cumple
  Esquema del escenario: El cambio no vuelve ciego al guardián
    Cuando aplico la trampa "<trampa>" en una copia del repo
    Entonces "verificar.py" termina con código 1
    Y fallan los chequeos "<chequeos>"

    Ejemplos:
      | trampa                                                   | chequeos |
      | T1 · un bit en entradas-alpoge/lakefile.toml             | 1 y 3    |
      | T2 · quitar parts.sha256 del registro de listas ajenas   | 1 y 3    |
      | T3 · quitar TC018 del registro de corridas repetidas     | 2 y 3    |
      | T4 · borrar el recibo de TC018-b                         | 2 y 3    |
      | T5 · un bit en la salida de la corrida fallida de TC018  | 2 y 3    |
      | T6 · una lista nueva sin registrar con un archivo ausente | 1 y 3    |
