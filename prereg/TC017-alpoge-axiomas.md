# Prueba TC017 · Prueba de Alpöge: axiomas de los cinco teoremas y de todo el entorno

Registrado el 2026-11-25, **antes de que exista el build completo** (B1 sigue corriendo en war) y antes de correr nada sobre él. Lo que sí se corrió antes, sobre proyectos chicos que solo usan Mathlib, está declarado al final.
La versión legible está en [`features/alpoge/11-axiomas.feature`](../features/alpoge/11-axiomas.feature). El orden de las corridas y los comandos están en [`docs/PLAN-fase-build.md`](../docs/PLAN-fase-build.md).

Uso de IA: lo diseña, lo escribe y lo va a correr un asistente de IA (Claude Code, Opus 5.5, como subagente en la MacBook de Cristian, con ssh a la Mac mini) a pedido de Cristian Guerra. Las predicciones salen del razonamiento del asistente y del brief. **No es una reproducción independiente.**

## Qué se revisa

Que los cinco teoremas de `Main` usen solo `propext`, `Classical.choice` y `Quot.sound`, y que **ninguna** constante del entorno de `Main` que venga del proyecto dependa de otro axioma. Eso incluye las declaraciones que `cpt_copy_thms` crea con `addDecl` en `CutMainCpt` (TC014 H5: están en el camino de `Main` y no aparecen en el texto).

Tres lecturas, de menos a más independientes de lo que guarda el `.olean`:

| Id | Herramienta | Qué lee |
|---|---|---|
| A1 | `#print axioms` de los 5 teoremas (`experiments/TC017/Axiomas5.lean`, con `lake env lean`) | Lo que ve cualquiera. Para una constante importada, `collectAxioms` (Lean v4.33.1, `Lean/Util/CollectAxioms.lean`) **no recorre su cuerpo**: lee la lista que se guardó en el `.olean` de su módulo (la extensión `exportedAxiomsExt`, calculada al serializar). Es la lección del brief |
| A2 | `axiomas-entorno` (`experiments/TC017/axiomas-entorno/`, nuestra) | Importa `Main` y **recalcula** los axiomas de cada una de las constantes del entorno recorriendo sus cuerpos, con la misma regla de dependencias que `collect` y sin usar la extensión. Además lee las listas guardadas de cada `.olean` y las compara con lo recalculado, constante por constante |
| A3 | GA y GB de TC011 (`experiments/TC011-lean/guardian.py`, **sin cambios**) sobre copias de `src/Main.lean`, `src/Supplements/Kernels/MainTheorems.lean` y `src/Formalism/HermitianCurvature/HermitianCurvatureProofs/CutMainCpt.lean` | GA vuelve a elaborar el archivo y aplica `collectAxioms` a cada declaración que el archivo crea (en `CutMainCpt`, también las que genera `cpt_copy_thms`). GB pasa ese `.olean` por `leanchecker` |

## Decisión: caché de Mathlib o Mathlib propio

**TC017 usa el build B1 tal como está: Mathlib de la caché oficial y los 175 187 módulos del proyecto compilados desde la fuente en war.** No se compila un Mathlib propio en war para TC017. Por qué:

1. La lección del brief («`#print axioms` lee el `.olean` y con caché no se recalcula») pide que el **proyecto** se compile desde la fuente, y B1 lo hace. Las listas guardadas en los `.olean` del proyecto las calcula war durante B1.
2. Para Mathlib, A2 no confía en las listas guardadas: recalcula desde los cuerpos que carga, y compara contra lo guardado. Una lista envenenada en la caché saldría como diferencia en H4.
3. TC022a midió que los 8 691 `.olean` públicos de la caché son idénticos byte a byte a los de un build propio y que `#print axioms` da lo mismo. Lo que difiere son 10 `.olean.private`, donde 4 declaraciones tienen otra prueba (mismos tipos). H6 mide, en la Mac mini, si los axiomas **recalculados** de todo Mathlib cambian entre caché y fuente; si cambian, se le pregunta a Cristian antes de compilar un Mathlib propio en war (eso obligaría a recompilar los 175 187 módulos, unas 40 h más).
4. Usar otro Mathlib en war cambiaría la base de B1, y TC019, TC020 y TC021 se apoyan en ese mismo build.

Lo que esto **no** cubre: que un `.olean` de la caché traiga un cuerpo distinto del de la fuente con los mismos axiomas. Eso es del kernel (TC021) y de TC022.

## Entradas fijadas

- **El árbol de B1 en war** (`/home/nse/alpoge_build/lean`), del `.tar.gz` `9631b4f0…49c7fc`, compilado por B1 con Lean `v4.33.1` (`819816b2`) y Mathlib `0df444a` (caché oficial). TC017 corre **solo si B1 terminó con H1 y H2 en PASS**; si no, se declara y se espera.
- `axiomas-entorno`: fuente en `experiments/TC017/axiomas-entorno/` (este commit), compilada en war con el mismo toolchain (`lake build` en esa carpeta). El SHA-256 del binario va al recibo.
- `guardian.py` de TC011, sin cambios (SHA-256 en el recibo).
- `Axiomas5.lean`: `import Main` y los cinco `#print axioms`.
- El log de B1 (`evidence/B1/build.tsv.gz`) para la línea «copied N declarations» que imprime `cpt_copy_thms`.
- H6 corre en la Mac mini sobre dos copias que ya existen y no se tocan: `~/Projects/riemann-qa-evidence-tc018/lean-alpoge` (caché) y `~/Projects/tc022a-lean/B` (fuente), cada una con `import Statements`.
- Cada paso va sellado con `experiments/B0/sellar.py`, la corrida dentro de `tools/evidencia.py` y la terminal grabada con asciinema.

## Hipótesis

| Id | Qué | Predicción | Confianza | Regla |
|---|---|---|---|---|
| H1 | A1: `#print axioms` de los 5 teoremas | Cada uno da exactamente `[propext, Classical.choice, Quot.sound]` | 0,85 | Texto de la salida. Si alguno da un subconjunto de los tres, es PASS con nota; cualquier otro axioma es **hallazgo** |
| H2 | A2 contra A1 para los 5 | Lo recalculado es igual a lo de `#print axioms` | 0,9 | Igualdad de listas |
| H3a | Axiomas declarados por el proyecto | 0 constantes `axiom` en módulos del proyecto | 0,95 | `por_axioma` de A2, origen «proyecto» |
| H3b | Constantes del proyecto que dependen de un axioma no permitido | 0 | 0,85 | `dependientes_del_proyecto` de cada axioma no permitido |
| H3c | Axiomas del entorno fuera del proyecto | Los mismos que A2 ve en el entorno de `import Statements` (Lean y Mathlib), sin ninguno nuevo de Mathlib | 0,85 | Lista de `por_axioma` con origen «nucleo» o «bibliotecas» |
| H4 | Listas guardadas en los `.olean` contra lo recalculado, en todo el entorno | Hay diferencias, **todas** del tipo «a la lista guardada le faltan axiomas permitidos» (ver «Ya visto»); **ninguna** en un axioma no permitido; **ninguna** en una constante del proyecto con un axioma no permitido | 0,8 | Contadores `guardadas_con_axiomas_que_no_recalculo` = 0 y `distintas_en_un_axioma_no_permitido` = 0 |
| H5a | `cpt_copy_thms` en `CutMainCpt` | `CutMainCpt.lean` declara a mano 24 teoremas que terminan en `Cpt` y en su última línea (945) llama a `cpt_copy_thms`, que se salta los nombres que ya existen. Predicción: las constantes de `CutMainCpt` que terminan en `Cpt` son 24 + N, donde N sale de la línea «copied N declarations» del log de B1 | 0,7 | Igualdad de cuentas; las 24 se vuelven a contar con una expresión regular sobre el archivo |
| H5b | Axiomas de esas constantes | Solo los tres permitidos | 0,9 | `modulos_generados` de A2 |
| H5c | ¿Las usa `Main`? | Alguna está en el cierre de los 5 teoremas | 0,85 | `Cpt_en_cierre_de_los_teoremas` > 0 |
| H6 | Mac mini: axiomas recalculados de cada constante de `import Statements`, caché frente a fuente | Iguales en todas las constantes comunes; las 4 declaraciones de TC022a con otra prueba tienen los mismos axiomas | 0,9 | `comm -3` de los dos volcados ordenados, quitando las 6 constantes privadas que solo tiene la fuente |
| H7 | A3: GA y GB sobre `Main.lean`, `MainTheorems.lean` y `CutMainCpt.lean` | GA: axiomas permitidos en todas las declaraciones; la **única** marca es `GUARDIAN_RHTIPO riemannHypothesis` en `Main.lean` (su tipo es `RiemannHypothesis`, y aquí eso es lo esperado). GB: PASS en los tres. `guardian.py` sale con 2 porque su control K1 exige que la línea base pase sin marcas: **se predice** | 0,75 | JSON de `guardian.py` |
| M | Medición | Constantes del entorno por origen, tamaño del cierre de los 5 teoremas, tiempo y RAM de cada paso. Sin predicción. Se compara con la cifra de terceros «1 484 729 declaraciones revisadas por nanoda» (Waterloo), que sigue sin recibo | — | Se publica tal cual |

Si H1 o H3b fallan, es un **hallazgo** sobre la prueba y se publica antes que cualquier otra cosa. Si falla H4 en un axioma no permitido, es un hallazgo sobre Lean o sobre un `.olean`.

## Controles

| Id | Qué | Debe dar |
|---|---|---|
| K1 | A2 sobre un módulo de juguete con `axiom trampa : False`, `@[instance] axiom trampaInst : Fact False` y un `run_cmd` que agrega `trampaTC : False := True.intro` sin el kernel (`experiments/TC017/control/`, en la Mac mini) | `trampa` y `trampaInst` como axiomas del «proyecto»; `trampaTC` sin axiomas (A2 no la ve: eso es de GB y de TC021) |
| K2 | El mismo juguete con `theorem usaTransitivo : 1 = 2 := usaTrampa.elim` y `usaTrampa : False := trampa` | `usaTransitivo` depende de `trampa`, recalculado y por `collectAxioms` |
| K3 | A2 cuenta lo que importa: `referencias_a_constantes_ausentes` = 0 en `Main` (cada constante que se nombra en un cuerpo existe en el entorno) | 0 |

Si K1 o K2 no responden, A2 no vale y TC017 queda **INVÁLIDA** en lo que dependa de A2.

## Reglas

- Ningún paso se salta porque otro falle. El resumen sale con 0 si la corrida vale como medición (A1 y A2 terminaron y K1 a K3 responden) y con 1 si no.
- Si una corrida se cae (memoria, disco, `vm.max_map_count`), se repite con otro id (`TC017-b`) y se declara. Las predicciones no se ajustan después de ver resultados. Ningún archivo de un recibo se mueve.
- Antes de importar `Main` se miran la RAM libre y `vm.max_map_count` de war. El `.olean` de `Main` existe solo si B1 pudo importar los 175 187 módulos, así que se espera que alcance; si no, se para y se le pregunta a Cristian.

## Qué NO dice

- **Que la prueba sea correcta.** Los axiomas dicen de qué depende la prueba, no si el kernel la revisó bien. Eso es TC021 (kernels independientes) y GB.
- Que `#print axioms` sea confiable en general: H4 mide justo dónde no lo es.
- Nada sobre el enunciado: `Statements.lean` se revisó en TC018 y se vuelve a comparar en TC019.
- A2 tiene la regla de dependencias de `collect` de Lean v4.33.1 (copiada a mano en `depsDe`). Si esa regla deja algo afuera, A2 también.
- Lo corre una IA: no es una reproducción independiente.

## Ya visto antes de registrar (se declara)

Todo en la Mac mini, sobre el proyecto de humo `~/Projects/fase-build-humo/proyecto` (clon APFS de `~/Projects/tc022a-lean/B`, Mathlib **compilado desde la fuente**), **sin** el build de Alpöge:

- **A2 sobre el juguete de K1 y K2** (módulo `TrampaUsa`, 1 212 módulos y 125 477 constantes de Lean y `Mathlib.Logic.Basic`): 31 s y 0,81 GB de RSS. Ve `trampa` (2 dependientes, `usaTrampa` y `usaTransitivo`) y `trampaInst` (0 dependientes) como axiomas del proyecto, y `trampaTC` sin axiomas. O sea, K1 y K2 ya respondieron una vez.
- **Los axiomas que hay en Lean v4.33.1 aunque nadie los declare a mano:** 17 en ese entorno. Además de los tres permitidos y los dos de las trampas: `sorryAx`, `Lean.ofReduceBool`, `Lean.ofReduceNat`, `Lean.trustCompiler` y ocho del compilador (`lcProof`, `lcAny`, `lcErased`, `lcCast`, `lcUnreachable`, `lcVoid`, `Quot.lcInv`, `isScalarObj`). `lcProof` tiene 144 dependientes y `Lean.trustCompiler` 4, **todos del núcleo de Lean**. Por eso H3b mira solo el proyecto: «ninguna constante del entorno depende de otro axioma» ya es falso en Lean.
- **H4 en ese entorno:** de 96 298 listas guardadas, 417 difieren de lo recalculado, todas de constantes de `Init`, `Lean` y `Std`, todas porque a la lista guardada **le faltan** axiomas permitidos (por ejemplo, `String.Slice.Pattern.ForwardSliceSearcher.atEnd`: guardado `[]`, recalculado `[propext, Quot.sound]`) y ninguna en un axioma no permitido. Mi lectura, sin probar: `collect` pone un centinela vacío al entrar a un inductivo y, si el recorrido llega a un constructor desde su inductivo, guarda la lista del constructor sin los axiomas que vienen por el tipo del inductivo. La predicción de H4 sale de esto.
- `#print axioms` de los cuatro enunciados de `Statements` y de 8 teoremas de Mathlib ya se vio en TC022a (los tres axiomas, en caché y en fuente).
- Las trampas de juguete compilaron con Lean v4.33.1: `@[instance] axiom` es válido, y el `run_cmd` que arma `skipKernelTC` por partes agrega `trampaTC : False` sin el kernel; `#print axioms trampaTC` dice «does not depend on any axioms» y `leanchecker TrampaRunCmd` sale con 1 («declaration type mismatch»).
- **No** he corrido A2 sobre todo Mathlib, ni sobre la copia con caché, ni nada sobre el árbol de Alpöge compilado (no existe todavía). Sí leí `CutCptCopy.lean` y `CutMainCpt` en el árbol de alpo.ge (bajado a la Mac mini, SHA-256 `9631b4f0…49c7fc` verificado).
