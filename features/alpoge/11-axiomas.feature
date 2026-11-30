# language: es
# Registro previo: prereg/TC017-alpoge-axiomas.md (commit ef41bfd); repetición de la Mac mini: prereg/TC017-b-macmini-nombres-de-archivo.md (commit 9e255c2)
# Repeticiones en war: prereg/TC017-b-war-axiomas-entorno-lineal.md (commit ce4e6b5) y prereg/TC017-c-war-nombres-de-modulo.md (commit 8866638)
# Scripts: experiments/TC017/ (correr.sh, correr_b.sh y correr_c.sh en war; correr_macmini.sh y correr_macmini_b.sh en la Mac mini)
# Resultados: experiments/TC017/RESULTADOS.md
# Evidencia: evidence/TC017-c/ (war; cuenta esta), evidence/TC017/ y evidence/TC017-b/ (war, A2 parado en las dos), evidence/TC017-macmini-b/ (Mac mini). Plan: docs/PLAN-fase-build.md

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

  @CA-ALP11.1 @TC017 @cumple
  Escenario: "#print axioms" de los 5 teoremas da los tres axiomas
    Cuando corro "#print axioms" de los 5 teoremas de Main
    Entonces cada uno depende exactamente de propext, Classical.choice y Quot.sound (se predijo con 0,85)
    Y cualquier otro axioma es un hallazgo sobre la prueba
    # Observado (evidence/TC017-c/a1_print_axioms.tsv): los 5, [propext, Classical.choice, Quot.sound]. Lo mismo en TC017 y TC017-b.
    Pero "#print axioms" no dice si el kernel revisó bien la prueba

  @CA-ALP11.2 @TC017 @cumple
  Escenario: Lo recalculado coincide con "#print axioms"
    Cuando recalculo los axiomas de los 5 teoremas recorriendo sus cuerpos
    Entonces son los mismos que da "#print axioms" (0,9)
    # Observado (evidence/TC017-c/a2.json): recalculado = collectAxioms = #print axioms en los 5. Cierre de cada uno:
    # de 1 478 211 a 1 478 224 constantes.

  @CA-ALP11.3 @TC017 @cumple
  Escenario: Nada del proyecto declara un axioma ni depende de uno no permitido
    Cuando recorro todo el entorno de Main
    Entonces no hay ninguna constante "axiom" en un módulo del proyecto (0,95)
    Y ninguna constante del proyecto depende de un axioma no permitido (0,85)
    Y los axiomas de fuera del proyecto son los mismos que en el entorno de "import Statements" (0,85)
    # Observado (evidence/TC017-c/a2.json): 15 axiomas en el entorno, todos de Init y los mismos 15 que en "import Statements";
    # 0 del proyecto. Con dependientes y no permitidos solo lcProof (260: 198 del núcleo, 62 de bibliotecas) y
    # Lean.trustCompiler (4, del núcleo): 0 del proyecto. sorryAx, Lean.ofReduceBool y Lean.ofReduceNat: 0 dependientes.
    # Ningún axioma con el patrón ".native_decide.ax_". Las 1 905 921 constantes del proyecto usan solo subconjuntos de los tres.
    Pero en Lean mismo hay constantes que dependen de lcProof y Lean.trustCompiler: eso ya se vio antes de registrar

  @CA-ALP11.4 @TC017 @cumple
  Escenario: Las listas que guarda cada .olean no esconden un axioma no permitido
    Cuando comparo la lista guardada de cada constante importada con lo recalculado
    Entonces las que difieren son todas listas a las que les faltan axiomas permitidos (0,8)
    Y ninguna difiere en un axioma no permitido
    # Observado: 2 602 348 listas comparadas, 2 207 distintas, las 2 207 porque a la guardada le faltan axiomas permitidos;
    # 0 con un axioma que no se recalcula y 0 distintas en uno no permitido. Las 200 primeras son de Init (165) y Std (35).

  @CA-ALP11.5 @TC017 @cumple
  Escenario: Las declaraciones que crea cpt_copy_thms se cuentan y usan los tres axiomas
    Dado que CutMainCpt.lean declara a mano 24 teoremas que terminan en "Cpt" y en su última línea llama a "cpt_copy_thms"
    Cuando cuento las constantes de CutMainCpt que terminan en "Cpt"
    Entonces son 24 más las N de la línea "copied N declarations" del log de B1 (0,7)
    Y todas usan solo los tres axiomas (0,9)
    Y alguna está en el cierre de los 5 teoremas (0,85)
    # Observado: 45 = 24 + 21 ("copied 21 declarations" en el log de B1-b). Las 82 constantes del módulo: 82 con propext,
    # 75 con Classical.choice y Quot.sound, ninguna con otro. 29 de las 45 están en el cierre de los 5 teoremas.

  @CA-ALP11.6 @TC017 @macmini @falla
  Escenario: La caché de Mathlib y el build propio dan los mismos axiomas recalculados
    Dado la copia de TC018 (caché) y la de TC022a (fuente), con "import Statements"
    Cuando recalculo los axiomas de cada constante en las dos
    Entonces coinciden en todas las constantes comunes, también en las 4 declaraciones de TC022a con otra prueba (0,9)
    # Observado (evidence/TC017-macmini-b/TC017-macmini.json): FALLA por la regla. De 771 134 constantes comunes, una tiene
    # otros axiomas: el lema auxiliar privado "MonomialOrder.sPolynomial_decomposition._simp_1_2" (caché con Classical.choice,
    # fuente sin él). Es otro lema con el mismo nombre: la numeración de los auxiliares cambia entre builds. Las 4 declaraciones
    # públicas tienen los tres axiomas en las dos, y los 15 axiomas del entorno son los mismos.
    Pero comparar por nombre los lemas auxiliares privados de dos builds no dice si son el mismo lema

  @CA-ALP11.7 @TC017 @falla
  Escenario: El guardián de TC011 sobre Main, MainTheorems y CutMainCpt
    Cuando paso "guardian.py" sin cambios por esos tres archivos
    Entonces GA solo marca "GUARDIAN_RHTIPO riemannHypothesis", que aquí es lo esperado, y GB pasa en los tres (0,75)
    Y "guardian.py" sale con 2 porque su control de línea base exige que no haya marcas, como se predijo
    # Observado (igual en TC017, TC017-b y TC017-c): FALLA. Main.lean, como se predijo. MainTheorems.lean: GA marca también
    # "rhOfAll", otra declaración de tipo RiemannHypothesis, que no se previó; GB PASS. CutMainCpt.lean: la copia del guardián
    # NO compila (línea 862, "Application type mismatch" en norm_nonneg) y por ese error 4 declaraciones …Cpt salen con
    # sorryAx; GB no corre. B1-b compiló ese archivo sin errores: guardian.py elabora con "lake env lean", que no aplica las
    # leanOptions del lakefile de Alpöge (maxSynthPendingDepth = 3, entre otras). Ver CA-ALP11.7b.
    Pero el sorryAx es del guardián que elabora sin las opciones del proyecto, no de la prueba compilada: en el .olean de B1-b
    las 82 constantes de CutMainCpt usan solo los tres axiomas (CA-ALP11.5)

  @CA-ALP11.7b @TC017-c @cumple
  Escenario: El mismo guardián, con las opciones del lakefile de Alpöge
    Dado guardian_b.py, igual a guardian.py pero que le pasa a lean las leanOptions y moreLeanArgs del lakefile
    Cuando lo paso por Main.lean, MainTheorems.lean y CutMainCpt.lean
    Entonces CutMainCpt.lean compila sin errores, con sus 82 declaraciones con solo axiomas permitidos, y GB pasa (0,9)
    Y en Main.lean y MainTheorems.lean solo marca las declaraciones de tipo RiemannHypothesis (0,9)
    # Observado: evidence/TC017-c/a3b_guardian.json (ver experiments/TC017/RESULTADOS.md).
    Pero esto se registró después de ver el error sin opciones y un diagnóstico sin recibo con ellas

  @CA-ALP11.8 @TC017 @macmini @cumple
  Escenario: Los controles de la herramienta responden
    Dado un módulo de juguete con "axiom trampa : False", "@[instance] axiom trampaInst : Fact False" y un run_cmd que agrega "trampaTC : False" sin el kernel
    Cuando corro "axiomas-entorno" sobre él
    Entonces ve "trampa" y "trampaInst" como axiomas del proyecto, y "usaTransitivo" depende de "trampa"
    Y "trampaTC" sale sin axiomas: eso no lo ve esta herramienta, lo ve el kernel
    # Observado (evidence/TC017-macmini-b/control.json): K1 y K2 responden. "trampa" con 2 dependientes y "trampaInst" con 0,
    # origen proyecto; "usaTransitivo" da ["trampa"] recalculado y por collectAxioms; "trampaTC" da [] en los dos.

  @CA-ALP11.8b @TC017 @cumple
  Escenario: En Main no hay referencias a constantes que no existan
    Cuando corro "axiomas-entorno" sobre Main en war
    Entonces cada constante que se nombra en un cuerpo existe en el entorno (K3)
    # Observado (TC017-c): 0 referencias a constantes ausentes en las 236 322 623 aristas. En la Mac mini, sobre
    # "import Statements", también 0 en caché y en fuente.

  @CA-ALP11.9 @TC017 @medición
  Escenario: Se mide el tamaño del entorno y del cierre
    Cuando termina "axiomas-entorno" sobre Main
    Entonces publico las constantes por origen, el tamaño del cierre de los 5 teoremas, el tiempo y la RAM
    # Observado (TC017-c): 186 200 módulos y 2 701 132 constantes (1 905 921 del proyecto, 588 557 de bibliotecas y 206 654
    # del núcleo), 236 322 623 aristas. Cierre de los 5 teoremas juntos: 1 478 243 (1 265 279 del proyecto). A2 tardó
    # 1 h 28 min (importar, 314 s), con 34,4 GB de RSS máximo, casi todo páginas de los .olean.
    Pero no la comparo como verdadera o falsa con «1 484 729 declaraciones revisadas por nanoda», que no tiene recibo
