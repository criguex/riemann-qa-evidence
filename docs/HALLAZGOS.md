English: [HALLAZGOS.en.md](HALLAZGOS.en.md)

# Hallazgos y qué significan

Documento vivo: cada vez que una prueba entrega algo nuevo, se agrega aquí qué encontramos, qué implica y qué **no** implica, en lenguaje claro y con la ruta de la evidencia.
Las cifras salen de los `RESULTADOS.md` y de `FINDINGS.md`. Lo escribe una IA (Claude Code, Opus 5.5) a pedido de Cristian Guerra: **no es una revisión independiente**.

Última actualización: 2026-12-03.

## Dónde vamos con la prueba de Alpöge

| Pregunta | Estado | Evidencia |
|---|---|---|
| ¿El enunciado es la hipótesis de Riemann de verdad? | **Sí, comprobado** | TC018 y TC023 |
| ¿Compila entera? | **Sí, B1-b**: los 175 187 módulos, exit 0 y 0 líneas `error:` (B1 se cortó por memoria y B1-b lo terminó) | `experiments/B1/RESULTADOS.md` y `evidence/B1/B1-b/` |
| ¿Usa «créeme» escondidos? | **No, en los axiomas (TC017-c)**: los 5 teoremas de `Main` usan solo `propext`, `Classical.choice` y `Quot.sound`, por `#print axioms` y recalculado desde las pruebas; ninguna de las 1 905 921 constantes del proyecto declara un axioma ni depende de otro; nada depende de `sorryAx` ni de `native_decide`. Falta ver si una trampa en el fondo se vería (TC020) | `experiments/TC017/RESULTADOS.md` y `evidence/TC017-c/` |
| ¿Otro kernel la acepta? | **Sí, con-leche (TC021-c2):** acepta los 5 teoremas de `Main`, 1 468 414 declaraciones, leyendo los `.olean` sin pasar por el export (hallazgos 15 y 16). Con nanoda, lean4lean y `leanchecker`, sin veredicto: el export de `Main` no cabe en war, `lean4export` se atasca a los 23 GB (TC021, hallazgo 13) | `experiments/TC021-c/RESULTADOS-c2.md`, `evidence/TC021-c2/`, `experiments/TC021/RESULTADOS.md` |
| ¿Demuestra exactamente el enunciado? | **Sí, con-leche (TC021-c3):** `--compare` comprueba que los 5 teoremas de `Main` tienen el mismo tipo que los del desafío («5 axioms justified by the solution Main») y rechaza el mutante M1 (hallazgo 17). Comparator, sin veredicto: no cupo en la memoria de war (TC019-b2, hallazgo 12) | `experiments/TC021-c/RESULTADOS-c3.md`, `evidence/TC021-c3/`, `experiments/TC019/RESULTADOS.md` |
| ¿Una trampa en el fondo se vería? | **Depende del guardián** (TC020, 21 de 21 como se predijo): `#print axioms` del teorema final no ve ninguna de las 3 trampas; el recorrido de todo el entorno ve los axiomas sembrados; `leanchecker` ve la que se saltó el kernel. Juntos, las 3 (hallazgo 14) | `experiments/TC020/RESULTADOS.md` |

Hasta ahora **nada contradice** la nota del autor. Compilar no es demostrar, y los axiomas no dicen si el kernel revisó bien. TC019 y TC021 no pudieron decidirlo en war por memoria (hallazgos 12 y 13); con-leche, que no necesita el export, aceptó los 5 teoremas (hallazgo 16) y confirmó que demuestran exactamente los enunciados del desafío (hallazgo 17). TC020 mostró qué guardianes ven una trampa en el fondo (hallazgo 14).

**Lo que ya hizo la comunidad (20 a 24-nov).** Antes que nosotros, las comunidades de Lean y Mathlib verificaron la prueba con muchos más recursos: con-leche aceptó el export del MIT en 3 min 24 s (64 núcleos, 45 GB) y con `--compare` justificó los 5 teoremas en 3 min 35 s (Szymon Teżewski, 20-nov); el 22-nov, con-leche leyendo los `.olean` sin export aceptó 1 468 418 declaraciones; y aceptaron también el kernel de Lean, comparator, nanoda, lean4lean, con-ron, con-agua y otros revisores. El 21-nov publicaron una [declaración conjunta](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) que certifica el enunciado y la prueba; el resumen está en [math.mit.edu/~drew/grh](https://math.mit.edu/~drew/grh/) y la discusión, en el [Zulip de Lean](https://leanprover.zulipchat.com/#narrow/channel/658556-Riemann-Hypothesis/topic/Discussion.3A.20Alp.C3.B6ge.20Proves.20the.20Riemann.20Hypothesis/near/642355040). Nuestros resultados los repiten en una máquina modesta, desde nuestra build, y coinciden: no son un veredicto nuevo.

---

## 1. `#print axioms` no revisa las pruebas: lee una lista guardada (25 y 26-nov)

- **Qué encontramos:** el comando con el que todos comprueban que una prueba no tiene «créeme» (axiomas extra) no recorre la prueba. Lee la lista que Lean guardó al compilar. Hay 417 listas incompletas solo en Lean y 1 594 en Mathlib; a todas les faltan solo axiomas permitidos.
- **Qué implica:** decir «`#print axioms` da los 3 axiomas estándar» no basta para afirmar «sin suposiciones», como hace la nota (A7). Por eso TC017 recalcula todo desde las pruebas con una herramienta propia, `axiomas-entorno`.
- **Qué NO implica:** que haya algo malo. Las listas incompletas solo omiten axiomas legítimos. Cambia el **método**, no el veredicto.
- **Evidencia:** `prereg/TC017-alpoge-axiomas.md` (ya visto antes de registrar) y `experiments/TC017/RESULTADOS.md` (TC017-macmini-b).

## 2. Comparator atrapa las 8 trampas, incluidas dos que se nos habían escapado (26-nov)

- **Qué encontramos:** contra 8 soluciones tramposas (axioma falso, `sorry`, `native_decide`, enunciado debilitado con el mismo nombre, `notation "RiemannHypothesis" => True` y otras) y 1 solución buena de control, Comparator rechazó las 8 y aceptó la buena: 9 de 9 como se predijo.
- **Qué implica:** cuando B1 termine, pasar `Main` de Alpöge por Comparator (TC019-b) es una prueba fuerte. Si la acepta, lo demostrado es exactamente `Statements.lean`, sin las trampas conocidas.
- **El matiz:** uno de los kernels que usa, nanoda, **se cae** (`panicked … assertion failed`) en vez de rechazar con un mensaje. Comparator cuenta la caída como rechazo, pero una caída no es un veredicto limpio.
- **Evidencia:** `experiments/TC019/RESULTADOS.md` (TC019-a) y el video `evidence/TC019-a/video/`.

## 3. `native_decide` cambió de nombre en Lean 4.33.1 (26-nov)

- **Qué encontramos:** el atajo que confía en el compilador ya no aparece como `Lean.ofReduceBool`, sino como un axioma nuevo por cada uso: `<teorema>._native.native_decide.ax_1_1`.
- **Qué implica:** un guardián que busque el nombre clásico no lo vería. TC017 tiene que buscar ese patrón, y la búsqueda de texto de TC015 (que buscaba la palabra `native_decide` y dio 0) sigue valiendo para el texto.
- **Evidencia:** FINDINGS (TC019-a) y `experiments/TC019/RESULTADOS.md`.

## 4. La caché de Mathlib es igual en lo público, pero no byte a byte (25 y 26-nov)

- **Qué encontramos:**
  - Los 8 691 `.olean` públicos son idénticos a un build propio.
  - Los axiomas coinciden en todas las constantes públicas.
  - Difieren 10 `.olean.private` y 11 `.ilean`. Son lemas auxiliares privados que cada build numera distinto, y por eso uno solo (`…sPolynomial_decomposition._simp_1_2`) tiene otra lista de axiomas.
- **Qué implica:** confiar en la caché no cambia ningún teorema público. Pero la caché **no se reproduce byte a byte** con un build propio (aunque nuestros builds sí coinciden entre ellos, hallazgo 7), así que no se puede verificar comparando hashes: hay que recalcular. Cristian decidió seguir con la caché para TC017, y está documentado.
- **Evidencia:** `experiments/TC022a/RESULTADOS.md`, `experiments/TC017/RESULTADOS.md` y FINDINGS («Decisiones de Cristian»).
- **Actualización (27-nov):** la diferencia no es de Mac contra Linux; ver el hallazgo 7.

## 5. Una cláusula del GRH de Alpöge sobra: demostrado en Lean (25-nov)

- **Qué encontramos:** quitar `(χ ≠ 1 ∨ s ≠ 1)` de `DirichletLNonvanishingRightOfHalf` da un enunciado **equivalente**. Lean demuestra que el «valor basura» `LFunction 1 1` de Mathlib nunca es 0 (para N = 2 vale 0,204695).
- **Qué implica:** no es un error de Alpöge, solo una precaución de más. Responde en parte la pregunta 3 que le haríamos al autor.
- **Evidencia:** `experiments/TC018-m3/RESULTADOS.md`.

## 6. Compilar sin errores todavía no es demostrar (B0 y B1)

- **Qué encontramos:** 2 014 módulos en el piloto y más del 80 % del build completo, sin una sola línea de error.
- **Qué implica:** todo es consistente con la nota hasta ahora.
- **Actualización (29-nov):** el build completo terminó en B1-b, sin errores; ver el hallazgo 10.
- **Qué NO implica:** que la prueba esté bien. En este mismo repo, `sorry` y teoremas de tipo `False` compilaron con exit 0 (FINDINGS). Lo que decide son TC017, TC019, TC020 y TC021.

## 7. La caché de Mathlib no se explica por la plataforma: Linux da lo mismo que la Mac (TC022a-L, 27-nov)

- **Qué encontramos:** elaboramos en Linux x86_64 (guerra, la máquina Windows con WSL) los 11 módulos de Mathlib en los que la caché oficial y nuestra Mac mini no coinciden. Los 11 salen **byte a byte iguales a la Mac mini** y distintos de la caché, 2 de 2 veces. Habíamos predicho lo contrario (que saldrían iguales a la caché, con 0,55). Además, Lake ve en Linux exactamente las mismas entradas que se registraron al armar la caché (el `depHash` de su traza coincide en los 12 módulos).
- **Qué implica:** el CI de Mathlib compila en Linux, así que la explicación obvia («Mac y Linux numeran distinto los lemas auxiliares») queda descartada. Dos máquinas distintas, con sistemas y procesadores distintos, dan el mismo resultado; la caché es la que se aparta. Lo que la produjo está en cómo se armó la caché y fuera de lo que Lake anota (por ejemplo, un `lean` compilado distinto con la misma versión, opciones o variables que no entran en la traza, o artefactos subidos desde otra corrida). Para nosotros sigue igual lo práctico: lo privado de la caché no se puede verificar comparando hashes con un build propio; hay que recalcular (como hace TC017) o compilar desde la fuente.
- **Qué NO implica:** que la caché esté mal. Los tipos públicos son los mismos y no se corrió el kernel: son pruebas distintas de los mismos enunciados. Tampoco sabemos todavía qué hace distinto el CI; eso pediría mirar cómo construye y sube la caché. Nada de esto toca la prueba de Alpöge.
- **Evidencia:** `experiments/TC022a-L/RESULTADOS.md`, `evidence/TC022a-L/` (tabla en `tabla.tsv`) y el video `evidence/TC022a-L/video/TC022a-L.mp4`.

## 10. La prueba de Alpöge compila entera, sin un solo error (B1 y B1-b, 29-nov)

- **Qué encontramos:**
  - En war, `lake build` compiló los **175 187 módulos** de la prueba con Lean 4.33.1 y la caché oficial de Mathlib.
  - Terminó con **exit 0 y 0 líneas `error:`**, y quedó un `.olean` por cada `.lean`. H1 a H5 PASS, y la memoria nunca bajó de 36 GB disponibles (H5b).
  - Hicieron falta dos corridas:
    - **B1** se cortó el 28-nov en 160 830 módulos, sin errores, cuando WSL llegó a su tope de 30,8 GB y dejó de responder.
    - **B1-b**, con 48 GB y 6 hilos, retomó desde ahí y terminó el 29-nov en 10,75 h.
  - Ningún módulo se compiló dos veces. En total fueron unas 81 h, frente a las 42 a 47 de B0, y unos 109 GB de disco, frente a los ~160 estimados.
  - Los últimos módulos (`Main` y los teoremas principales de `Supplements.Kernels`) tardan unos 30 min cada uno, uno tras otro.
- **Qué implica:**
  - Se cumple la parte mecánica de lo que dice la nota: Lean 4.33.1 acepta cada módulo tal como está escrito.
  - Ya hay un árbol compilado entero en war, que era lo que faltaba para TC017 (axiomas), TC019-b (Comparator contra `Main`), TC020 (trampas en el fondo) y TC021 (kernels independientes).
  - Nada de lo medido contradice la nota.
- **Qué NO implica:**
  - **Que la prueba esté bien. Compilar no es demostrar:** en este repo, `sorry` y teoremas de tipo `False` compilaron con exit 0 (hallazgo 6).
  - **Que no use «créeme» escondidos:** axiomas extra, `sorry` o `native_decide`, que además cambió de nombre en 4.33.1 (hallazgo 3). Eso lo deciden TC017 a TC021. **Actualización (30-nov):** TC017 ya lo midió en los axiomas; ver el hallazgo 11.
  - **Nada sobre la caché de Mathlib** (TC022), ni sobre otra máquina.
  - Que la memoria haya sido la causa del corte de B1: es lo más probable, pero no está comprobado.
  - Lo corrió una IA: no es una reproducción independiente.
- **Evidencia:**
  - `experiments/B1/RESULTADOS.md`.
  - `evidence/B1/B1-b/` (recibo `B1-b.run.json` y `resumen.json`).
  - `evidence/B1/B1/`: lo que dejó B1 hasta el corte, sin recibo; sus tres logs grandes van comprimidos con gzip.
  - B1-c, lanzada después de que B1-b terminara, solo repasa el árbol y queda como confirmación; su evidencia todavía no está en el repo.

## 11. La prueba de Alpöge usa solo los tres axiomas estándar, recalculado desde las pruebas (TC017, 29 y 30-nov)

- **Qué encontramos:**
  - `#print axioms` de los 5 teoremas de `Main` da `[propext, Classical.choice, Quot.sound]`.
  - Recalculando desde las pruebas, sin la lista que guarda cada `.olean` (la lección del hallazgo 1), da lo mismo. El entorno de `Main` tiene 2 701 132 constantes, 1 905 921 del proyecto. Hay 15 axiomas, todos de Lean y los mismos que ya trae `import Statements`. El proyecto no declara ninguno.
  - **Ninguna constante del proyecto depende de un axioma fuera de los tres.** Tampoco las 45 `…Cpt` de `CutMainCpt`, que incluyen las 21 que un metaprograma crea sin texto. Nada en todo el entorno depende de `sorryAx`, `Lean.ofReduceBool` o `Lean.ofReduceNat`, y no hay ningún axioma `….native_decide.ax_…` (el nombre nuevo del hallazgo 3).
  - Las listas guardadas que no coinciden con lo recalculado son 2 207 de 2 602 348. A todas les faltan axiomas permitidos, como en el hallazgo 1, y ninguna esconde uno no permitido.
  - Los axiomas recalculados de las 771 134 constantes de `import Statements` salen iguales en war (dentro de `Main`) y en la Mac mini (TC017-macmini-b): 0 diferencias.
  - Lo que se vio raro, y su causa: el guardián de TC011 vuelve a elaborar `CutMainCpt.lean` con `lake env lean` y da un error y `sorryAx` en 4 declaraciones de **su copia**. `lake build` aplica las opciones del lakefile de Alpöge (entre ellas `maxSynthPendingDepth = 3`) y `lake env lean` no. Con esas opciones, la copia compila sin errores y solo con los tres axiomas (TC017-c, paso A3-b). El `.olean` que compiló B1-b nunca tuvo ese `sorryAx`.
- **Qué implica:**
  - La afirmación «sin suposiciones» de la nota (A7) queda medida y coincide. «Terminada» (A12) también: compila entera (B1-b) y sin huecos que Lean registre.
  - Para quien audite con guardianes: volver a elaborar un archivo fuera de `lake build` puede mostrar un `sorryAx` que la prueba no tiene. Hay que usar las opciones del proyecto, o leer el `.olean` compilado (como hace `axiomas-entorno`).
- **Qué NO implica:**
  - Que la prueba sea correcta. Los axiomas dicen de qué depende, no si el kernel la revisó bien; eso es TC021, con kernels independientes.
  - Que una trampa escondida en el fondo se hubiera visto. Eso lo prueba TC020.
  - Que demuestre exactamente el enunciado de `Statements.lean`; eso es TC019-b.
  - Nada sobre la caché de Mathlib más allá de lo medido en TC022a: se usó la caché, como decidió Cristian.
  - Lo corrió una IA: no es una reproducción independiente.
- **Cómo se llegó, y lo que costó:** hicieron falta tres corridas. La herramienta propia tenía dos cuellos de botella que en la Mac mini no se notaban y en `Main` la hacían tardar semanas (FINDINGS F22 y F23). Se arreglaron con copias de una línea cada una, con registro previo propio y el mismo resultado que la original en cinco entornos de prueba. Además, bajar la lectura anticipada del disco de WSL de 8 MB a 128 KB hizo que importar `Main` pasara de 59 a 7,5 min.
- **Evidencia:**
  - `experiments/TC017/RESULTADOS.md`.
  - `evidence/TC017-c/`: el recibo, `a2.json` y el volcado de los axiomas de cada constante, `a2_volcado.tsv.gz`.
  - `evidence/TC017/` y `evidence/TC017-b/`: las dos corridas con A2 parado, cada una con su `LEEME.md`.

## 12. Comparator no puede revisar `Main` en war: el export no cabe en memoria (TC019-b y TC019-b2, 30-nov)

- **Qué encontramos:**
  - Comparator (la herramienta de Lean FRO que comprueba que una prueba demuestra exactamente un enunciado) exporta el cierre de los teoremas y **lo guarda entero como texto en memoria**.
  - Con `Main`, lean4export escribió **23,04 GB** en unas 2 h sin terminar. Comparator ocupaba 55 GB para guardarlos y llenó los 64 GB de swap de WSL. Ahí quedó sin avanzar y lo paré a las 3,1 h.
  - **Actualización (1-dic):** TC021 se atascó en el mismo byte sin Comparator: el atasco es de lean4export (hallazgo 13). La memoria de Comparator lo agravó, pero no fue la única causa.
  - El registro previo estimaba de 10 a 14 GB para el export completo: el cierre de los 5 teoremas de `Main` es mucho más grande.
  - El primer intento, TC019-b, no llegó a correr Comparator por un error de mi script (F25).
- **Qué implica:**
  - TC019-b sigue **sin veredicto**. No sabemos si `Main` demuestra exactamente `Statements.lean`; tampoco hay ningún indicio en contra.
  - Para revisarlo con Comparator hace falta una máquina con mucha más memoria, o una herramienta que no guarde el export entero en memoria.
  - TC021 hace el mismo export, pero a disco: va a dar el tamaño exacto. Sus revisores sí lo cargan en memoria, así que probablemente tampoco quepan en war.
- **Qué NO implica:** nada sobre la prueba. Comparator no llegó a comparar enunciados ni a correr un kernel: es un límite de memoria de la herramienta en esta máquina, no un rechazo.
- **Evidencia:** `experiments/TC019/RESULTADOS.md`, `evidence/TC019-b/LEEME.md` y `evidence/TC019-b2/LEEME.md`.

## 13. El export de `Main` no cabe en war: lean4export se atasca a los 23 GB (TC021, 1-dic)

- **Qué encontramos:**
  - Antes de revisar la prueba, los tres kernels pasaron el control chico: aceptan un teorema bien tipado y rechazan uno mutado (nanoda, lean4lean y el kernel de Lean).
  - Para revisar `Main` hay que exportar a un archivo todo lo que usan sus 5 teoremas. lean4export escribió 18 GB en media hora y se detuvo a los **23 040 806 912 bytes**, casi el mismo byte que en TC019-b2 (hallazgo 12).
  - La causa está en el código de lean4export. Guarda cada expresión ya exportada en una tabla que se duplica al llenarse al 75 %. En **402 653 184 expresiones** (0,75 × 2²⁹) tocó duplicarla, con 400 millones de entradas casi todas en swap: en 2 minutos, 0 bytes escritos y 662 282 lecturas de disco por fallos de página. Lo paré a las 3 h 16 min, con acuerdo de Cristian.
- **Qué implica:**
  - El cierre de los 5 teoremas tiene más de 402 millones de expresiones. Con 40 GB de RAM para WSL no se puede exportar en un tiempo razonable, y los revisores necesitarían todavía más memoria.
  - Para responder «¿otro kernel la acepta?» hace falta más memoria (subir la de WSL o una máquina más grande), o un lean4export que cree la tabla del tamaño final desde el principio.
  - El freno de TC021 solo miraba si el swap se llenaba. Un proceso puede quedarse quieto con swap libre (F27).
- **Qué NO implica:** nada sobre la prueba. Ningún kernel llegó a revisar `Main`: no es un rechazo.
- **Evidencia:** `experiments/TC021/RESULTADOS.md` y `evidence/TC021/LEEME.md`.

## 14. Una trampa en el fondo: `#print axioms` del teorema final no ve ninguna; hacen falta dos guardianes distintos (TC020, 1 y 2-dic)

- **Qué encontramos:**
  - En copias del árbol de Alpöge sembramos tres trampas en piezas hondas que `Main` importa: un `axiom trampa : False` (T1), un `@[instance] axiom trampaInst : Fact False` (T2) y una declaración `trampaTC : False := True.intro` agregada **sin pasar por el kernel** (T3).
  - `#print axioms` de los 5 teoremas de `Main` siguió dando solo `[propext, Classical.choice, Quot.sound]` en las tres: **no ve ninguna**, porque el teorema no las usa.
  - El recorrido de todo el entorno (`axiomas-entorno-c`, el de TC017-c) y el guardián del archivo **ven T1 y T2** (axiomas declarados por el proyecto), pero **no T3**, que no usa ningún axioma.
  - `leanchecker --fresh`, que vuelve a pasar el módulo por el kernel, **ve T3** («declaration type mismatch, 'trampaTC' has type True but it is expected to have type False») y acepta T1 y T2: declarar un axioma no es un error de tipos.
  - Los buscadores de texto ven T1, pero no T2 (con `@[instance]` delante); el nuestro ve T3 por un `addDecl` de más y el de tamnd no.
  - **21 de 21 como se predijo.** Ningún guardián solo atrapa las tres; `axiomas-entorno-c` y `leanchecker` juntos, sí. Los controles, bien en las tres: solo se recompilaron los módulos esperados y el original quedó intacto.
  - T3 tuvo que repetirse: la primera versión reemplazaba una línea de `BuildAid/D1.lean` que agrega `CompanionTheory` a una lista de exclusión de Lean, y sin ella un módulo pasó de 19 s a más de 16 h (F29). Con la línea conservada, ese módulo tardó 44 s.
- **Qué implica:** «`#print axioms` da los 3 axiomas estándar» no basta para decir que no hay «créeme» escondidos. Hacen falta dos revisiones distintas: mirar todo el entorno (lo hizo TC017-c sobre la prueba de Alpöge: ningún axioma del proyecto) y volver a pasar todo por el kernel (eso es TC021, que no cupo en war, y lo que otros equipos reportan haber hecho con máquinas grandes).
- **Qué NO implica:** nada sobre la prueba de Alpöge: las trampas son nuestras, en copias.
- **Evidencia:** `experiments/TC020/RESULTADOS.md` y `evidence/TC020-b-T1/`, `TC020-b-T2/`, `TC020-b-T3/`, `TC020-c-T3/`.

## 15. con-leche lee la build de Alpöge y atrapa la trampa sin kernel; revisar todo `Main` módulo por módulo tardaría 8 días (TC021-c, 3-dic)

- **Qué encontramos:**
  - [con-leche](https://github.com/leanprover/con-leche), un revisor externo del Lean FRO, **lee los `.olean` de Lean v4.33.1** de nuestra build de Alpöge: aceptó `Statements` (las 4 definiciones y todo Mathlib que usan, 750 226 declaraciones) en 2 min 28 s.
  - En el control chico acepta lo bueno y rechaza lo malo: la base y el mutante del export JSON, y dos módulos compilados con v4.33.1. Uno de ellos agrega `trampaTC : False := True.intro` **saltándose el kernel** (la trampa T3 del hallazgo 14): con-leche dice «invalid: type mismatch in theorem trampaTC», lo mismo que vio `leanchecker --fresh`.
  - Revisar todo el cierre de `Main` módulo por módulo (`--schedule`, cada módulo en su propio proceso) iba a 405 módulos en 26 min, y con-leche estimaba **8 días y 11 horas**: cada proceso vuelve a cargar todas las importaciones de su módulo.
  - La corrida murió a los 31 min: **C: de war se llenó**, el swap de WSL (un disco virtual en C:) dio errores de lectura y el kernel de WSL entró en pánico. Qué llenó el disco no se sabe; el vigía no miraba el disco (F31).
- **Qué implica:** con-leche puede revisar la prueba sin pasar por lean4export, que es lo que no cupo en TC019-b2 ni en TC021. La forma de hacerlo en war es un solo proceso con los 5 teoremas (`--constant`), no módulo por módulo: eso es TC021-c2. Y war necesita espacio en C: o menos swap antes de cualquier corrida que use swap.
- **Qué NO implica:** nada sobre la prueba de Alpöge: con-leche no llegó a revisar `Main`.
- **Evidencia:** `experiments/TC021-c/RESULTADOS.md` y `evidence/TC021-c/LEEME.md`.

## 16. Otro revisor acepta la prueba de Alpöge: con-leche revisa los 5 teoremas de `Main` (TC021-c2, 3-dic)

- **Qué encontramos:**
  - Con la opción `--constant`, con-leche revisó en **un solo proceso** los 5 teoremas de `Main` y todo lo que usan: **1 468 414 declaraciones, todas aceptadas** (código 0). Tardó 35 min 46 s, con 12 hilos y 23,7 GiB de memoria de pico.
  - En la misma corrida, los controles respondieron como antes: acepta lo bueno, rechaza el mutante y rechaza la declaración que se saltó el kernel.
  - La comparación del enunciado del desafío con `Main` (CMP) iba al 72 % cuando el freno de disco la paró: C: de war llegó a 8 GB libres por el swap de WSL, que crece en ese disco. El freno hizo su trabajo: esta vez WSL no entró en pánico.
- **Qué implica:** en war, la pregunta «¿otro kernel la acepta?» tiene por fin una respuesta: **sí, con-leche**. **No fuimos los primeros:** la comunidad ya la había respondido el 20-nov sobre el export del MIT y el 22-nov leyendo los `.olean` (1 468 418 declaraciones; ver «Lo que ya hizo la comunidad», arriba). Esto lo repite en 12 hilos y 40 GB, desde nuestra build B1-b, y coincide. Nuestra cuenta con `--constant` para los 5 teoremas (1 468 414) es 4 menos que la suya; no lo investigamos. Es un revisor escrito aparte del kernel de Lean, con su propio lector de los archivos compilados, que no necesita lean4export (lo que no cupo en TC019-b2 ni en TC021). Falta la otra mitad: que `Main` demuestre exactamente los enunciados de `Statements.lean`. Se repetirá con más espacio en C:.
- **Qué NO implica:**
  - Que la matemática de Alpöge esté bien: un revisor que acepta dice que la prueba escrita en Lean pasa sus reglas, no que la idea sea correcta.
  - Que con-leche no tenga errores: su prueba de consistencia es relativa a ZFC con inaccesibles.
  - Que sea una reproducción independiente: lo corrió una IA en la máquina del autor de este repositorio.
- **Evidencia:** `experiments/TC021-c/RESULTADOS-c2.md` y `evidence/TC021-c2/`.

## 17. `Main` demuestra exactamente los 5 enunciados: con-leche compara el desafío con la solución (TC021-c3, 3-dic)

- **Qué encontramos:**
  - Con `--compare`, con-leche revisó por separado el desafío de TC019 (los 5 enunciados de `Statements.lean` con `sorry`) y la solución (`Main`), y comprobó que cada uno de los 5 teoremas del desafío tiene en `Main` un teorema con el mismo nombre y **el mismo tipo**, revisado de punta a punta: «5 axioms justified by the solution Main (2660201 declarations accepted)». Código 0, 54 min 40 s, 27,7 GiB de pico.
  - El control respondió: con el mutante M1 (`1 / 2` → `1 / 3` en `RiemannZetaZerosOnLine`), con-leche dice que `riemannZeta_eq_zero_re` «is not justified by the solution» y sale con 1.
  - **4 de 4 como se predijo** (K1, CMP y CM1). Esta vez el disco alcanzó: C: empezó con 52 GB libres y nunca bajó de 18.
- **Qué implica:** con los hallazgos 16 y 17, las dos preguntas que war no podía contestar con Comparator ni con los kernels del export tienen respuesta (la comunidad ya las había contestado el 20 y 21-nov con comparator y con-leche `--compare`; esto lo repite en una máquina modesta): **otro revisor acepta la prueba, y la prueba demuestra exactamente los enunciados del desafío**, sin cambiar ningún símbolo. Hasta ahora **nada contradice** la nota de Alpöge.
- **Qué NO implica:**
  - Que la matemática de Alpöge esté bien: dice que la prueba escrita en Lean pasa las reglas de con-leche y demuestra esos enunciados, no que la idea sea correcta.
  - Que con-leche no tenga errores.
  - Que sea una revisión independiente: lo corrió una IA en la máquina del autor de este repositorio. Falta que personas que no seamos nosotros lo repitan.
- **Evidencia:** `experiments/TC021-c/RESULTADOS-c3.md` y `evidence/TC021-c3/`.

---

## Aparte de Alpöge: los candados RSA (estación 6)

### 8. RSA bien hecho no se rompe; los candados mal hechos sí (TC024, 25-nov)
- Multiplicar dos primos de 1024 bits tarda un microsegundo. Des-multiplicar crece de forma explosiva: extrapolado a 2048 bits, más que la edad del universo con nuestros métodos en un núcleo.
- Cuatro candados mal hechos (p = q, p y q cercanos, p − 1 liso y un primo chico) se abren en milisegundos o segundos aunque sean de 2048 bits.
- **Qué implica:** el peligro práctico de RSA no es la matemática, sino generar o usar mal las llaves.
- **Evidencia:** `experiments/TC024/RESULTADOS.md` y el video `evidence/TC024/video/tc024-candados.mp4`.

### 9. El guardián viejo dejaba pasar dos candados débiles; el nuevo los atrapa (TC025, 25-nov)
- G1 (la distancia entre p y q, de FIPS) dejaba pasar «p − 1 liso» y «un primo chico». G3 los rechaza, revisa una clave en 2,6 ms y no dio falsas alarmas en 5 000 claves buenas.
- **Lo que G3 todavía deja pasar, como se predijo:** un p − 1 «casi liso» y una llave pública demasiado chica (e = 3).
- **Evidencia:** `experiments/TC025/RESULTADOS.md`.
