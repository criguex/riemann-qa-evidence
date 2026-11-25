# language: es
# Requisito: REQ-RH-005 · Reproducibilidad, trazabilidad e inyección de fallos (TRAZABILIDAD.md). Caso del plan: TC-012
# Registro previo: prereg/TC012-reproducibilidad.md (commit ba7cc8d)
# Resultados: experiments/TC012/RESULTADOS.md (con dos actualizaciones del orquestador sobre H3)
# Evidencia: evidence/TC012/

@HU-05 @REQ-RH-005
Característica: verificar.py da la misma huella en otros intérpretes, entornos y en GitHub
  Como persona que quiere repetir la auditoría sin el autor
  Quiero que la huella de los datos salga igual con otro Python, otra configuración y en el CI
  Para que «mismo resultado» signifique algo y un cambio de entorno no pase por un cambio de datos

  Antecedentes:
    Dado el commit exportado "e83723a8095f7dea4c81d99efc984d445d581d47" y su huella "F6D7-A505-EE09"
    Y un contenedor Linux x86_64

  @CA-05.16 @TC012 @cumple
  Esquema del escenario: La huella no cambia con el intérprete ni con el entorno
    Cuando corro verificar.py con "<eje>"
    Entonces la huella es "F6D7-A505-EE09" y el veredicto es REPRODUCIBLE
    Y la evidencia queda en "evidence/TC012/TC012.json"
    Pero solo se corrió Linux x86_64: nada sobre ARM64, macOS ni Windows

    Ejemplos:
      | eje                                                      |
      | H1 · Python 3.13.18, 3.12.3 y 3.9.25, y una repetición     |
      | H2 · TZ=Asia/Tokyo y LC_ALL=C                             |
      | H2 · semillas de hash 1, random y random                  |
      | H2 · una ruta con espacios y «ñ»                          |

  @CA-05.17 @TC012 @cumple
  Escenario: En GitHub Actions las tres versiones dan la huella local
    Dado el commit "e6a5acd" (corridas 45620634639 y 45620643854)
    Cuando el CI corre verificar.py con Python 3.9.25 en ubuntu-24.04 y 3.12.16 y 3.13.18 en ubuntu-latest
    Entonces la huella es "E746-4B52-7128" en las tres, igual que la local con Python 3.13.18
    Y los tres trabajos terminan con código 0 y el trabajo misma-huella pasa
    Y el veredicto de H3 es REPRODUCIBLE, con una desviación declarada
    Y lo registra "experiments/TC012/RESULTADOS.md" (actualización 2 del orquestador): no hay recibo en evidence/, porque son logs de GitHub
    Pero H3 decía «en ubuntu-latest»: Python 3.9 corre en ubuntu-24.04 porque ubuntu-latest ya no lo trae
    # Antes de G1 el veredicto fue parcial: 3.9 no corrió en GitHub (INFRA_ERROR) y 3.12 y 3.13 terminaban con código 1.

  @CA-05.18 @TC012 @cumple
  Esquema del escenario: Los controles de reproducibilidad responden
    Dado el control "<control>"
    Cuando lo corro
    Entonces observo "<observado>"
    Y la evidencia queda en "evidence/TC012/TC012.json"
    Pero la huella es la del commit e83723a, no la del último commit

    Ejemplos:
      | control                                        | observado                                      |
      | C1 · un bit volteado en evidence/C/M3.json      | huella A496-C22A-7E4E; recibos FALLA; exit 1   |
      | C2 · solo cambia la fecha de los archivos       | la misma huella F6D7-A505-EE09                 |
      | C3 · comparador con huellas iguales y distintas | REPRODUCIBLE y DIVERGE                         |
      | C4 · intérpretes distintos de verdad            | tres cadenas sys.version distintas             |

  @CA-05.19 @TC012 @cumple
  Esquema del escenario: La comparación detecta una huella que depende del entorno
    Dado el mutante "<mutante>"
    Cuando corro los 9 casos
    Entonces "<observado>" y el mutante queda KILLED
    Y la evidencia queda en "evidence/TC012/TC012.json"
    Pero un mutante tan fuerte como M2 lo mata cualquier comparación entre dos corridas

    Ejemplos:
      | mutante                                     | observado                                  |
      | M1 · la huella incluye la versión de Python   | diverge solo el eje intérprete             |
      | M2 · la huella incluye la hora               | las 9 corridas dan 9 huellas distintas     |
      | M3 · la huella itera un set sin ordenar      | divergen los ejes semilla e intérprete     |
      | M4 · la huella incluye la ruta absoluta      | diverge solo el eje ruta                   |

  @CA-05.20 @TC012 @falla
  Escenario: Con la semilla de hash fija, el orden de un set cambió entre versiones de Python
    Dado el mutante M3, con la predicción «con semilla fija sobreviviría»
    Cuando corro con PYTHONHASHSEED=0
    Entonces Python 3.9 da otra huella que 3.12 y 3.13
    Y esa parte de la predicción falló
    Y la evidencia queda en "evidence/TC012/TC012.json"
    Pero la causa no se investigó: sin confirmar

  @CA-05.21 @TC012 @sobrevive
  Escenario: Una huella que depende del sistema operativo no se ve aquí, como se predijo
    Dado el mutante M5, con platform.system() en la huella
    Cuando corro los 9 casos, todos en Linux
    Entonces sale una sola huella y el mutante queda SURVIVED, como se predijo
    Y la evidencia queda en "evidence/TC012/TC012.json"
    Pero es un punto ciego declarado: para cerrarlo hacen falta macOS y Windows, que aquí no se corren
