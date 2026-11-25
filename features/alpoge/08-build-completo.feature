# language: es
# Registro previo: prereg/B1-build-completo-alpoge-war.md
# Evidencia: evidence/B1/

@HU-B1 @alpoge @war
Característica: La prueba de Alpöge compila entera en war
  Como revisor de la prueba de Alpöge
  Quiero compilar los 175 187 módulos con la versión de Lean y de Mathlib que fijó el autor
  Para tener la base sobre la que se miden los axiomas, las trampas y los kernels independientes

  Antecedentes:
    Dado el árbol de Alpöge con SHA-256 "9631b4f0…49c7fc"
    Y Lean "v4.33.1" con Mathlib "0df444a" y su caché oficial
    Y el directorio de trabajo del piloto B0, con 2 014 módulos ya compilados
    Y un barrendero que borra los "setup.json" de los módulos ya compilados
    Y un freno que para el build si C: baja de 30 GB libres

  @CA-B1.1 @pendiente
  Escenario: El build termina sin errores
    Cuando corro "lake build" con los 11 objetivos por defecto
    Entonces termina con código de salida 0
    Y no aparece ninguna línea "error:" en "evidence/B1/build.tsv.gz"
    Pero que compile no dice qué axiomas usa: eso es TC017

  @CA-B1.2 @pendiente
  Escenario: Cada módulo deja su .olean
    Dado los 175 187 archivos ".lean" que contó TC014
    Cuando cuento los ".olean" del proyecto al terminar
    Entonces hay exactamente 175 187

  @CA-B1.3 @pendiente
  Escenario: El disco alcanza
    Cuando el barrendero borra los "setup.json" de los módulos ya compilados
    Entonces C: nunca baja de 30 GB libres
    Y el freno no salta

  @CA-B1.4 @pendiente
  Escenario: Borrar los setup.json no obliga a recompilar
    Dado el log del build con cada módulo compilado
    Cuando busco módulos que aparezcan dos veces como "Built"
    Entonces no hay ninguno

  @CA-B1.5 @pendiente
  Escenario: La memoria alcanza
    Cuando comparo el contador "oom_kill" del kernel antes y después
    Entonces no cambió

  @CA-B1.6 @medición
  Escenario: Se mide el costo real del build completo
    Cuando termina el build
    Entonces publico la duración, el ritmo por hora, la RAM máxima, el mínimo de C: libre y los bytes que borró el barrendero en "evidence/B1/resumen.json"
    Y comparo con la estimación de B0: de 42 a 47 h y unos 160 GB
