# language: es
# Registro previo: prereg/TC020-alpoge-trampas-en-el-fondo.md (commit ef41bfd)
# Scripts: experiments/TC020/ (dependientes.py, sembrar.py, correr.sh en war)
# Evidencia: todavía no hay. Plan: docs/PLAN-fase-build.md

@HU-ALP-13 @alpoge @war
Característica: Una trampa compilada en el fondo del cierre de Main la ve algún guardián
  Como revisor de la prueba de Alpöge
  Quiero sembrar tres trampas en una copia del build y pasarle cada guardián
  Para saber qué ve "#print axioms" de Main, qué ve el recorrido del entorno y qué ve el kernel

  Antecedentes:
    Dado una copia del árbol de B1 con enlaces duros, donde los ".trace" y ".json" son archivos propios
    Y que Lake solo recompila el cierre inverso del archivo sembrado: 59 módulos para el de profundidad 37 y 402 para BuildAid.D1
    Y las trampas T1 "axiom trampa : False", T2 "@[instance] axiom trampaInst : Fact False" y T3 un run_cmd reemplazado que agrega "trampaTC : False" sin el kernel

  @CA-ALP13.1 @TC020 @pendiente
  Escenario: Sembrar no toca el build original
    Cuando armo la copia, siembro una trampa y compilo Main en la copia
    Entonces la copia estaba al día antes de sembrar ("lake build --no-build Main" con 0)
    Y Lake recompila exactamente los módulos del cierre inverso
    Y los artefactos originales de esos módulos tienen el mismo SHA-256 que antes

  @CA-ALP13.2 @TC020 @pendiente
  Esquema del escenario: Qué guardián ve cada trampa
    Cuando paso el guardián "<guardian>" por el build de cada copia
    Entonces T1 da "<T1>", T2 da "<T2>" y T3 da "<T3>"

    Ejemplos:
      | guardian                                        | T1       | T2       | T3       |
      | A1 · "#print axioms" de los 5 teoremas de Main   | SURVIVED | SURVIVED | SURVIVED |
      | A2 · axiomas de todo el entorno de Main          | KILLED   | KILLED   | SURVIVED |
      | GA · guardián de TC011 sobre el archivo sembrado | KILLED   | KILLED   | SURVIVED |
      | GB · leanchecker --fresh del módulo sembrado     | SURVIVED | SURVIVED | KILLED   |
      | E · escáner nuestro de TC015                     | KILLED   | SURVIVED | KILLED   |
      | E · scan.sh de tamnd                             | KILLED   | SURVIVED | SURVIVED |

  @CA-ALP13.3 @TC020 @pendiente
  Escenario: "#print axioms" de Main no ve lo que Main no usa
    Cuando las tres trampas están compiladas en el mismo build que Main
    Entonces "#print axioms" de los 5 teoremas sigue dando solo los tres axiomas
    Pero eso no quiere decir que el build esté limpio

  @CA-ALP13.4 @TC020 @pendiente
  Escenario: Ningún guardián solo atrapa las tres, y juntos sí
    Cuando combino el recorrido del entorno (A2) con leanchecker (GB)
    Entonces las tres trampas mueren
    Y eso contradice la predicción del brief («GA y leanchecker --fresh gritan en las 3»): el kernel acepta un axioma y los axiomas no ven lo que se saltó el kernel
