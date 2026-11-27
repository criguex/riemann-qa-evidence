# TC017 · Resultados (parcial: falta la corrida en war sobre B1)

**Parcial: falta la corrida en war sobre B1.** Aquí están solo las partes de la Mac mini: H6 (caché de Mathlib contra Mathlib compilado desde la fuente) y los controles K1 y K2. H1 a H5, H7, K3 y M necesitan el build B1 y siguen pendientes.

Registro previo: [prereg/TC017-alpoge-axiomas.md](../../prereg/TC017-alpoge-axiomas.md), commit `ef41bfd`. Repetición: [prereg/TC017-b-macmini-nombres-de-archivo.md](../../prereg/TC017-b-macmini-nombres-de-archivo.md), commit `9e255c2`, registrada después de parar la primera corrida y antes de la segunda. Plan: [docs/PLAN-fase-build.md](../../docs/PLAN-fase-build.md) §1.

Uso de IA: lo diseñó, lo escribió y lo corrió un asistente de IA (Claude Code, Opus 5.5, como subagente en la MacBook de Cristian, con ssh a la Mac mini) a pedido de Cristian Guerra. **No es una reproducción independiente.**

## En una línea

K1 y K2 responden: la herramienta `axiomas-entorno` ve los axiomas sembrados y su uso transitivo. **H6 falla por la regla registrada**: de 771 134 constantes comunes, una sola, el lema auxiliar privado `MonomialOrder.sPolynomial_decomposition._simp_1_2`, tiene otros axiomas en la caché (`propext, Classical.choice, Quot.sound`) que en la fuente (`propext, Quot.sound`). Es un lema distinto con el mismo nombre: la numeración de los auxiliares cambia entre los dos builds. Las 4 declaraciones públicas de TC022a con otra prueba tienen los mismos axiomas en las dos, y los 15 axiomas del entorno son los mismos.

## Dónde y con qué corrió

Mac mini de Cristian (`Mac-mini-de-CRIS.local`, Apple M2 Pro, 10 núcleos, 16 GB, Darwin 25.2.0 arm64), compartida con otro agente. Lean `v4.33.1` (`819816b2e0a3…`), Mathlib `0df444a`. `axiomas-entorno` compilado de `experiments/TC017/axiomas-entorno/` (los tres archivos con el mismo SHA-256 que en el repo; binario `f8a2c49d…a07a`, en `entorno.tsv`). `Statements.lean` de las dos copias: `79ef7ca7…47bf`. Python 3.15.0 de Homebrew.

El repo llegó a la Mac mini por `git bundle`, en un clon propio (`~/Projects/riemann-qa-evidence-macmini`, rama `macmini-tc017-tc019a`). Cada corrida se lanzó con `nohup` desde `lanzadores-macmini/cadena.sh` (y `cadena_b.sh`), sin depender de la sesión de ssh, con un vigía de memoria al lado (`lanzadores-macmini/vigia.sh`: cada 10 s; si la RAM libre bajaba de 2 GB en 3 muestras seguidas, paraba todo). Los lanzadores se commitearon antes de correr.

| Recibo | Qué corre | Código | Duración | `cambios_sin_commit` |
|---|---|---|---|---|
| (ninguno) `evidence/TC017-macmini/` | `correr_macmini.sh`, parada a mano a los 77 s (ver abajo) | sin recibo | 77 s | — |
| `evidence/TC017-macmini-b/TC017-macmini-b.run.json` | `asciinema rec … -c "bash experiments/TC017/correr_macmini_b.sh evidence/TC017-macmini-b $H"` | 0 | 1 960,25 s (32,7 min) | **true**: la carpeta sin commitear de la corrida parada |

El comando dentro del recibo es el del plan con la terminal grabada por asciinema (como en TC022a). Comprobé en la MacBook los SHA-256 de entradas, salidas y resultados del recibo: coinciden todos.

## Declaraciones

- **La primera corrida se paró (FINDINGS F20).** `correr_macmini.sh` manda el volcado de `axiomas-entorno` (`--volcar $OUT/h6_cache.tsv`) al mismo archivo donde `sellar.py` escribe el log del paso `h6_cache`; igual con `h6_fuente` y con `h6_diferencias` (`> $OUT/h6_diferencias.tsv`). Es el error F15 de TC022a, repetido. Lo vi a los 40 s mirando la carpeta, antes de que se escribiera el volcado, y la paré con `kill -TERM` (03:45:21 UTC). No dejó recibo. Su carpeta queda como estaba, con un [LEEME](../../evidence/TC017-macmini/LEEME.md). Lo único visto: el paso `entorno` y «importado Statements: 10499 módulos en 37 s · 771134 constantes».
- **La repetición usa `correr_macmini_b.sh`**, una copia con tres cambios de nombre y nada más (volcados en `h6_cache_volcado.tsv` y `h6_fuente_volcado.tsv`, paso de comparación `h6_comm`). `correr_macmini.sh` y `resumen.py` no se tocaron. Las hipótesis no cambiaron.
- **`cambios_sin_commit: true`** en el recibo de TC017-macmini-b: la única diferencia con el commit `9e255c2` era la carpeta `evidence/TC017-macmini/` sin commitear (datos, no código).
- `LEAN_NUM_THREADS=4`, como fija el script. `axiomas-entorno` es de un solo hilo (user ≈ real en `/usr/bin/time`).
- Las dos copias (TC018 con caché, `tc022a-lean/B` desde la fuente) solo se leyeron. Los controles corrieron en `~/Projects/tc017-control`, un clon APFS nuevo de la copia de TC018.

## Hipótesis y controles de la Mac mini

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

## Lo que se vio sin predicción (entorno de `import Statements`)

Igual en caché y en fuente:

- **15 axiomas en el entorno**, los mismos en las dos: los tres permitidos, `sorryAx`, `Lean.ofReduceBool`, `Lean.ofReduceNat`, `Lean.trustCompiler` y los ocho del compilador. Sin dependientes: `sorryAx`, `ofReduceBool`, `ofReduceNat` y los del compilador salvo `lcProof`.
- **`lcProof` tiene 241 dependientes: 179 del núcleo y 62 de bibliotecas** (41 de Mathlib, 12 de Batteries, 6 de Aesop y 3 de ProofWidgets). En el juguete del registro previo eran 144, todos del núcleo. Los de Mathlib son instancias `Repr` (`Real.instRepr`, `Complex.instRepr`, `Finset.instRepr`…), las funciones de `Mathlib.Data.FP.Basic`, `Quot.unquot`, `Part.unwrap`, `memoFixImpl` y dos simprocs de `Nat.divisors`, más algunos `_proof_N` de esas definiciones. Mi lectura, sin comprobar: son definiciones `unsafe` o de implementación y los `_proof_N` que salen de ellas. `Lean.trustCompiler`: 4, todos del núcleo. Ninguna constante de `Statements` depende de un axioma no permitido.
- **Listas guardadas contra lo recalculado (lo que en war es H4):** 644 289 comparadas, 1 594 distintas, **todas porque a la lista guardada le faltan axiomas permitidos**; 0 con un axioma que no recalculo y 0 distintas en un axioma no permitido. En las 200 primeras que guarda el JSON, todas son de `Init` (165) y `Std` (35).
- `referencias_a_constantes_ausentes`: 0 en los dos.

## Tiempo, memoria y disco

| Paso | Tiempo | RSS máximo |
|---|---|---|
| `h6_cache` (importar 10 499 módulos, 29 650 262 aristas, recalcular y volcar) | 926 s (importar 17 s, grafo y axiomas 699 s) | 7,44 GB |
| `h6_fuente` | 961 s (importar 37 s, grafo y axiomas 712 s) | 7,31 GB |
| `h6_comm` | 2,6 s | 0,10 GB |
| `control_preparar` (clon APFS y `lake build TrampaUsa`, 78 tareas) | 46 s | 0,77 GB |
| `control_k1k2` | 20 s | 0,85 GB |
| **Total** | **1 960 s (32,7 min)** | |

El plan estimaba de 15 a 30 min: tardó un poco más. El pico de RSS (7,4 GB) pasó los 5 a 6 GB que el plan había medido en otros pasos. El vigía (195 muestras) vio una RAM libre mínima de 5,69 GB y el swap no creció (2,71 GB antes de empezar, del otro agente; `/usr/bin/time` da 0 swaps). Disco: 11 MB de evidencia (los dos volcados comprimidos pesan 5,5 MB cada uno).

## Video

`evidence/TC017-macmini-b/video/TC017-macmini-b.{gif,mp4}`, hechos en la MacBook con `tools/video_cast.py` (1×, pausas recortadas a 1,5 s): 1 960 s reales en 35 s de video, GIF de 2,6 MB. La duración real está en `TC017-macmini-b.video.json`.

## Qué NO dice

- Nada sobre la prueba de Alpöge: eso es la parte de war (H1 a H5, H7, K3, M), que sigue pendiente de B1.
- Que la caché y la fuente tengan las mismas pruebas: tienen los mismos axiomas en las constantes públicas, no los mismos cuerpos. Eso es del kernel (TC021) y de TC022.
- Lo corrió una IA: no es una reproducción independiente.

> **Nota del 2026-11-27 (decisión de Cristian):** por la diferencia de H6, el registro previo pedía preguntarle a Cristian antes de compilar un Mathlib propio en war. Decidió seguir con la caché oficial de Mathlib para la corrida de war sobre B1 («sí, me parece bien, documéntalo igual»). Si TC017 en war encuentra un axioma inesperado en un auxiliar de Mathlib, se repite esa constante contra el build propio de la Mac mini antes de concluir. Detalle en FINDINGS, «Decisiones de Cristian».
