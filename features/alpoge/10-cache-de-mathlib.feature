# language: es
# Registro previo: prereg/TC022a-cache-de-mathlib-contra-fuente.md (commit 0734965)
# Exploratorias, registradas después de ver TC022a: prereg/TC022a-x-reelaborar-modulos.md y prereg/TC022a-y-hilos.md
# Registro previo: prereg/TC022a-L-linux.md (TC022a-L: los mismos módulos elaborados en Linux x86_64, en guerra)
# Resultados: experiments/TC022a/RESULTADOS.md y experiments/TC022a-L/RESULTADOS.md
# Evidencia: evidence/TC022a/, evidence/TC022a-x/, evidence/TC022a-x-b/, evidence/TC022a-y/ y evidence/TC022a-L/

@HU-ALP-10 @alpoge @macmini @guerra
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

  @CA-ALP10.1 @TC022a @cumple
  Escenario: Las dos copias arrancan limpias y compilan
    Cuando reviso las fuentes de A y de B antes de empezar
    Entonces cada paquete está en el commit del manifiesto, sin cambios ni archivos ignorados, y no hay ningún .olean
    Y "lake exe cache get" y "lake build Statements" terminan con 0 en A
    Y "lake build --no-cache Statements" termina con 0 en B, con 8 691 módulos compilados en 58,7 minutos
    Pero que compile no dice qué hay dentro de los .olean

  @CA-ALP10.2 @TC022a @cumple
  Escenario: B no bajó nada
    Dado la hora de inicio del build de B
    Cuando reviso la fecha de cada artefacto de B y la carpeta de caché de B
    Entonces ninguno de los 139 048 artefactos es anterior al inicio del build
    Y la carpeta de caché de B sigue vacía y "B/.lake/cache" no existe

  @CA-ALP10.3 @TC022a @cumple
  Escenario: Los dos builds tienen los mismos módulos
    Cuando comparo el conjunto de .olean de A y de B, sin los módulos "Cache.*" del ejecutable de la caché
    Entonces los dos tienen los mismos 8 691 y ninguno está solo en A ni solo en B

  @CA-ALP10.4 @TC022a @falla
  Esquema del escenario: Los artefactos de la caché son los de la fuente, byte por byte
    Cuando comparo por SHA-256 cada archivo "<tipo>" de A con el de B
    Entonces se predijo «idénticos» con confianza <confianza>
    Pero observo "<observado>"

    Ejemplos:
      | tipo                                     | confianza | observado                                                                                       |
      | .olean, .olean.server y .olean.private   | 0,55      | .olean 8 691/8 691 y .olean.server 8 690/8 690 iguales; 10 de 8 690 .olean.private distintos     |
      | .ilean, .c, .ir, .ir.sig y .hash         | 0,50      | .c, .ir e .ir.sig iguales; 11 de 8 691 .ilean distintos, y los .hash de los archivos distintos   |

  @CA-ALP10.5 @TC022a @cumple
  Escenario: Los axiomas son los mismos
    Cuando corro "#print axioms" de los 4 enunciados de Statements y de 8 teoremas de Mathlib en A y en B
    Entonces la salida es idéntica: los 12 dan propext, Classical.choice y Quot.sound
    Pero "#print axioms" no revisa que las pruebas sean correctas

  @CA-ALP10.6 @TC022a @falla
  Escenario: La huella del entorno es la misma
    Cuando saco la huella de cada constante del entorno de "import Mathlib" en A y en B
    Entonces se predijo la misma huella con confianza 0,90
    Pero A tiene 771 134 constantes y B 771 140, y 20 líneas difieren
    Y todas las diferencias son lemas auxiliares privados ("_simp_1_N", "_abel_1_N") y el valor de las 4 declaraciones que los usan
    Y ningún tipo de una declaración pública cambia

  @CA-ALP10.7 @TC022a @cumple
  Escenario: El comparador ve un byte cambiado
    Dado un clon de A con un byte cambiado en "RiemannZeta.olean" y sin "HurwitzZeta.ilean"
    Cuando lo comparo con A
    Entonces marca exactamente ese .olean, con un byte distinto en la posición 29 224, y ese .ilean
    Y comparar A contra sí misma da 0 diferencias

  @CA-ALP10.8 @TC022a @medición
  Escenario: Cuánto cuesta compilar Mathlib en la Mac mini
    Cuando compilo Mathlib desde la fuente en B
    Entonces tarda 3 523,6 s y ocupa 12,5 GB de artefactos (A ocupa 7,1 GB)
    Y la memoria libre no baja del 46 % ni crece el swap
    Pero el piloto había estimado de 2 a 4 h y de 9 a 11 GB

  @CA-ALP10.9 @TC022a-x @TC022a-y @falla
  Escenario: Las diferencias no son azar de la máquina ni de los hilos
    Dado los 11 módulos con .olean.private o .ilean distintos
    Cuando los vuelvo a elaborar 6 veces con los hilos por defecto y una vez con 1, 2, 4, 16 y 64 hilos
    Entonces se predijo que alguna repetición saldría distinta (0,6) y que algún número de hilos daría lo de la caché (0,45)
    Pero las 11 elaboraciones de cada módulo dan exactamente lo de B, y ninguna lo de A
    Y los 4 módulos de control dan lo mismo en A, en B y en cada repetición
    Pero esto no dice de dónde viene la diferencia: la plataforma del CI (Linux x86_64) no se probó

  @CA-ALP10.10 @TC022a-x @falla
  Escenario: La primera exploratoria salió con código 1
    Dado la corrida "TC022a-x"
    Cuando el paso "entorno" corre "lean --version" fuera de un proyecto con "lean-toolchain"
    Entonces elan falla con «no default toolchain configured» y el recibo queda con código 1
    Y la corrida se repite como "TC022a-x-b" con un script nuevo, sin tocar la primera, y da lo mismo

  # TC022a-L (guerra, Linux x86_64). Los Antecedentes de arriba son de la Mac mini; en estos escenarios la máquina es
  # guerra (WSL Ubuntu 24.04, i7-12650H) y no hay copia B: se baja la caché de los 12 módulos y sus imports, y cada
  # módulo se vuelve a elaborar con "lake build -v" sobre la caché, 2 veces, con LEAN_NUM_THREADS=2.

  @CA-ALP10.11 @TC022a-L @cumple
  Escenario: En Linux la caché es la misma y el método compila solo el módulo
    Dado la caché oficial de los 12 módulos bajada en guerra con "lake exe cache get" (2 376 archivos)
    Cuando la comparo con la que bajó la Mac mini y vuelvo a elaborar cada módulo 2 veces
    Entonces las 6 extensiones de los 12 módulos son las mismas que bajó la Mac mini, como se predijo (0,95)
    Y cada una de las 24 repeticiones sale con 0, compila solo su módulo, no baja nada y la caché queda restaurada (0,9)
    Y el control "Algebra/Homology/Bifunctor" sale igual a la caché y a la Mac mini, 2 de 2 veces (0,9)

  @CA-ALP10.12 @TC022a-L @cumple
  Escenario: Lo que era igual sigue igual, y Linux es determinista
    Cuando comparo las 2 repeticiones de cada módulo entre sí, con la caché y con la Mac mini
    Entonces .olean, .olean.server, .c e .ir (y el .olean.private de "NormNum/Ineq") salen iguales a las dos, como se predijo (0,9)
    Y las 2 repeticiones de cada módulo dan lo mismo en las 6 extensiones (0,85)
    Y el depHash de la traza de Lake es el de la caché en los 12 (0,85): Lake ve las mismas entradas que donde se armó la caché

  @CA-ALP10.13 @TC022a-L @falla
  Escenario: Los 11 módulos elaborados en Linux salen iguales a la Mac mini, no a la caché
    Dado los 10 .olean.private y los 11 .ilean que en TC022a difieren entre la caché y la Mac mini
    Cuando los vuelvo a elaborar en Linux x86_64
    Entonces se predijo que los 11 saldrían iguales a la caché con confianza 0,55
    Pero los 11 salen iguales a la Mac mini, en 42 de 42 comparaciones (21 extensiones × 2 repeticiones), y distintos de la caché
    Y por la regla del registro, la diferencia no es de plataforma: es algo de cómo se armó la caché, que no entra en la traza de Lake
    Pero no dice qué hace distinto el CI de Mathlib, ni si la caché está bien o mal

  @CA-ALP10.14 @TC022a-L @medición
  Escenario: Cuánto cuesta en guerra
    Cuando corro TC022a-L como tarea programada de Windows
    Entonces tarda 524,8 s: 243 s en bajar la caché parcial y 247 s en las 24 elaboraciones
    Y C: no baja de 9,63 GB libres (se predijo no bajar de 8 GB, con 0,8), y la memoria disponible no baja de 6,5 GB
    Pero el disco de WSL no se encoge: C: quedó con 10,27 GB libres, 5 GB menos que antes del trabajo
