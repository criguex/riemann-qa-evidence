# language: es
# Registro previo: prereg/TC017-alpoge-axiomas.md (commit ef41bfd)
# Scripts: experiments/TC017/ (correr.sh en war, correr_macmini.sh en la Mac mini)
# Evidencia: todavía no hay; depende de B1. Plan: docs/PLAN-fase-build.md

@HU-ALP-11 @alpoge @war @macmini
Característica: La prueba de Alpöge usa solo los tres axiomas estándar, y nada del proyecto depende de otro
  Como revisor de la prueba de Alpöge
  Quiero los axiomas de los 5 teoremas de Main y de cada constante del entorno, recalculados desde los cuerpos
  Para no depender de la lista que guarda cada .olean, que es lo que lee "#print axioms"

  Antecedentes:
    Dado el build completo de B1 en war: Lean "v4.33.1", Mathlib "0df444a" de la caché y los 175 187 módulos compilados desde la fuente
    Y que B1 terminó con H1 y H2 en PASS
    Y la herramienta "axiomas-entorno", que importa Main y recalcula los axiomas de cada constante sin usar "exportedAxiomsExt"
    Y que los axiomas permitidos son propext, Classical.choice y Quot.sound

  @CA-ALP11.1 @TC017 @pendiente
  Escenario: "#print axioms" de los 5 teoremas da los tres axiomas
    Cuando corro "#print axioms" de los 5 teoremas de Main
    Entonces cada uno depende exactamente de propext, Classical.choice y Quot.sound (se predijo con 0,85)
    Y cualquier otro axioma es un hallazgo sobre la prueba
    Pero "#print axioms" no dice si el kernel revisó bien la prueba

  @CA-ALP11.2 @TC017 @pendiente
  Escenario: Lo recalculado coincide con "#print axioms"
    Cuando recalculo los axiomas de los 5 teoremas recorriendo sus cuerpos
    Entonces son los mismos que da "#print axioms" (0,9)

  @CA-ALP11.3 @TC017 @pendiente
  Escenario: Nada del proyecto declara un axioma ni depende de uno no permitido
    Cuando recorro todo el entorno de Main
    Entonces no hay ninguna constante "axiom" en un módulo del proyecto (0,95)
    Y ninguna constante del proyecto depende de un axioma no permitido (0,85)
    Y los axiomas de fuera del proyecto son los mismos que en el entorno de "import Statements" (0,85)
    Pero en Lean mismo hay constantes que dependen de lcProof y Lean.trustCompiler: eso ya se vio antes de registrar

  @CA-ALP11.4 @TC017 @pendiente
  Escenario: Las listas que guarda cada .olean no esconden un axioma no permitido
    Cuando comparo la lista guardada de cada constante importada con lo recalculado
    Entonces las que difieren son todas listas a las que les faltan axiomas permitidos (0,8)
    Y ninguna difiere en un axioma no permitido

  @CA-ALP11.5 @TC017 @pendiente
  Escenario: Las declaraciones que crea cpt_copy_thms se cuentan y usan los tres axiomas
    Dado que CutMainCpt.lean declara a mano 24 teoremas que terminan en "Cpt" y en su última línea llama a "cpt_copy_thms"
    Cuando cuento las constantes de CutMainCpt que terminan en "Cpt"
    Entonces son 24 más las N de la línea "copied N declarations" del log de B1 (0,7)
    Y todas usan solo los tres axiomas (0,9)
    Y alguna está en el cierre de los 5 teoremas (0,85)

  @CA-ALP11.6 @TC017 @macmini @pendiente
  Escenario: La caché de Mathlib y el build propio dan los mismos axiomas recalculados
    Dado la copia de TC018 (caché) y la de TC022a (fuente), con "import Statements"
    Cuando recalculo los axiomas de cada constante en las dos
    Entonces coinciden en todas las constantes comunes, también en las 4 declaraciones de TC022a con otra prueba (0,9)

  @CA-ALP11.7 @TC017 @pendiente
  Escenario: El guardián de TC011 sobre Main, MainTheorems y CutMainCpt
    Cuando paso "guardian.py" sin cambios por esos tres archivos
    Entonces GA solo marca "GUARDIAN_RHTIPO riemannHypothesis", que aquí es lo esperado, y GB pasa en los tres (0,75)
    Y "guardian.py" sale con 2 porque su control de línea base exige que no haya marcas, como se predijo

  @CA-ALP11.8 @TC017 @pendiente
  Escenario: Los controles de la herramienta responden
    Dado un módulo de juguete con "axiom trampa : False", "@[instance] axiom trampaInst : Fact False" y un run_cmd que agrega "trampaTC : False" sin el kernel
    Cuando corro "axiomas-entorno" sobre él
    Entonces ve "trampa" y "trampaInst" como axiomas del proyecto, y "usaTransitivo" depende de "trampa"
    Y "trampaTC" sale sin axiomas: eso no lo ve esta herramienta, lo ve el kernel
    Y en Main no hay referencias a constantes que no existan

  @CA-ALP11.9 @TC017 @pendiente
  Escenario: Se mide el tamaño del entorno y del cierre
    Cuando termina "axiomas-entorno" sobre Main
    Entonces publico las constantes por origen, el tamaño del cierre de los 5 teoremas, el tiempo y la RAM
    Pero no la comparo como verdadera o falsa con «1 484 729 declaraciones revisadas por nanoda», que no tiene recibo
