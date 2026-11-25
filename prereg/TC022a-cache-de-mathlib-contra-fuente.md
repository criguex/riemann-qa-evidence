# Prueba TC022a · ¿La caché oficial de Mathlib es igual a compilar Mathlib desde la fuente?

Registrado el 2026-11-25, después de un piloto corto (que se declara abajo) y antes de la corrida registrada. Es la primera parte de TC022, «caché envenenada» ([`docs/BRIEF-fase-build-alpoge.md`](../docs/BRIEF-fase-build-alpoge.md)).
La versión legible está en [`features/alpoge/10-cache-de-mathlib.feature`](../features/alpoge/10-cache-de-mathlib.feature).

Uso de IA: lo diseña, lo escribe y lo corre un asistente de IA (Claude Code, Opus 5.5, como subagente en la MacBook de Cristian) a pedido de Cristian Guerra. Las predicciones salen del razonamiento del asistente. **No es una reproducción independiente.**

## Por qué

TC018 y TC023 usaron los `.olean` de Mathlib que baja `lake exe cache get`: archivos compilados en el CI de Mathlib (Linux x86_64) y servidos desde `lakecache.blob.core.windows.net`. Nadie en este repo los compiló. `#print axioms` y el kernel leen lo que dicen esos `.olean`; si la caché trajera algo distinto de lo que sale de la fuente, todo lo que se apoya en ella heredaría la diferencia. Aquí se compara la caché con un build de Mathlib desde la fuente, en la misma máquina, con el mismo toolchain.

## Entradas fijadas

- **Máquina:** Mac mini de Cristian (Apple M2 Pro, 10 núcleos, 16 GB, macOS 26.2, arm64). La caché sale de Linux x86_64: la comparación es **entre plataformas** a la vez que entre caché y fuente.
- Lean `v4.33.1` (toolchain de elan, el mismo binario para A y B), Mathlib `0df444a360eaa60ab8c11dca51a86af692955474` y los 9 paquetes del `lake-manifest.json` de `lean-alpoge/` (TC018), en sus mismos commits.
- Proyecto `lean-tc022a/`: `Statements.lean` y `lean-toolchain` copiados byte a byte de `lean-alpoge/`, el mismo `lake-manifest.json` (solo cambia el campo `name`) y las mismas `leanOptions`. Un solo objetivo: `Statements` (que hace `import Mathlib`).
- **Fuentes de las dos copias:** los checkouts de git de `~/Projects/riemann-qa-evidence-tc018/lean-alpoge/.lake/packages`, clonados con `cp -cR` (copia APFS) y limpiados con `git clean -ffdxq`, que borra `.lake/` y todo lo no versionado o ignorado. El paso `fuentes_*_antes` exige que cada paquete esté en el commit del manifiesto, que `git status --porcelain --ignored` salga vacío y que no haya **ningún** artefacto de build (`.olean`, `.ilean`, `.c`, `.ir`…) en la copia.
- **Copia A (caché oficial):** `~/Projects/tc022a-lean/A`. `lake exe cache get` con `XDG_CACHE_HOME` apuntando a una carpeta vacía (`xdg-A`), así que **baja de nuevo** toda la caché del servidor oficial y no usa la de `~/.cache/mathlib` que dejó TC018. Después `lake build Statements` (solo compila `Statements`).
- **Copia B (desde la fuente):** `~/Projects/tc022a-lean/B`. `lake build --no-cache Statements` con `XDG_CACHE_HOME` y `MATHLIB_CACHE_DIR` en una carpeta vacía (`xdg-B`), `LAKE_CACHE_DIR=` (vacía: desactiva la caché del sistema de Lake), `LAKE_NO_CACHE=1` y `LAKE_ARTIFACT_CACHE=false`. Nunca se llama a `cache`. Las dos copias corren con `env -i` y solo `HOME`, `PATH`, `LANG`, `USER` más esas variables.
- **Hilos:** `auto` (lo que decide Lake). En el piloto Lake corrió hasta 10 procesos `lean` a la vez, la memoria libre no bajó del 60 % y el swap no creció. Si el freno de disco salta o la corrida se cae por memoria, se repite como `TC022a-b` con `LEAN_NUM_THREADS` más bajo y se declara.
- **Freno:** cada 30 s se mide el disco; si baja de **10 GB libres**, `SIGINT` a `lake` y se anota en `freno.txt`.
- Cada paso va sellado línea por línea con `experiments/B0/sellar.py`, la corrida entera dentro de `tools/evidencia.py` y la terminal grabada con asciinema.

## Qué se compara

`experiments/TC022a/comparar.py` recorre `lib/lean` e `ir` del `.lake/build` de cada paquete y del proyecto, en A y en B, y compara cada archivo por SHA-256 (clave: paquete + ruta relativa). Se excluyen, y se cuentan aparte: los `.trace` y `.log.json` (log y entradas del build), los `.setup.json` (la entrada que Lake le pasa a `lean`, con rutas absolutas), y lo que deja la compilación del ejecutable `cache` en A (módulos `Cache.*` de mathlib, `.o`, `.rsp`). Para cada `.olean` distinto mide tamaños, si cambia la cabecera (88 bytes: marca, versión, githash y dirección base) y el primer byte distinto.

## Hipótesis

| Id | Qué | Predicción | Confianza | Regla |
|---|---|---|---|---|
| S | Las dos copias arrancan limpias | PASS | 0,95 | `fuentes_A_antes` y `fuentes_B_antes` con código 0 |
| H1 | Las dos compilan | A: `cache get` y `build` con 0; B: `build --no-cache` con 0 | 0,90 | Códigos de salida |
| H2 | Mismo conjunto de módulos | El conjunto de `.olean` es el mismo en A y en B (sin contar `Cache.*`) | 0,85 | Ninguno «solo en A» ni «solo en B» |
| H3a | `.olean`, `.olean.server` y `.olean.private` | **Idénticos byte a byte** | **0,55** | 0 distintos. Si no, se publica cuántos difieren, en qué paquetes y en qué parte del archivo |
| H3b | Los demás artefactos comparados (`.ilean`, `.c`, `.ir`, `.ir.sig`, `.hash`…) | Idénticos byte a byte | 0,50 | 0 distintos, por extensión |
| H4 | `#print axioms` de los 4 enunciados de `Statements` y de 8 teoremas de Mathlib (`Axiomas.lean`) | Misma salida en A y en B | 0,95 | Texto idéntico y código 0 en los dos |
| H5 | Huella del entorno completo (`Huella.lean`: nombre, tipo de declaración, universos y hash estructural del tipo y del valor de **cada** constante de `import Mathlib` + `Statements`) | Misma huella | 0,90 | SHA-256 igual de la lista ordenada |
| F-A | Fechas de los artefactos de A | Ninguno anterior al inicio de `cache get` | 0,70 | `fechas_A` |
| F-B | Fechas de los artefactos de B | Ninguno anterior al inicio del build: todo se compiló en esta corrida | 0,97 | `fechas_B` |
| C-vacía | B no usó ninguna caché | `xdg-B` sigue vacía al final | 0,95 | Paso `caches` |
| K0 | Control: A contra A | 0 distintos | 0,99 | `control.py` |
| K1 | Control: en un clon de A se cambia **un** byte de `Mathlib/NumberTheory/LSeries/RiemannZeta.olean` y se borra `HurwitzZeta.ilean` | El comparador marca exactamente ese `.olean` (1 byte, en esa posición) y ese `.ilean`, y nada más; el `.olean` de A no cambia | 0,95 | `control.py` |
| M · medición | Tiempo de `build_B`, módulos compilados, disco de A y de B, RAM y carga | Sin predicción de veredicto; estimación abajo | — | Se publica tal cual |

### Por qué 0,55 en H3a

A favor de «idénticos»: el `lakefile.lean` de Mathlib declara `platformIndependent := true` («Mathlib oleans are built on Linux CI and used across platforms»), las dos plataformas son de 64 bits y little-endian, la cabecera lleva el mismo githash de Lean y una dirección base que sale del nombre del módulo, y el CI compila con las mismas opciones (`lake build -q --iofail Mathlib …`). En contra: Lean 4 elabora en paralelo y no sé si el orden de las entradas de las extensiones del entorno o los nombres auxiliares quedan fijos con cualquier orden de hilos; no sé si algún dato depende de la plataforma o de la ruta. Si salen distintos, predigo (con menos confianza, 0,6) que H5 sigue igual: diferencias de forma, no de contenido.

## Estimación (del piloto, conservadora)

- **Tiempo de B:** el piloto compiló 2 575 módulos en 12,2 min (los primeros, los más livianos). El build completo son unos 8 700. Con el resto a 1 módulo/s serían 1,7 h más; con 0,6 módulos/s, 2,8 h. **Estimo de 2 a 4 h; cota conservadora, 5 h.**
- **Disco:** el piloto ocupó 3,1 GB para esos 2 575 módulos (mathlib: 2,74 GB, de ellos ~0,28 MB por módulo en `.setup.json`). Proyectado: **B ≈ 9 a 11 GB**. A ≈ 6,9 GB de artefactos (lo que ocupa hoy la copia de TC018) más ~0,9 GB de caché comprimida en `xdg-A`. Total ≈ 17 a 19 GB sobre 34 GB libres: quedan ~15 GB, por encima del freno de 10 GB.

## Reglas

- **Ningún paso se salta porque otro falle.** El resumen (`resumen.py`) sale con 0 si la corrida vale como medición (pasos necesarios con 0 y control K0 y K1 en PASS) y con 1 si no. Si se cumplió cada predicción lo dice el campo `todo_como_se_predijo`, no el código de salida.
- Si una corrida sale mal, se repite con otro id (`TC022a-b`, …) y se declara. **Ningún archivo de un recibo se mueve** (FINDINGS F9). Las predicciones no se ajustan después de ver resultados.
- Si H3a falla, el análisis de en qué difieren los `.olean` más allá de lo que mide `comparar.py` es **exploratorio, sin predicción**, y se marca así.

## Qué NO dice

- **Nada sobre la prueba de Alpöge** ni sobre RH: aquí no se compila `Main`.
- Si A y B salen idénticos, dice que **esta** caché, para **este** commit, hoy, es lo que da la fuente en esta máquina. No dice que el servidor no pueda servir otra cosa mañana ni para otro commit, ni cubre el ataque de TC022b (un `.olean` sembrado en la caché local).
- Compilar desde la fuente confía en el mismo binario de Lean v4.33.1 (bajado por elan) y en sus `.olean` de `Init`, `Std` y `Lean`, que vienen precompilados con el toolchain y no se comparan.
- Las fuentes de A y B son clones de los checkouts de git de TC018: se comprueba commit y árbol limpio, no se vuelve a clonar de GitHub.
- H5 usa un hash estructural de 32 bits por expresión, no criptográfico.
- Lo corre una IA: no es una reproducción independiente.

## Ya visto antes de registrar (se declara)

- **Piloto** (`experiments/TC022a/piloto/`): una copia limpia, armada igual que B, corrió `lake build --no-cache Statements` 12 minutos y se cortó con `SIGINT`. Compiló 2 575 módulos sin errores y midió ritmo, RAM, carga y disco. **No comparé ningún archivo del piloto con la caché** y se borró después.
- En la copia de TC018 (caché): 8 322 `.olean` en mathlib (8 312 más 10 `Cache.*`), 378 en las dependencias, 8 690 archivos en la descarga de la caché, la cabecera de un `.olean` (`olean`, versión, `4.33.1`, githash `819816b2…`, dirección base) y el `lakefile.lean` de Mathlib (`platformIndependent := true`, `restoreAllArtifacts := true`, ProofWidgets con `errorOnBuild` si tiene que recompilar su JS).
- Probé `Huella.lean` contra la copia de TC018: corre y da 771 134 constantes. Probé los nombres de `Axiomas.lean` con `#check` (no con `#print axioms`) contra esa misma copia.
- No he compilado ningún `.olean` de Mathlib desde la fuente que se pueda comparar, ni he visto ninguna comparación.
