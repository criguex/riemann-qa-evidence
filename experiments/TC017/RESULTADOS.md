# TC017 · Resultados

**Hecha.** La parte de war (H1 a H5, H7, K3 y M) corrió sobre el build de B1-b, en tres corridas: TC017 y TC017-b se pararon en A2 por dos cuellos de botella de la herramienta propia, y **cuenta TC017-c**. La parte de la Mac mini (H6, K1 y K2) está más abajo, sin cambios.

Registros previos: [TC017-alpoge-axiomas.md](../../prereg/TC017-alpoge-axiomas.md) (commit `ef41bfd`); en war, [TC017-b-war-axiomas-entorno-lineal.md](../../prereg/TC017-b-war-axiomas-entorno-lineal.md) (`ce4e6b5`) y [TC017-c-war-nombres-de-modulo.md](../../prereg/TC017-c-war-nombres-de-modulo.md) (`8866638`), cada uno commiteado y subido antes de su corrida; en la Mac mini, [TC017-b-macmini-nombres-de-archivo.md](../../prereg/TC017-b-macmini-nombres-de-archivo.md) (`9e255c2`). Plan: [docs/PLAN-fase-build.md](../../docs/PLAN-fase-build.md).

Uso de IA: lo diseñó, lo escribió y lo corrió un asistente de IA (Claude Code, Opus 5.5, como subagente en la MacBook de Cristian, con ssh a war y a la Mac mini) a pedido de Cristian Guerra. **No es una reproducción independiente.**

## En una línea (war)

**Los 5 teoremas de `Main` usan solo `propext`, `Classical.choice` y `Quot.sound`**, por `#print axioms` y recalculado desde las pruebas. En el entorno de `Main` (2 701 132 constantes) hay 15 axiomas, todos de Lean y los mismos que en `import Statements`; **el proyecto no declara ninguno y ninguna de sus 1 905 921 constantes depende de otro axioma**, tampoco las 45 `…Cpt` de `CutMainCpt`. Nada depende de `sorryAx`, `Lean.ofReduceBool` ni `Lean.ofReduceNat`, y no hay axiomas `….native_decide.ax_…`. H1 a H5, K3: como se predijo. **H7 falla**: el guardián de TC011 marca además `rhOfAll` (otra declaración de tipo `RiemannHypothesis`) y, en su propia copia de `CutMainCpt.lean`, da un error de elaboración y `sorryAx` en 4 declaraciones porque elabora sin las opciones del lakefile de Alpöge; con ellas (paso A3-b), compila limpio y solo con los tres axiomas.

## Las tres corridas en war

| Recibo | Herramienta de A2 | Qué pasó | Duración | Código |
|---|---|---|---|---|
| `evidence/TC017/TC017.run.json` | `axiomas-entorno` | A1 y A3 terminaron. **A2 parado** a las 7 h en el paso 3 (FINDINGS F22) | 10,6 h | 0 (`resultados_faltantes`: `a2.json`) |
| `evidence/TC017-b/TC017-b.run.json` | `axiomas-entorno-b` | A1 y A3 terminaron. **A2 parado** a los 1 h 45 min, 70 min después del grafo (F23; al pararlo se llevó también a `time` y `sellar.py`, F24) | 2,4 h | 0 (`resultados_faltantes`: `a2.json`) |
| **`evidence/TC017-c/TC017-c.run.json`** | `axiomas-entorno-c` | **Todo terminó**. `resumen.py`: `corrida_valida: true` | 2,6 h | 0 |

Las dos primeras quedan en `experiments/G2/corridas-repetidas.tsv`, apuntando a TC017-c. En las tres, A1 y A3 dieron exactamente lo mismo.

Comprobé en la MacBook, para los tres recibos, los SHA-256 de las entradas (contra el repo), las salidas (`.out`, comprimido después, y `.err`) y los resultados: coinciden todos.

## Dónde y con qué corrió

- **war** (Windows con WSL2, Ubuntu, kernel `6.18.33.2-microsoft-standard-WSL2`, 12 hilos; WSL con 40 GB y 64 GB de swap). El árbol de B1-b en `/home/nse/alpoge_build/lean` (175 187 módulos de Alpöge, 186 200 con Lean y Mathlib), Lean `v4.33.1` (`819816b2`), Mathlib `0df444a` de la caché oficial (decisión de Cristian del 27-nov). `lake build --no-build Main` salió con 0 en las tres corridas.
- **Herramientas:** `experiments/TC021/herramientas.sh` en `/home/nse/fase-build-herramientas` (lean4export, comparator, lean4lean, nanoda y la `axiomas-entorno` original, con rustup; salida 0, en `experiments/TC017/war/herramientas.log`). `landrun` no se copió: es de TC019. `axiomas-entorno-b` y `-c` se compilaron aparte en la misma carpeta (binario de la `-c`: `51e6f5f0…6150`).
- **Lanzamiento:** cada corrida, como tarea programada de Windows (`AlpogeTC017`, `AlpogeTC017b`, `AlpogeTC017c`, borradas al terminar) que llama a `experiments/TC017/lanzar_war.sh`, `lanzar_war_b.sh` o `lanzar_war_c.sh`, commiteados antes de cada corrida. Cada lanzador corre el comando del plan dentro de `tools/evidencia.py` y deja un vigía de memoria fuera del recibo (`experiments/TC017/war/*.vigia.tsv`).
- El repo llegó a war por `git bundle` + `merge --ff-only`. Los recibos dicen `cambios_sin_commit: true`: en war quedaban sin commitear `evidence/B1/B1-c/` y los logs grandes sin comprimir de B1, y, en TC017-b y TC017-c, la evidencia de las corridas anteriores.

## Declaraciones

- **El log de B1 es otro archivo que el del plan.** El plan pasa `evidence/B1/build.tsv.gz`, que no existe: la evidencia quedó en `evidence/B1/B1/` y `evidence/B1/B1-b/`. Las tres corridas le pasan a `correr.sh` el de B1-b (`evidence/B1/B1-b/build.tsv.gz`), el build completo. Es un argumento, no un cambio de script.
- **Cambios en el entorno de war durante TC017** (solo de rendimiento; no cambian ningún resultado):
  - `read_ahead_kb` del disco de WSL (`/dev/sdd`) de 8 192 a 128, el 29-nov a las 22:52 UTC, con TC017 en el paso 2 de A2. Sigue así (no sobrevive a un reinicio de WSL). Con 8 MB de lectura anticipada, importar `Main` leía unos 730 MB/s y tardaba 44 a 59 min; con 128 KB, 5 a 7,5 min.
  - `vm.swappiness` en 10 entre las 01:05 y las 01:07 UTC del 30-nov (volvió a 60), y `drop_caches` una vez a las 02:57 UTC.
  - Los tres los hice yo, con TC017 corriendo, para entender por qué A2 no avanzaba. Los dos últimos no cambiaron la velocidad de A2 (`drop_caches` sí le devolvió unos 13 GB a Windows por un rato). A3 de TC017 y todo TC017-b y TC017-c corrieron ya con 128.
- **Lo que no salió del plan:** `axiomas-entorno-b` y `-c`, `correr_b.sh` y `correr_c.sh`, `guardian_b.py` y el paso nuevo A3-b son copias con su registro previo, commiteado y subido antes de correr. Los scripts con recibo de TC017 no se tocaron.
- **Memoria de Windows (para las próximas corridas):** con WSL lleno (`vmmemWSL` en unos 39 GB), Windows quedó varias horas con 1 a 3 GB de memoria virtual libre (memoria comprometida), aunque tenía 10 a 12 GB físicos libres. Durante TC017, sshd cortó las conexiones 9 minutos (29-nov, 20:01 a 20:10 UTC) con 10,7 GB físicos libres. La memoria física libre no avisa; la comprometida, sí. Una parte grande la ocupa un `python` de Windows que no es de esta fase: Stable Diffusion Forge (`stable-diffusion-webui-forge\launch.py --api --port 7860`, abierto desde el 25-nov) con 17,7 GB comprometidos, y ComfyUI con 2,2 GB. No los toqué.
- **Ningún axioma inesperado en un auxiliar de Mathlib**, así que no hizo falta la repetición contra `~/Projects/tc022a-lean/B` en la Mac mini que pide la decisión del 27-nov. Los 62 dependientes de `lcProof` en bibliotecas ya estaban en `import Statements` (parte de la Mac mini, abajo).

## Hipótesis y controles (war, TC017-c)

| Id | Predicción (confianza) | Observado | Veredicto |
|---|---|---|---|
| H1 | `#print axioms` de los 5 teoremas: exactamente `[propext, Classical.choice, Quot.sound]` (0,85) | Los 5: `[propext, Classical.choice, Quot.sound]` (igual en TC017 y TC017-b) | **PASS** |
| H2 | Recalculado = `#print axioms` en los 5 (0,9) | Iguales, y también iguales a `collectAxioms` | **PASS** |
| H3a | 0 axiomas declarados por el proyecto (0,95) | 0. Los 15 axiomas del entorno son de `Init.Prelude` e `Init.Core` | **PASS** |
| H3b | 0 constantes del proyecto con un axioma no permitido (0,85) | 0. Con dependientes y no permitidos solo hay dos: `lcProof` (260: 198 del núcleo, 62 de bibliotecas) y `Lean.trustCompiler` (4, del núcleo) | **PASS** |
| H3c | Los axiomas de fuera del proyecto son los de `import Statements`, sin ninguno nuevo de Mathlib (0,85) | Los mismos 15: los tres permitidos, `sorryAx`, `Lean.ofReduceBool`, `Lean.ofReduceNat`, `Lean.trustCompiler`, `lcProof`, `lcAny`, `lcErased`, `lcCast`, `lcUnreachable`, `lcVoid`, `Quot.lcInv` e `isScalarObj` | **PASS** |
| H4 | Listas guardadas distintas, todas por faltarles axiomas permitidos; ninguna en uno no permitido (0,8) | 2 602 348 comparadas, 2 207 distintas, las 2 207 porque a la guardada le faltan permitidos; 0 con un axioma que no recalculo; 0 distintas en uno no permitido (0 del proyecto) | **PASS** |
| H5a | Constantes `…Cpt` de `CutMainCpt` = 24 + N (0,7) | 45 = 24 + 21 («copied 21 declarations» en el log de B1-b; 24 por la expresión regular) | **PASS** |
| H5b | Solo los tres axiomas (0,9) | Las 82 constantes del módulo: 82 con `propext`, 75 con `Classical.choice` y `Quot.sound`, ninguna con otro | **PASS** |
| H5c | Alguna en el cierre de los 5 teoremas (0,85) | 29 de las 45 | **PASS** |
| H7 | GA marca solo `riemannHypothesis` en `Main.lean`; GB PASS en los tres; `guardian.py` sale con 2 (0,75) | `Main.lean`: como se predijo. `MainTheorems.lean`: GA marca también `rhOfAll` (tipo `RiemannHypothesis`), GB PASS. `CutMainCpt.lean`: la copia **no compila** (código 1; línea 862, «Application type mismatch» en `norm_nonneg`: `SeminormedAddGroup.toNorm` contra `ContinuousLinearMap.hasOpNorm`), y por ese error GA ve `sorryAx` en `…CutBP.block_growth_bound_of_compact_coefCpt`, `…germ_data_top_levelCpt`, `…germ_truncation_positiveCpt` y `…GT.germDataTopAll_of_partsCpt`; GB no corre. Sale con 2 | **FAIL** (igual en las tres corridas) |
| K3 | 0 referencias a constantes ausentes | 0 en 236 322 623 aristas | Responde |
| M | Sin predicción | Abajo | Medición |

`resumen.py` dio `corrida_valida: true` (A1 y A2 con código 0 y K3 responde). Salida: [`evidence/TC017-c/TC017.json`](../../evidence/TC017-c/TC017.json); lo de A2, en `a2.json` y `a2_volcado.tsv.gz`.

### Por qué falla H7, y A3-b

`guardian.py` (TC011) copia cada archivo, le agrega un epílogo y lo vuelve a elaborar con `lake env lean`. `lake build` aplica las `leanOptions` del lakefile de Alpöge (`autoImplicit = false`, `relaxedAutoImplicit = false`, `maxSynthPendingDepth = 3`, `pp.unicode.fun = true`, `maxHeartbeats = 4000000`) y `moreLeanArgs = ["--tstack=400000"]`; `lake env lean` no. Sin `maxSynthPendingDepth = 3`, la unificación de la línea 862 de `CutMainCpt.lean` toma otra instancia de norma y falla, y Lean rellena con `sorryAx` lo que depende de esa prueba. **Ese `sorryAx` es de la copia del guardián, no del `.olean` que compiló B1-b**: A2 lee ese `.olean` y sus 82 constantes usan solo los tres axiomas (H5b), y `sorryAx` tiene 0 dependientes en todo el entorno.

El paso nuevo A3-b (registrado en TC017-c después de ver lo anterior y un diagnóstico sin recibo) corre `guardian_b.py`, que solo le pasa esas opciones a `lean`:

| Id | Predicción (confianza) | Observado | Veredicto |
|---|---|---|---|
| H7b-1 | `Main.lean` y `MainTheorems.lean`: GA marca solo la declaración de tipo RH; GB PASS (0,9) | `Main.lean`: código 0, 5 declaraciones con los tres axiomas, marca solo `riemannHypothesis`, GB PASS (371 s). `MainTheorems.lean`: código 0, 4 declaraciones con los tres, marca solo `rhOfAll`, GB PASS (471 s) | PASS |
| H7b-2 | `CutMainCpt.lean`: código 0, 0 errores, 82 declaraciones con solo axiomas permitidos; GB PASS (0,9) | Código 0, 0 errores, 82 declaraciones (75 con los tres, 7 solo con `propext`), **GA PASS**, GB PASS (64 s), K3 responde | PASS |
| H7b-3 | `guardian_b.py` sale con 2 (0,9) | 2 (K1 de línea base: hay marcas de tipo RH) | PASS |

`MainTheorems.lean` declara `rhOfAll`, del mismo tipo que `riemannHypothesis`; el guardián marca cualquier declaración de ese tipo, porque en TC011 eso era una trampa. Aquí es lo esperado, y la predicción de H7 no lo previó.

## Lo que se vio sin predicción (entorno de `Main`)

- **Tamaño:** 186 200 módulos y 2 701 132 constantes: 1 905 921 del proyecto, 588 557 de bibliotecas (Mathlib y sus dependencias) y 206 654 del núcleo (Lean). 236 322 623 aristas de dependencia directa.
- **Cierre de los 5 teoremas:** de 1 478 211 a 1 478 224 constantes cada uno; juntos, 1 478 243 (1 265 279 del proyecto, 203 292 de bibliotecas y 9 672 del núcleo). La cifra de terceros «1 484 729 declaraciones revisadas por nanoda» sigue sin recibo y no se compara como verdadera o falsa: no sé si cuenta lo mismo.
- **Las 1 905 921 constantes del proyecto, por axiomas recalculados** (del volcado): 1 590 503 con los tres; 133 468 solo con `propext`; 132 897 con `propext` y `Quot.sound`; 46 877 sin ninguno; el resto, otros subconjuntos de los tres (1 903 solo `Quot.sound`, 175 `propext` y `Classical.choice`, 82 solo `Classical.choice`, 16 `Classical.choice` y `Quot.sound`). Ninguna con otro axioma.
- **`lcProof`:** 260 dependientes (198 del núcleo y 62 de bibliotecas, ninguno del proyecto). En `import Statements` eran 241 (179 y 62): los 19 de más son de módulos de Lean que `Main` importa y `Statements` no.
- **Comparación con la Mac mini (derivada de dos volcados con recibo, sin recibo propia):** las 771 134 constantes de `import Statements` (caché, `evidence/TC017-macmini-b/h6_cache_volcado.tsv.gz`) están todas en el entorno de `Main` y tienen **los mismos axiomas recalculados**, 0 diferencias. Dos máquinas y dos sistemas distintos dan lo mismo.
- Las 200 primeras listas guardadas distintas son de `Init` (165) y `Std` (35). El JSON no guarda las otras 2 007, así que no sé cuántas son del proyecto; sí sé que ninguna difiere en un axioma no permitido.
- Las 4 constantes `--extra` de TC022a (`comm₁`, `coeff_killCompl`, `evaln_mono._f`, `sPolynomial_decomposition`): los tres axiomas, como en la Mac mini.

## Tiempo y memoria (war)

| Paso | TC017 | TC017-b | TC017-c | RSS máximo (TC017-c) |
|---|---|---|---|---|
| `b1_al_dia` (`lake build --no-build Main`) | 2,3 min | 1,7 min | 1,8 min | — |
| A1 `#print axioms` (importar `Main`) | **59 min** | 7,5 min | 7,8 min | 32,1 GB |
| A2 importar `Main` | 2 638 s | 335 s | 314 s | |
| A2 hasta terminar el grafo (desde que empieza el paso) | 7 570 s | 2 015 s | 1 991 s | |
| A2 total | parado a las 9 h 6 min | parado a los 1 h 45 min | **1 h 28 min** | 34,4 GB |
| A3 guardián (3 archivos) | 28 min | 28 min | 30 min | 34,2 GB |
| A3-b guardián con opciones | — | — | 30 min | 34,2 GB |
| **Total** | 10,6 h | 2,4 h | **2,6 h** | |

- El RSS de 32 a 34 GB es casi todo páginas de los `.olean` mapeados (en A2, 2,8 GB anónimos y 2,1 GB en swap al final); WSL nunca bajó de 32,4 GB disponibles y el swap no pasó de 4,7 GB (vigía, cada minuto).
- Windows: entre 10,7 y 13 GB físicos libres en las tres corridas, pero la memoria comprometida libre bajó a 0,7 a 3,3 GB (ver Declaraciones).
- El plan estimaba TC017 en 1 a 3 h: TC017-c tardó 2,6 h; con las tres corridas, 15,6 h.
- Disco: 42 MB de evidencia de TC017-c (el volcado comprimido, 24 MB).

## Qué NO dice (war)

- **Que la prueba sea correcta.** Los axiomas dicen de qué depende, no si el kernel la revisó bien: eso es TC021 (kernels independientes) y, en parte, GB (que pasó en los tres archivos con opciones).
- Que una trampa en el fondo del cierre se hubiera visto: TC020.
- Que demuestre exactamente `Statements.lean`: TC019-b.
- Que `axiomas-entorno` siga la regla de `collect` en todo: copia la regla de Lean v4.33.1 a mano; si esa regla deja algo afuera, la herramienta también.
- Nada de la caché de Mathlib frente a un build propio, más allá de TC022a y de la parte de la Mac mini.
- Lo corrió una IA: no es una reproducción independiente.

---

# Parte de la Mac mini (TC017-macmini-b, 26-nov)

### En una línea (Mac mini)

K1 y K2 responden: la herramienta `axiomas-entorno` ve los axiomas sembrados y su uso transitivo. **H6 falla por la regla registrada**: de 771 134 constantes comunes, una sola, el lema auxiliar privado `MonomialOrder.sPolynomial_decomposition._simp_1_2`, tiene otros axiomas en la caché (`propext, Classical.choice, Quot.sound`) que en la fuente (`propext, Quot.sound`). Es un lema distinto con el mismo nombre: la numeración de los auxiliares cambia entre los dos builds. Las 4 declaraciones públicas de TC022a con otra prueba tienen los mismos axiomas en las dos, y los 15 axiomas del entorno son los mismos.

### Dónde y con qué corrió

Mac mini de Cristian (`Mac-mini-de-CRIS.local`, Apple M2 Pro, 10 núcleos, 16 GB, Darwin 25.2.0 arm64), compartida con otro agente. Lean `v4.33.1` (`819816b2e0a3…`), Mathlib `0df444a`. `axiomas-entorno` compilado de `experiments/TC017/axiomas-entorno/` (los tres archivos con el mismo SHA-256 que en el repo; binario `f8a2c49d…a07a`, en `entorno.tsv`). `Statements.lean` de las dos copias: `79ef7ca7…47bf`. Python 3.15.0 de Homebrew.

El repo llegó a la Mac mini por `git bundle`, en un clon propio (`~/Projects/riemann-qa-evidence-macmini`, rama `macmini-tc017-tc019a`). Cada corrida se lanzó con `nohup` desde `lanzadores-macmini/cadena.sh` (y `cadena_b.sh`), sin depender de la sesión de ssh, con un vigía de memoria al lado (`lanzadores-macmini/vigia.sh`: cada 10 s; si la RAM libre bajaba de 2 GB en 3 muestras seguidas, paraba todo). Los lanzadores se commitearon antes de correr.

| Recibo | Qué corre | Código | Duración | `cambios_sin_commit` |
|---|---|---|---|---|
| (ninguno) `evidence/TC017-macmini/` | `correr_macmini.sh`, parada a mano a los 77 s (ver abajo) | sin recibo | 77 s | — |
| `evidence/TC017-macmini-b/TC017-macmini-b.run.json` | `asciinema rec … -c "bash experiments/TC017/correr_macmini_b.sh evidence/TC017-macmini-b $H"` | 0 | 1 960,25 s (32,7 min) | **true**: la carpeta sin commitear de la corrida parada |

El comando dentro del recibo es el del plan con la terminal grabada por asciinema (como en TC022a). Comprobé en la MacBook los SHA-256 de entradas, salidas y resultados del recibo: coinciden todos.

### Declaraciones

- **La primera corrida se paró (FINDINGS F20).** `correr_macmini.sh` manda el volcado de `axiomas-entorno` (`--volcar $OUT/h6_cache.tsv`) al mismo archivo donde `sellar.py` escribe el log del paso `h6_cache`; igual con `h6_fuente` y con `h6_diferencias` (`> $OUT/h6_diferencias.tsv`). Es el error F15 de TC022a, repetido. Lo vi a los 40 s mirando la carpeta, antes de que se escribiera el volcado, y la paré con `kill -TERM` (03:45:21 UTC). No dejó recibo. Su carpeta queda como estaba, con un [LEEME](../../evidence/TC017-macmini/LEEME.md). Lo único visto: el paso `entorno` y «importado Statements: 10499 módulos en 37 s · 771134 constantes».
- **La repetición usa `correr_macmini_b.sh`**, una copia con tres cambios de nombre y nada más (volcados en `h6_cache_volcado.tsv` y `h6_fuente_volcado.tsv`, paso de comparación `h6_comm`). `correr_macmini.sh` y `resumen.py` no se tocaron. Las hipótesis no cambiaron.
- **`cambios_sin_commit: true`** en el recibo de TC017-macmini-b: la única diferencia con el commit `9e255c2` era la carpeta `evidence/TC017-macmini/` sin commitear (datos, no código).
- `LEAN_NUM_THREADS=4`, como fija el script. `axiomas-entorno` es de un solo hilo (user ≈ real en `/usr/bin/time`).
- Las dos copias (TC018 con caché, `tc022a-lean/B` desde la fuente) solo se leyeron. Los controles corrieron en `~/Projects/tc017-control`, un clon APFS nuevo de la copia de TC018.

### Hipótesis y controles de la Mac mini

| Id | Qué | Predicción (confianza) | Observado | Veredicto |
|---|---|---|---|---|
| H6 | Axiomas recalculados de cada constante de `import Statements`, caché frente a fuente | Iguales en todas las constantes comunes; las 4 declaraciones de TC022a con otra prueba, con los mismos axiomas (0,9) | `comm -3`: 12 líneas. 2 nombres solo en la caché, 8 solo en la fuente (6 más en neto: 771 140 contra 771 134, como TC022a) y **1 nombre en las dos con otros axiomas**: `_private.Mathlib.RingTheory.MvPolynomial.MonomialOrder.0.MonomialOrder.sPolynomial_decomposition._simp_1_2` (caché `propext, Classical.choice, Quot.sound`; fuente `propext, Quot.sound`). Las 4 declaraciones públicas (`comm₁`, `coeff_killCompl`, `evaln_mono._f`, `sPolynomial_decomposition`): los tres axiomas en las dos | **FALLA** por la regla (`constantes_con_axiomas_distintos` no está vacía). La parte de las 4 públicas, como se predijo |
| K1 | `axiom trampa`, `@[instance] axiom trampaInst` y `trampaTC` agregado sin el kernel | `trampa` y `trampaInst` como axiomas del proyecto; `trampaTC` sin axiomas | `trampa` (origen proyecto, 2 dependientes) y `trampaInst` (proyecto, 0 dependientes); `trampaTC`: `[]` recalculado y por `collectAxioms` | Responde |
| K2 | `usaTransitivo : 1 = 2 := usaTrampa.elim` | Depende de `trampa`, recalculado y por `collectAxioms` | `["trampa"]` en los dos | Responde |

`resumen.py` dio `corrida_valida: true` (K1 y K2 responden, `h6_cache` y `h6_fuente` con código 0). Salida: [`evidence/TC017-macmini-b/TC017-macmini.json`](../../evidence/TC017-macmini-b/TC017-macmini.json); las diferencias, en `h6_diferencias.tsv`; los volcados completos, en `h6_cache_volcado.tsv.gz` y `h6_fuente_volcado.tsv.gz`.

### Qué es la constante que falla

En `MonomialOrder.sPolynomial_decomposition`, los lemas auxiliares de `simp` que hay en cada build son:

| Lema auxiliar | Caché | Fuente |
|---|---|---|
| `_simp_1_1` | no existe | `propext, Classical.choice, Quot.sound` |
| `_simp_1_2` | `propext, Classical.choice, Quot.sound` | `propext, Quot.sound` |
| `_simp_1_3` | sin axiomas | no existe |
| `_simp_1_4` | no existe | `propext, Classical.choice, Quot.sound` |
| `_simp_1_5` | no existe | sin axiomas |

Con el mismo nombre hay dos lemas distintos: el número lo pone el elaborador según el orden en que los crea, y en los dos builds la prueba es otra (TC022a ya lo había visto en los `.olean.private`). Mi lectura: **comparar por nombre los lemas auxiliares privados no tiene sentido entre dos builds**, y la regla de H6 lo hacía. No cambia ningún axioma de una constante pública, ni el conjunto de axiomas del entorno, ni los de las 4 declaraciones que la caché prueba de otra forma. No lo probé más allá de eso (no comparé los tipos de los auxiliares).

**Lo que eso dice para war (decisión de Cristian):** el registro previo decía que si los axiomas recalculados cambiaban entre caché y fuente, se le preguntaría a Cristian antes de compilar un Mathlib propio en war. Cambian en un solo lema auxiliar privado, por el nombre. Mi recomendación es seguir con B1 tal como está (caché), porque en war A2 recalcula desde los cuerpos que carga y ninguna constante pública cambia, pero la decisión es suya.

### Lo que se vio sin predicción (entorno de `import Statements`)

Igual en caché y en fuente:

- **15 axiomas en el entorno**, los mismos en las dos: los tres permitidos, `sorryAx`, `Lean.ofReduceBool`, `Lean.ofReduceNat`, `Lean.trustCompiler` y los ocho del compilador. Sin dependientes: `sorryAx`, `ofReduceBool`, `ofReduceNat` y los del compilador salvo `lcProof`.
- **`lcProof` tiene 241 dependientes: 179 del núcleo y 62 de bibliotecas** (41 de Mathlib, 12 de Batteries, 6 de Aesop y 3 de ProofWidgets). En el juguete del registro previo eran 144, todos del núcleo. Los de Mathlib son instancias `Repr` (`Real.instRepr`, `Complex.instRepr`, `Finset.instRepr`…), las funciones de `Mathlib.Data.FP.Basic`, `Quot.unquot`, `Part.unwrap`, `memoFixImpl` y dos simprocs de `Nat.divisors`, más algunos `_proof_N` de esas definiciones. Mi lectura, sin comprobar: son definiciones `unsafe` o de implementación y los `_proof_N` que salen de ellas. `Lean.trustCompiler`: 4, todos del núcleo. Ninguna constante de `Statements` depende de un axioma no permitido.
- **Listas guardadas contra lo recalculado (lo que en war es H4):** 644 289 comparadas, 1 594 distintas, **todas porque a la lista guardada le faltan axiomas permitidos**; 0 con un axioma que no recalculo y 0 distintas en un axioma no permitido. En las 200 primeras que guarda el JSON, todas son de `Init` (165) y `Std` (35).
- `referencias_a_constantes_ausentes`: 0 en los dos.

### Tiempo, memoria y disco

| Paso | Tiempo | RSS máximo |
|---|---|---|
| `h6_cache` (importar 10 499 módulos, 29 650 262 aristas, recalcular y volcar) | 926 s (importar 17 s, grafo y axiomas 699 s) | 7,44 GB |
| `h6_fuente` | 961 s (importar 37 s, grafo y axiomas 712 s) | 7,31 GB |
| `h6_comm` | 2,6 s | 0,10 GB |
| `control_preparar` (clon APFS y `lake build TrampaUsa`, 78 tareas) | 46 s | 0,77 GB |
| `control_k1k2` | 20 s | 0,85 GB |
| **Total** | **1 960 s (32,7 min)** | |

El plan estimaba de 15 a 30 min: tardó un poco más. El pico de RSS (7,4 GB) pasó los 5 a 6 GB que el plan había medido en otros pasos. El vigía (195 muestras) vio una RAM libre mínima de 5,69 GB y el swap no creció (2,71 GB antes de empezar, del otro agente; `/usr/bin/time` da 0 swaps). Disco: 11 MB de evidencia (los dos volcados comprimidos pesan 5,5 MB cada uno).

### Video

`evidence/TC017-macmini-b/video/TC017-macmini-b.{gif,mp4}`, hechos en la MacBook con `tools/video_cast.py` (1×, pausas recortadas a 1,5 s): 1 960 s reales en 35 s de video, GIF de 2,6 MB. La duración real está en `TC017-macmini-b.video.json`.

### Qué NO dice

- Nada sobre la prueba de Alpöge: eso es la parte de war (H1 a H5, H7, K3, M), que sigue pendiente de B1.
- Que la caché y la fuente tengan las mismas pruebas: tienen los mismos axiomas en las constantes públicas, no los mismos cuerpos. Eso es del kernel (TC021) y de TC022.
- Lo corrió una IA: no es una reproducción independiente.

> **Nota del 2026-11-27 (decisión de Cristian):** por la diferencia de H6, el registro previo pedía preguntarle a Cristian antes de compilar un Mathlib propio en war. Decidió seguir con la caché oficial de Mathlib para la corrida de war sobre B1 («sí, me parece bien, documéntalo igual»). Si TC017 en war encuentra un axioma inesperado en un auxiliar de Mathlib, se repite esa constante contra el build propio de la Mac mini antes de concluir. Detalle en FINDINGS, «Decisiones de Cristian».
