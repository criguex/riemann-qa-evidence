# language: es
# Registro previo: prereg/B0-piloto-build-alpoge-war.md
# Evidencia: evidence/B0/

@HU-B0 @alpoge @war
Característica: Medir cuánto cuesta compilar la prueba de Alpöge antes de compilarla entera
  Como revisor de la prueba de Alpöge
  Quiero medir en war el ritmo, la RAM y el disco de un build corto
  Para estimar el build completo con datos, no de memoria, y decidir antes de gastar horas

  Antecedentes:
    Dado el árbol de Alpöge con SHA-256 "9631b4f0…49c7fc", en una copia aparte
    Y la versión de Lean "v4.33.1" y Mathlib en el commit "0df444a"
    Y la máquina war con WSL2, 12 hilos y 30 GB de RAM

  @CA-B0.1 @cumple
  Escenario: La caché oficial de Mathlib se descarga
    Cuando corro "lake exe cache get"
    Entonces termina con código de salida 0
    Y el registro queda en "evidence/B0/cache.tsv.gz"
    # Medido: exit 0 en 290 s, 8 690 archivos de la caché

  @CA-B0.2 @cumple
  Escenario: El enunciado compila solo con Mathlib
    Cuando corro "lake build Statements"
    Entonces termina con código de salida 0
    Y el registro queda en "evidence/B0/statements.tsv.gz"
    # Medido: exit 0 en 9 s

  @CA-B0.3 @cumple
  Escenario: Treinta minutos de build sin errores ni falta de memoria
    Cuando corro "lake build" y lo corto a los 30 minutos
    Entonces el corte es por tiempo y no por un error
    Y no aparece ninguna línea "error:" en el registro
    Y "dmesg" no muestra ningún proceso muerto por falta de memoria
    Pero esto no dice nada sobre si la prueba es correcta
    # Medido: exit 124 (corte por tiempo), 0 líneas "error:" en 35 263, oom_kill sin cambio; video en evidence/B0/video/b0-build.mp4

  @CA-B0.4 @medición
  Escenario: Se mide el ritmo para estimar el build completo
    Dado el registro del build con la hora de cada línea
    Cuando cuento los módulos terminados por minuto en los últimos 20 minutos
    Entonces publico el ritmo, el total de módulos, la RAM máxima y el disco usado en "evidence/B0/resumen.json"
    Y publico la estimación del tiempo restante con su supuesto
    Y le pregunto a Cristian antes de lanzar el build completo
    # Medido: 2 014 módulos en ~28 min, 62 a 68 por minuto, RAM máxima 10,2 GB de 30
    # El total de lake ("[k/N]") crece al descubrir módulos: el total real son los 175 187 de TC014
    # Estimación: 42 a 47 h. El límite es el disco (ver experiments/B0/RESULTADOS.md)
