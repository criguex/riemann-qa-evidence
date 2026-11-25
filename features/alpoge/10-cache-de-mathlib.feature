# language: es
# Registro previo: prereg/TC022a-cache-de-mathlib-contra-fuente.md
# Resultados: experiments/TC022a/RESULTADOS.md
# Evidencia: evidence/TC022a/

@HU-ALP-10 @alpoge @macmini
Característica: La caché oficial de Mathlib es lo que sale de compilar Mathlib desde la fuente
  Como revisor de la prueba de Alpöge
  Quiero comparar los .olean que baja "lake exe cache get" con los que salen de compilar Mathlib en mi máquina
  Para saber si lo que leen "#print axioms" y el kernel en TC018 y TC023 depende de confiar en el CI de Mathlib

  Antecedentes:
    Dado Lean "v4.33.1" y Mathlib en el commit "0df444a", con los 9 paquetes del manifiesto de TC018
    Y la Mac mini de Cristian (Apple M2 Pro, 10 núcleos, 16 GB, macOS 26.2, arm64)
    Y una copia A que baja la caché oficial a una carpeta vacía
    Y una copia B que compila Mathlib desde la fuente con "lake build --no-cache" y todas las cachés apagadas
    Y que las dos copias salen de los mismos checkouts de git, en su commit y sin un solo artefacto de build
    Y un freno que para el build si el disco baja de 10 GB libres

  @CA-ALP10.1 @TC022a @pendiente
  Escenario: Las dos copias arrancan limpias y compilan
    Cuando reviso las fuentes de A y de B antes de empezar
    Entonces cada paquete está en el commit del manifiesto, sin cambios ni archivos ignorados, y no hay ningún .olean
    Y "lake exe cache get" y "lake build Statements" terminan con 0 en A
    Y "lake build --no-cache Statements" termina con 0 en B
    Pero que compile no dice qué hay dentro de los .olean

  @CA-ALP10.2 @TC022a @pendiente
  Escenario: B no bajó nada
    Dado la hora de inicio del build de B
    Cuando reviso la fecha de cada artefacto de B y la carpeta de caché de B
    Entonces ningún artefacto es anterior al inicio del build
    Y la carpeta de caché de B sigue vacía

  @CA-ALP10.3 @TC022a @pendiente
  Escenario: Los dos builds tienen los mismos módulos
    Cuando comparo el conjunto de .olean de A y de B, sin los módulos "Cache.*" del ejecutable de la caché
    Entonces no hay ningún módulo que esté solo en A ni solo en B

  @CA-ALP10.4 @TC022a @pendiente
  Esquema del escenario: Los artefactos de la caché son los de la fuente, byte por byte
    Cuando comparo por SHA-256 cada archivo "<tipo>" de A con el de B
    Entonces son idénticos, como se predijo con confianza <confianza>
    Pero si no lo son, se publica cuántos difieren, en qué paquetes y en qué parte del archivo

    Ejemplos:
      | tipo                                     | confianza |
      | .olean, .olean.server y .olean.private   | 0,55      |
      | .ilean, .c, .ir, .ir.sig y .hash         | 0,50      |

  @CA-ALP10.5 @TC022a @pendiente
  Escenario: Los axiomas y el entorno son los mismos
    Cuando corro "#print axioms" de los 4 enunciados de Statements y de 8 teoremas de Mathlib en A y en B
    Y saco la huella de cada constante del entorno de "import Mathlib" en A y en B
    Entonces la salida de "#print axioms" es idéntica
    Y la huella es la misma
    Pero la huella usa un hash estructural de 32 bits, no criptográfico

  @CA-ALP10.6 @TC022a @pendiente
  Escenario: El comparador ve un byte cambiado
    Dado un clon de A con un byte cambiado en "RiemannZeta.olean" y sin "HurwitzZeta.ilean"
    Cuando lo comparo con A
    Entonces marca exactamente ese .olean, con un byte distinto en esa posición, y ese .ilean
    Y comparar A contra sí misma da 0 diferencias

  @CA-ALP10.7 @TC022a @medicion
  Escenario: Cuánto cuesta compilar Mathlib en la Mac mini
    Cuando compilo Mathlib desde la fuente en B
    Entonces anoto el tiempo, los módulos, el disco de A y de B, la RAM y la carga
    Pero el piloto estimó de 2 a 4 h (cota de 5 h) y de 9 a 11 GB para B, y eso no es una predicción de veredicto
