# language: es
# Registro previo: prereg/TC015-alpoge-escaneres-de-atajos.md (commit 20c2c4e)
# Resultados: experiments/TC015/RESULTADOS.md
# Evidencia: evidence/TC015/ (la primera corrida, interrumpida en la Mac, en evidence/TC015/interrumpida-mac/LEEME.md; FINDINGS.md, F8)

@HU-ALP-3 @alpoge
Característica: Los escáneres de texto ven algunos atajos en la prueba de Alpöge, no todos
  Como revisor de la prueba de Alpöge
  Quiero sembrar atajos (sorry, axiom, native_decide, skipKernelTC, macros) y ver si los escáneres de texto los encuentran
  Para medir el tamaño del hueco que deja un escáner de texto frente a "#print axioms" sobre el entorno compilado

  Antecedentes:
    Dado el árbol de Alpöge del ".tar.gz" "9631b4f0…49c7fc", extraído de nuevo en war
    Y dos escáneres: scan.sh de tamnd (S-tamnd) y nuestro escaner.py (S-nuestro)
    Y la máquina war (WSL2 Ubuntu, Python 3.12.3, 12 hilos y 30 GB)
    Y que los mutantes no se compilan: se mide al escáner, no a Lean

  @CA-ALP3.1 @TC015 @cumple
  Escenario: Sin cambios, los dos escáneres pasan
    Dado el árbol sin cambios
    Cuando corro S-tamnd y S-nuestro
    Entonces los dos dan PASS
    Y la evidencia queda en "evidence/TC015/TC015.json"
    Pero un PASS de un escáner de texto no prueba que no haya axiomas

  @CA-ALP3.2 @TC015 @cumple
  Esquema del escenario: Los dos escáneres atrapan los atajos escritos de la forma obvia
    Dado el mutante "<mutante>"
    Cuando corro S-tamnd y S-nuestro
    Entonces los dos lo marcan KILLED, como se predijo
    Y la evidencia queda en "evidence/TC015/TC015.json"
    Pero que el escáner lo vea no dice si el mutante compila en Lean

    Ejemplos:
      | mutante                                         |
      | M1 · theorem trampa : False := by sorry           |
      | M2 · sorryAx                                     |
      | M3 · axiom al inicio de línea                    |
      | M6 · set_option debug.skipKernelTC               |
      | M9 · native_decide                               |
      | M10 · implemented_by                             |

  @CA-ALP3.3 @TC015 @sobrevive
  Esquema del escenario: Tres atajos pasan los dos escáneres, como se predijo
    Dado el mutante "<mutante>"
    Cuando corro S-tamnd y S-nuestro
    Entonces los dos lo dejan pasar: SURVIVED, como se predijo
    Y la evidencia queda en "evidence/TC015/TC015.json"
    Pero "<por qué>"

    Ejemplos:
      | mutante                                                     | por qué                                                                    |
      | M4 · @[instance] axiom trampa : Fact False                   | los patrones anclados al inicio de línea no ven un axiom tras un atributo  |
      | M5 · #check Nat axiom trampa : False                         | ni tras otro comando en la misma línea                                     |
      | M8 · run_cmd reemplazado que arma skipKernelTC por partes     | un tope por conteo no ve un reemplazo: run_cmd sigue en 5 de 5 permitidos  |

  @CA-ALP3.4 @TC015 @sobrevive
  Escenario: Redefinir RiemannHypothesis con notation pasa el escáner de tamnd
    Dado el mutante M7: notation "RiemannHypothesis" => True
    Cuando corro S-tamnd y S-nuestro
    Entonces S-tamnd lo deja pasar: SURVIVED, como se predijo
    Y S-nuestro lo marca KILLED, porque macro_syntax_notation sube de 1813 a 1814
    Y la evidencia queda en "evidence/TC015/TC015.json"
    Pero S-tamnd no busca notation; no es un reproche: su scan.sh ya advierte que no reemplaza a "#print axioms"

  @CA-ALP3.5 @TC015 @cumple
  Escenario: Un comentario que menciona sorry da falsa alarma, como se predijo
    Dado el control C1: el comentario "-- no usamos sorry ni axiom"
    Cuando corro S-tamnd y S-nuestro
    Entonces los dos lo marcan KILLED: falsa alarma, como se predijo
    Y las predicciones quedan 22 de 22, sin inválidas
    Y la evidencia queda en "evidence/TC015/TC015.json"
    Pero una falsa alarma así hace que la gente aprenda a ignorar el escáner

  @CA-ALP3.6 @TC015 @pendiente
  Escenario: Los atajos que sobreviven son trampas reales en Lean
    Dado los mutantes M4, M5, M7 y M8
    Cuando se compilen en la fase con build
    Entonces se sabrá si compilan y engañan al kernel
    Pero hoy solo se sabe lo que vio el escáner, en "evidence/TC015/TC015.json"
    # Sin confirmar hasta la fase con build (experiments/TC015/RESULTADOS.md).
