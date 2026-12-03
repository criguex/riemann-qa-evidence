# language: es
# Registro previo: prereg/B1-build-completo-alpoge-war.md
# Evidencia: evidence/B1/B1/ (B1, cortada), evidence/B1/B1-b/ (B1-b, con recibo). Resultados: experiments/B1/RESULTADOS.md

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

  # B1 se cortó el 28-nov (wsl --shutdown, con WSL en su tope de 30,8 GB): sin recibo ni resumen.json.
  # Sus escenarios se deciden con lo que dejó en evidence/B1/B1/ hasta el corte; el build completo lo terminó B1-b.
  @CA-B1.1 @falla @cortada
  Escenario: El build termina sin errores
    Cuando corro "lake build" con los 11 objetivos por defecto
    Entonces termina con código de salida 0
    Y no aparece ninguna línea "error:" en "evidence/B1/B1/build.tsv.gz"
    Pero B1 no terminó: se cortó sin código de salida, con 0 líneas "error:" en 158 810 módulos compilados
    Y que compile no dice qué axiomas usa: eso es TC017

  @CA-B1.2 @falla @cortada
  Escenario: Cada módulo deja su .olean
    Dado los 175 187 archivos ".lean" que contó TC014
    Cuando cuento los ".olean" del proyecto al terminar
    Entonces hay exactamente 175 187
    Pero B1 se cortó en 160 830 (última muestra de "evidence/B1/B1/recursos.csv"); los que faltaban los compiló B1-b

  @CA-B1.3 @cumple
  Escenario: El disco alcanza
    Cuando el barrendero borra los "setup.json" de los módulos ya compilados
    Entonces C: nunca baja de 30 GB libres
    Y el freno no salta
    Pero vale hasta el corte: C: bajó como mínimo a 129,2 GB libres y no hay "freno.txt"

  @CA-B1.4 @cumple
  Escenario: Borrar los setup.json no obliga a recompilar
    Dado el log del build con cada módulo compilado
    Cuando busco módulos que aparezcan dos veces como "Built"
    Entonces no hay ninguno
    Pero vale hasta el corte: 158 810 módulos "Built" en B1, 0 repetidos, y ninguno vuelve a aparecer en B1-b

  @CA-B1.5 @falla @cortada
  Escenario: La memoria alcanza
    Cuando comparo el contador "oom_kill" del kernel antes y después
    Entonces no cambió
    Pero B1 no dejó la lectura final de "oom_kill" ("oom.txt" solo tiene la inicial) y WSL dejó de responder en su tope de 30,8 GB

  @CA-B1.6 @medición
  Escenario: Se mide el costo real del build completo
    Cuando termina el build
    Entonces publico la duración, el ritmo por hora, la RAM máxima, el mínimo de C: libre y los bytes que borró el barrendero en "experiments/B1/RESULTADOS.md"
    Y comparo con la estimación de B0: de 42 a 47 h y unos 160 GB
    Pero B1 se cortó sin "resumen.json": sus cifras salen de "evidence/B1/B1/recursos.csv" y las de B1-b de "evidence/B1/B1-b/resumen.json" (en total, unas 81 h y unos 109 GB)

  # B1-b · Registro previo: prereg/B1-b-build-completo-con-48gb.md · Evidencia: evidence/B1/B1-b/
  # B1 se cortó el 28-nov: WSL llegó a su tope de 30,8 GB y dejó de responder (142 401 .olean y 0 errores en la última lectura del registro previo; 160 830 en la última muestra de recursos.csv).
  # Recibo: evidence/B1/B1-b/B1-b.run.json (exit 0, 38 717 s). H1 a H5 PASS en resumen.json; H5b (memoria.txt no existe) PASS.
  @CA-B1b.1 @B1-b @cumple
  Escenario: El build retomado con 48 GB termina sin errores
    Dado los .olean que B1 alcanzó a escribir
    Y WSL con 48 GB de memoria y LEAN_NUM_THREADS en 6
    Cuando corro "lake build" otra vez
    Entonces termina con código de salida 0 y sin líneas "error:"
    Y hay 175 187 .olean del proyecto
    Pero compilar no es demostrar: si usa «créeme» escondidos lo deciden TC017 a TC021

  @CA-B1b.2 @B1-b @cumple
  Escenario: La memoria alcanza al final del build
    Cuando se compilan los módulos que importan casi todo el árbol
    Entonces la memoria disponible nunca baja de 2 GB
    Y "oom_kill" no cambia
    Pero si baja, queda anotado en "memoria.txt" y no se corta nada (no bajó: el mínimo fue 36,2 GB y "memoria.txt" no existe)

  # B1-c · Registro previo: prereg/B1-c-build-con-40gb-y-9-hilos.md · Evidencia: evidence/B1/B1-c/
  # B1-b iba en 164 376 .olean y 0 errores, a 8 por minuto, y dejaba a Windows con 4,3 GB libres (el ssh cortaba conexiones).
  # Al final no se reinició WSL a tiempo: B1-b terminó sola, y B1-c se lanzó el 29-nov, después, sobre el árbol ya compilado.
  # Queda como confirmación. H6 (ritmo) y H7 (Windows con 8 GB libres mientras compila) no aplican: no quedaba nada que compilar.
  @CA-B1c.1 @B1-c @pendiente
  Escenario: El build termina con 40 GB y 9 hilos sin ahogar a Windows
    Dado WSL con 40 GB que devuelve su caché a Windows
    Cuando corro "lake build" con LEAN_NUM_THREADS en 9
    Entonces termina con código de salida 0, sin líneas "error:" y con 175 187 .olean
    Y va más rápido que los 8 módulos por minuto de B1-b
    Y Windows no baja de 8 GB libres
    Pero las dos últimas líneas (H6 y H7) no aplican, porque no quedaba nada que compilar; su evidencia todavía no está en el repo
