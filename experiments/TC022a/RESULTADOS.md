# TC022a · Resultados: la caché oficial de Mathlib frente a compilar Mathlib desde la fuente

Registro previo: [prereg/TC022a-cache-de-mathlib-contra-fuente.md](../../prereg/TC022a-cache-de-mathlib-contra-fuente.md), commit `0734965`, hecho después del piloto y antes de la corrida. Proyecto Lean y scripts: commit `6ea957f`, y `9a43fe9` (el paso `caches` también mira `B/.lake/cache`). Exploratorias registradas después de ver los resultados: [TC022a-x](../../prereg/TC022a-x-reelaborar-modulos.md) (commit `a4b924f`) y [TC022a-y](../../prereg/TC022a-y-hilos.md) (commit `6bb7524`).

Uso de IA: lo diseñó, lo escribió y lo corrió un asistente de IA (Claude Code, Opus 5.5, como subagente en la MacBook de Cristian) a pedido de Cristian Guerra. **No es una reproducción independiente.**

## En una línea

Los 8 691 `.olean` públicos de la caché son **idénticos byte a byte** a los que salen de compilar Mathlib en la Mac mini, y `#print axioms` da lo mismo. Pero **10 `.olean.private` difieren**: en 4 módulos las pruebas de unos teoremas usan otros lemas auxiliares (`_simp_1_N`, `_abel_1_N`), y la Mac mini genera 6 constantes privadas más. En la Mac mini el resultado es determinista (11 elaboraciones por módulo, con 1 a 64 hilos, todas iguales a B y ninguna a la caché). **H3a, H3b y H5 fallaron.**

## Dónde y con qué corrió

Mac mini de Cristian (`Mac-mini-de-CRIS.local`, Apple M2 Pro, 10 núcleos, 16 GB, macOS 26.2, Darwin 25.2.0 arm64). Lean `v4.33.1` de elan (el githash `819816b2e0a3…` está en la cabecera de cada `.olean`), Mathlib `0df444a360eaa60ab8c11dca51a86af692955474`. `tools/evidencia.py`, `sellar.py` y los scripts corrieron con el `python3` de Homebrew (3.15.0).

| Recibo | Qué corre | Código | Duración | `cambios_sin_commit` |
|---|---|---|---|---|
| `evidence/TC022a/TC022a.run.json` | `asciinema rec … -c "bash experiments/TC022a/correr.sh evidence/TC022a auto"` | 0 | 4 146,04 s (69 min) | false |
| `evidence/TC022a-x/TC022a-x.run.json` | `correr_x.sh` (exploratoria) | **1** (paso `entorno`; ver abajo) | 216,03 s | false |
| `evidence/TC022a-x-b/TC022a-x-b.run.json` | `correr_x_b.sh`, la misma con el paso `entorno` corregido | 0 | 231,73 s | false |
| `evidence/TC022a-y/TC022a-y.run.json` | `correr_y.sh` (exploratoria de hilos) | 0 | 301,79 s | false |

Cada paso quedó sellado línea por línea (`*.tsv`), la terminal grabada con asciinema y los lanzadores (fuera del repo en la Mac mini) copiados sin cambios en `lanzadores-macmini/`. La evidencia se commiteó en la Mac mini y llegó a la MacBook por `git bundle`; ahí comprobé los SHA-256 de las entradas, salidas y resultados de los cuatro recibos: todos coinciden.

## Declaraciones

- **Piloto antes del registro** (`piloto/`): 12 minutos de `lake build --no-cache Statements` en una copia limpia, cortado con `SIGINT`, 2 575 módulos. No comparé nada del piloto con la caché. Se borró.
- **Hilos:** `auto`. Lake corrió hasta 10 procesos `lean` a la vez (`recursos.csv`).
- **El paso `entorno` de TC022a no registró la versión de Lean:** `lean --version` y `lake --version` fallaron con «no default toolchain configured» porque la raíz del repo no tiene `lean-toolchain`. El paso salió con 0 igual (el último comando de la línea fue `ls`). La versión la dan el `lean-toolchain` de `lean-tc022a/` (entrada del recibo) y la cabecera de los `.olean`. En TC022a-x el mismo error sí dio código 1; por eso existe TC022a-x-b.
- **`evidence/TC022a/huella_diff.tsv` quedó mezclado.** El paso se llamaba `huella_diff`, así que `sellar.py` escribía su log en `huella_diff.tsv`, y el comando del paso escribía en el mismo archivo la lista de diferencias. El archivo del recibo es una mezcla de las dos cosas (su hash en el recibo es el del archivo mezclado). La lista completa, tal como quedó en la Mac mini (`~/Projects/tc022a-lean/huella_diff.tsv`, 20 líneas, SHA-256 `53033b6b…08f0`), se copió **después** en `posterior/huella_diff_completo.tsv`. No es parte de ningún recibo. FINDINGS F15.
- **El disco libre que mide `df` no sirve para medir lo que ocupó la prueba.** Bajó de 33,9 GB a 16,5 GB durante el build de B y después **subió** a 32,5 GB con B casi terminado: macOS liberó espacio por su cuenta (espacio purgeable). Lo que ocupó cada copia sale de `du` (paso `disco`).
- **Los `.setup.json` se excluyen de la comparación** (la entrada de Lake a `lean`, con rutas absolutas). La caché no trae ninguno: A tiene 12, de los módulos que compiló en la máquina (el ejecutable `cache` y `Statements`), y B tiene 8 691.

## Hipótesis

| Id | Qué | Predicción (confianza) | Observado | Veredicto |
|---|---|---|---|---|
| S | Copias limpias al empezar | PASS (0,95) | Los 9 paquetes de A y B en su commit, `git status --porcelain --ignored` vacío, 0 artefactos de build | PASS, como se predijo |
| H1 | Las dos compilan | Compilan (0,90) | A: `cache get` 0 (bajó 8 690 archivos en 50 s), `build Statements` 0. B: `build --no-cache` 0, 8 691 módulos «Built» en 3 523,6 s | Como se predijo |
| H2 | Mismo conjunto de `.olean` | Mismo (0,85) | 8 691 en cada copia (8 312 de mathlib, 378 de dependencias y `Statements`), ninguno solo en A ni solo en B | Como se predijo |
| H3a | `.olean`, `.olean.server`, `.olean.private` idénticos | Idénticos (**0,55**) | `.olean`: 8 691 de 8 691 iguales. `.olean.server`: 8 690 de 8 690 iguales. **`.olean.private`: 10 de 8 690 distintos** | **FALLA** |
| H3b | Demás artefactos idénticos | Idénticos (0,50) | `.c`, `.ir`, `.ir.sig` y sus `.hash`: todos iguales. **`.ilean`: 11 de 8 691 distintos** (los 10 de arriba y `Mathlib/Tactic/NormNum/Ineq`), con sus 11 `.ilean.hash`, y los 10 `.olean.private.hash` | **FALLA** |
| H4 | `#print axioms` (4 enunciados y 8 teoremas de Mathlib) | Misma salida (0,95) | Idéntica: los 12 dan `[propext, Classical.choice, Quot.sound]` en A y en B | Como se predijo |
| H5 | Huella del entorno completo | Misma huella (0,90) | **Distinta**: A tiene 771 134 constantes y B 771 140; 20 líneas difieren | **FALLA** |
| — | Si H3 falla, H5 sigue igual | 0,6 | H5 también falla | **FALLA** |
| F-A | Fechas de A | 0 anteriores (0,70) | 130 472 archivos, 0 anteriores al inicio de `cache get` (de 5,6 s a 95,6 s después) | Como se predijo |
| F-B | Fechas de B | 0 anteriores (0,97) | 139 048 archivos, 0 anteriores al inicio del build (de 6,1 s a 3 524,6 s después) | Como se predijo |
| C-vacía | B no usó caché | PASS (0,95) | `xdg-B` vacía, `B/.lake/cache` no existe; `~/.cache/mathlib` sigue con 17 721 archivos y el mismo más reciente | PASS |
| K0 | A contra A | PASS (0,99) | 0 distintos | PASS |
| K1 | Un byte cambiado y un `.ilean` borrado en un clon de A | PASS (0,95) | Marca solo `RiemannZeta.olean` (1 byte, posición 29 224) y solo `HurwitzZeta.ilean`; el `.olean` de A no cambió | PASS |

**9 de 13 como se predijo; fallaron H3a, H3b, H5 y la predicción condicional.** La corrida es válida (`corrida_valida: true`): todos los pasos necesarios y los controles pasaron.

### Cuántos y cuáles difieren

Todos en el paquete `mathlib`; ninguno en las dependencias ni en `Statements`. Ninguno cambia la cabecera (88 bytes).

| Módulo | `.olean.private` A → B | Qué cambia en la huella |
|---|---|---|
| `Algebra/Homology/BifunctorHomotopy` | 761 976 → 764 160 bytes (desde el byte 88) | La prueba de `HomologicalComplex.mapBifunctorMapHomotopy.comm₁` (mismo tipo, otro valor). El lema privado `…comm₁._abel_1_3` de A es `…_abel_1_4` en B, y B tiene además `…_simp_1_3` |
| `Algebra/MvPolynomial/Rename` | 777 864 → 779 536 (desde el 88) | La prueba de `MvPolynomial.coeff_killCompl`; B tiene un `…coeff_killCompl._simp_1_1` que A no tiene |
| `Computability/PartrecCode` | 1 671 720 → 1 675 688 (desde el 88) | La definición auxiliar `Nat.Partrec.Code.evaln_mono._f` (mismo tipo, otro valor); B tiene `…evaln_mono._simp_1_18` y `_simp_1_19` |
| `RingTheory/MvPolynomial/MonomialOrder` | 1 678 112 → 1 681 632 (desde el 88) | La prueba de `MonomialOrder.sPolynomial_decomposition`. Los lemas `_simp_1_2` y `_simp_1_3` de A son `_simp_1_4` y `_simp_1_5` en B (mismo tipo y valor), y B tiene `_simp_1_1` y otro `_simp_1_2` |
| `Analysis/Calculus/ContDiff/FaaDiBruno` | mismo tamaño, 27 bytes distintos | Nada |
| `Analysis/Calculus/IteratedDeriv/FaaDiBruno` | mismo tamaño, 1 575 bytes | Nada |
| `Analysis/Normed/Module/Alternating/Basic` | mismo tamaño, 27 bytes | Nada |
| `CategoryTheory/GuitartExact/VerticalComposition` | mismo tamaño, 9 bytes | Nada |
| `Data/WSeq/Basic` | mismo tamaño, 72 bytes | Nada |
| `Data/WSeq/Relation` | mismo tamaño, 431 bytes | Nada |

- En la huella, ningún teorema **público** cambia de tipo: los 4 que cambian (3 teoremas y una definición auxiliar `_f`) tienen el mismo hash de tipo y otro hash de valor. Todo lo que aparece o desaparece es privado y auxiliar. B tiene 6 constantes más que A.
- En los 6 módulos del mismo tamaño la huella no ve nada: mismas constantes, con los mismos hashes estructurales. **No medí qué cambia en esos bytes.** `Expr.hash` no mira todo (por ejemplo, creo que ignora los nombres de las variables ligadas), pero no lo comprobé.
- `NormNum/Ineq` solo cambia en el `.ilean`.

## Exploratorias: ¿caché o máquina? (TC022a-x, TC022a-x-b y TC022a-y)

Se volvió a elaborar cada uno de los 11 módulos con el mismo comando que usa Lake, desde B y con la salida en una carpeta temporal: 3 veces en TC022a-x, 3 en TC022a-x-b y una con `LEAN_NUM_THREADS` = 1, 2, 4, 16 y 64 en TC022a-y. Son **11 elaboraciones por módulo**. Más 4 módulos de control (6 veces cada uno).

| Id | Predicción (confianza) | Observado | Veredicto |
|---|---|---|---|
| X1 | Alguna repetición sale distinta entre sí o de B: el build no es determinista (0,6) | Las 11 × 6 = 66 repeticiones de x y x-b dan exactamente el `.olean.private` y el `.ilean` de B | **FALLA**: en la Mac mini es determinista |
| X2 | `.olean` público igual en todos los casos (0,9) | Igual a A y a B en las 15 × 6 repeticiones | Como se predijo |
| X3 | Los 4 controles, todo igual (0,9) | Todas las extensiones iguales a A y B, 6 de 6 veces | Como se predijo |
| X4 · medición | ¿Cuántas repeticiones dan lo de A? | **Ninguna**. De los 10 módulos con `.olean.private` distinto, ninguna repetición reproduce el de la caché | — |
| Y1 | Algún número de hilos cambia el resultado (0,55) | Con 1, 2, 4, 16 y 64 hilos, los 11 módulos dan lo mismo que B | **FALLA** |
| Y2 | Algún número de hilos reproduce lo de A (0,45) | Ninguno | Predije «sí» con 0,45: **FALLA** |
| Y3 | `.olean` público igual (0,9) | Igual | Como se predijo |

Lectura (sin probar): la diferencia no es azar de la Mac mini ni el número de hilos de `lean`. Lo que queda es algo del lado del CI de Mathlib: la plataforma (Linux x86_64), la carga, el orden en que Lake lanza los módulos u otra cosa. **No lo probé.** Lo siguiente sería elaborar esos módulos en Linux x86_64 (por ejemplo con OrbStack, que ya corre en la Mac mini, aunque sería arm64 salvo emulación, o en war con WSL).

## Medición: lo que costó

| | Valor |
|---|---|
| Build de B (`lake build --no-cache Statements`) | **3 523,6 s (58,7 min)**, 8 691 módulos. La suma de los tiempos por módulo que imprime Lake es 34 251 s (≈9,7 módulos a la vez en promedio). El más lento: `Mathlib.Algebra.Homology.LocalCohomology`, 101 s |
| Corrida completa de TC022a | 4 146 s (69 min); A (`cache get` y `build`) 1,6 min, control 2,6 min, comparación, axiomas y huellas unos 4,5 min |
| Memoria y carga durante B | Memoria libre mínima 46 %, swap sin cambios (84,69 MB todo el tiempo), hasta 10 procesos `lean` y 11,3 GB de RSS sumado, carga máxima 31,1 |
| Disco de B (`du`) | Artefactos de build: **12,5 GB** (mathlib 12,1 GB, de los que 1,9 GB son `.setup.json`; dependencias 0,35 GB) |
| Disco de A (`du`) | Artefactos: 7,1 GB (mathlib 6,8 GB). Caché comprimida bajada a `xdg-A`: 0,45 GB |
| Freno de disco (10 GB) | No saltó. El mínimo de `df` fue 16,5 GB (ver la declaración sobre `df`) |

**Estimación del registro frente a lo observado:** el piloto estimó de 2 a 4 h (cota de 5 h) y B tardó 59 min: los módulos de la segunda mitad no fueron más lentos que los del piloto. El disco de B estimado era de 9 a 11 GB y fue 12,5 GB.

## Qué quedó en la Mac mini

- `~/Projects/tc022a-lean/B`: Mathlib `0df444a` compilado desde la fuente (**13 GB**). Sirve para repetir TC022a-x y TC022a-y y como base sin caché para TC022b. Se borra con `rm -rf ~/Projects/tc022a-lean` si no se va a usar.
- `~/Projects/tc022a-lean/huella_{A,B}.sorted` (62 MB cada uno) y `huella_diff.tsv`: las huellas completas.
- `~/Projects/riemann-qa-evidence-tc022a` (192 MB): el clon del repo con la rama `tc022a` y su evidencia.
- `~/Projects/tc022a*-lanzar.{sh,log}`: los lanzadores (copiados aquí).
- Se borraron A (7,8 GB), la caché bajada (`xdg-A`), el clon de control K, el piloto y los bundles. `~/.cache/mathlib` y la copia de TC018 no se tocaron. El disco libre al terminar era de 40,2 GB (33,9 GB al empezar; ver la declaración sobre `df`).

## Videos

Hechos en la MacBook. Ninguno muestra el tiempo real; la duración real está en cada `.video.json`.

- `evidence/TC022a/video/TC022a.mp4`: la corrida registrada (4 146 s reales, 49,4 s de video). Hecho con `agg` y `ffmpeg` a mano: pausas recortadas a 0,005 s y 10 cuadros por segundo, para que la hora de build quepa en unos 40 s. **Sin GIF**: pesaba 28 MB con estas opciones, y 320 MB (GIF) más 63 MB (MP4) con las de `tools/video_cast.py` (pausa de 0,02 s), que borré. El comando exacto está en `TC022a.video.json`.
- `evidence/TC022a-x/video/TC022a-x.{gif,mp4}`, `evidence/TC022a-x-b/video/TC022a-x-b.{gif,mp4}` y `evidence/TC022a-y/video/TC022a-y.{gif,mp4}`: con `tools/video_cast.py` (1×, pausas a 1,5 s).

## Qué dice y qué NO dice

- **Dice:** para Mathlib `0df444a` con Lean v4.33.1, todo lo que un módulo exporta (`.olean` y `.olean.server`) y el código compilado (`.c`, `.ir`) de la caché oficial son idénticos byte a byte a lo que compila la Mac mini, y `#print axioms` de los enunciados de Alpöge y de 8 teoremas de Mathlib da lo mismo. Lo que difiere está en `.olean.private` de 10 módulos y en 11 `.ilean`: las pruebas de 4 declaraciones usan otros lemas auxiliares privados, y en la Mac mini ese resultado es reproducible.
- **No dice:**
  - Que las pruebas de la caché sean correctas. Aquí no corrió el kernel sobre la caché (`leanchecker`), ni sobre B. Que haya diferencias no quiere decir que una de las dos esté mal: los tipos son los mismos y son pruebas distintas del mismo enunciado. Tampoco quiere decir que estén bien.
  - Por qué difieren. Los hilos de `lean` y el azar de la Mac mini quedaron descartados; la plataforma y el CI no se probaron.
  - Que `Mathlib` declare algo falso con `platformIndependent := true`: esa opción dice que los artefactos se pueden usar en otra plataforma, no que salgan iguales al compilarlos ahí.
  - Nada sobre la prueba de Alpöge ni sobre RH. No cubre TC022b (un `.olean` sembrado en la caché local).
  - Los `.olean` de `Init`, `Std` y `Lean` vienen con el toolchain y no se compararon.
  - H5 usa un hash estructural no criptográfico.
  - Lo corrió una IA: no es una reproducción independiente.
