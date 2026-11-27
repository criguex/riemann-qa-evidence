# TC022a-L · Resultados: los 11 módulos de TC022a elaborados en Linux x86_64

Registro previo: [prereg/TC022a-L-linux.md](../../prereg/TC022a-L-linux.md), commit `c76a060`, con los escenarios (`features/alpoge/10-cache-de-mathlib.feature`, CA-ALP10.11 a 10.14) y los scripts de esta carpeta, antes de correr.

Uso de IA: lo diseñó, lo escribió y lo corrió un asistente de IA (Claude Code, Opus 5.5, como subagente en la MacBook de Cristian) a pedido de Cristian Guerra. **No es una reproducción independiente.**

## En una línea

**Linux x86_64 da lo mismo que la Mac mini, no lo que trae la caché.** Los 11 módulos, en las 2 repeticiones, sacan exactamente el `.olean.private` y el `.ilean` del build de la Mac mini de TC022a. La diferencia con la caché **no es de plataforma**: es algo del lado de cómo se armó la caché. Y Lake ve en guerra las mismas entradas que en el CI (el `depHash` de la traza coincide en los 12 módulos), así que tampoco son las opciones ni las fuentes que Lake registra. **L1 falló** (predije «igual a la caché» con 0,55); todo lo demás salió como se predijo.

## Dónde y con qué corrió

guerra (Windows con WSL2, Ubuntu 24.04.5, kernel `6.18.54.1-microsoft-standard-WSL2`, Intel i7-12650H, 16 hilos, WSL con 7,6 GB de RAM, páginas de 4 KB, glibc 2.39). Lean `v4.33.1` de elan (`x86_64-unknown-linux-gnu`, commit `819816b2e0a3…`, el mismo de la cabecera de los `.olean` de TC022a), Lake `5.0.0-src+819816b`. Mathlib `0df444a360ea…` y los otros 8 paquetes del manifiesto de TC022a, en clones de profundidad 1. Python 3.12.3.

| Recibo | Qué corre | Código | Duración | `cambios_sin_commit` |
|---|---|---|---|---|
| `evidence/TC022a-L/TC022a-L.run.json` | `script -q -e -T … -c "bash experiments/TC022a-L/correr.sh evidence/TC022a-L"` | 0 | 524,79 s (8,7 min) | false |

Se lanzó como tarea programada de Windows (`TC022a-L`: `conhost.exe --headless wsl.exe -u cris -e bash -l ~/tc022al/lanzar_guerra.sh TC022a-L tc022a-linux`, `ExecutionTimeLimit` 0, sesión interactiva de `criguex`; `LastTaskResult` 0) sobre un clon del `git bundle` de la rama, en el commit del registro previo. La tarea se borró al terminar. Los 9 pasos dieron 0 (`codigos.txt`). La evidencia se trajo a la MacBook en un `tar`; ahí comprobé los SHA-256 de las entradas, las salidas y los 9 resultados del recibo: todos coinciden. Una sola corrida, sin repeticiones.

## Declaraciones

- **Ensayos antes del registro** (declarados en él): instalación de elan y Lean, clones de profundidad 1, `cache get` de `Mathlib.Logic.Basic`, un build con Lake de ese módulo (igual a la caché, que es lo esperado: era idéntico en TC022a) y `correr.sh` entero con otros dos módulos. Se borraron antes de la corrida.
- **Caché parcial:** `lake exe cache get` con los 12 módulos bajó 2 376 archivos (su cierre de imports: 2 129 `.olean` de Mathlib), no la caché entera, porque el disco de guerra es escaso. C0 muestra que, para los 12 módulos, es la misma que bajó la Mac mini.
- **Sin asciinema en guerra:** la terminal se grabó con `script -T` (como B0) y el video se hizo en la MacBook con `tools/video_terminal.py`.
- **El primer build tardó 115,5 s** (`BifunctorHomotopy`, r1; la r2 tardó 11,4 s): es la primera lectura de los 1 159 `.olean` de su cierre desde un disco frío. No cambia nada del resultado.
- **`hashes_copias.sha256` y `verificar.py` (FINDINGS F21):** por su extensión, el chequeo 1 lo lee como lista a comprobar, y las copias que lista se borraron en guerra: dio FALLA con 564 «falta». Se declaró en `experiments/G2/listas-ajenas.tsv` (origen: guerra, copias borradas) y ahora esos archivos dan aviso. El archivo del recibo no se tocó.
- **«Replayed»** en `reelaborar.json` cuenta las líneas del log que lo dicen; no es el número de trabajos de Lake.

## Hipótesis

| Id | Qué | Predicción (confianza) | Observado | Veredicto |
|---|---|---|---|---|
| C0 · control | La caché bajada en Linux es la de la Mac mini (12 módulos × 6 extensiones) | Igual (0,95) | Igual en las 72 | PASS |
| V · control | 24 repeticiones válidas y caché restaurada | PASS (0,9) | Las 24 con código 0, una sola línea «Built» (la del módulo), sin descargas, salidas posteriores al borrado; la caché quedó restaurada en los 12 | PASS |
| K · control | `Algebra/Homology/Bifunctor` igual a la caché y a la Mac mini | Igual (0,9) | Igual en las 6 extensiones, 2 de 2 veces | PASS |
| P | Lo que era igual en TC022a sigue igual | Igual (0,9) | `.olean`, `.olean.server`, `.c`, `.ir` de los 11 (y el `.olean.private` de `NormNum/Ineq`) iguales a las dos, en cada repetición | Como se predijo |
| D | Linux es determinista | Igual (0,85) | Las 2 repeticiones de cada módulo dan lo mismo en las 6 extensiones | Como se predijo |
| T | El `depHash` de la traza de Lake es el de la caché | Igual en los 12 (0,85) | Igual en los 12, en las 2 repeticiones | Como se predijo |
| **L1** | Las 21 extensiones distintas de TC022a, elaboradas en Linux | **= caché (0,55)**; = Mac mini (0,25); otra cosa (0,20) | **= Mac mini** en los 11 módulos, 42 de 42 comparaciones (21 extensiones × 2 repeticiones) | **FALLA** |
| M | C: no baja de 8 GB libres; el freno no salta | Sí (0,8) | Mínimo 9,63 GB; el freno no saltó | Como se predijo |
| M | La corrida tarda menos de 60 min | Sí (0,85) | 8,7 min | Como se predijo |

**8 de 9 como se predijo; falló L1.** La corrida es válida: C0, V y K pasan.

### Módulo por módulo

SHA-256 (12 primeros caracteres) de la caché (A, la misma en la Mac mini y en Linux), del build de la Mac mini (B) y de las 2 repeticiones en Linux. Tabla entera en `evidence/TC022a-L/tabla.tsv`.

| Módulo | Extensión | Caché | Mac mini | Linux r1 = r2 | Resultado |
|---|---|---|---|---|---|
| `Algebra/Homology/BifunctorHomotopy` | `.olean.private` | `a245d6b89f9d` | `93f3683a72a1` | `93f3683a72a1` | = Mac mini |
| | `.ilean` | `f0af46e7bc25` | `89f1620bdfa1` | `89f1620bdfa1` | = Mac mini |
| `Algebra/MvPolynomial/Rename` | `.olean.private` | `8115285b1f4d` | `dfea7ec24c5f` | `dfea7ec24c5f` | = Mac mini |
| | `.ilean` | `c72110016238` | `f9eb8c46c369` | `f9eb8c46c369` | = Mac mini |
| `Analysis/Calculus/ContDiff/FaaDiBruno` | `.olean.private` | `9cc71d78c3ee` | `e46e4bd4327b` | `e46e4bd4327b` | = Mac mini |
| | `.ilean` | `10b70a85274c` | `fd62916a0098` | `fd62916a0098` | = Mac mini |
| `Analysis/Calculus/IteratedDeriv/FaaDiBruno` | `.olean.private` | `23b80dea2b63` | `523e770d7a52` | `523e770d7a52` | = Mac mini |
| | `.ilean` | `92b2ffb57c07` | `29becad153e6` | `29becad153e6` | = Mac mini |
| `Analysis/Normed/Module/Alternating/Basic` | `.olean.private` | `19515ce39aca` | `c5c1f18c1299` | `c5c1f18c1299` | = Mac mini |
| | `.ilean` | `8623ff254daf` | `db1d2b08161a` | `db1d2b08161a` | = Mac mini |
| `CategoryTheory/GuitartExact/VerticalComposition` | `.olean.private` | `4671264b88b0` | `62ca460f91df` | `62ca460f91df` | = Mac mini |
| | `.ilean` | `75e3b335626d` | `43e6567ae87b` | `43e6567ae87b` | = Mac mini |
| `Computability/PartrecCode` | `.olean.private` | `46cf5d26562e` | `1a1f4740233b` | `1a1f4740233b` | = Mac mini |
| | `.ilean` | `691f0d8f8d87` | `1ada98e8f2ef` | `1ada98e8f2ef` | = Mac mini |
| `Data/WSeq/Basic` | `.olean.private` | `525d80b25dc4` | `c9e41e9bd7fb` | `c9e41e9bd7fb` | = Mac mini |
| | `.ilean` | `b542168a5db9` | `c24f06ad3b5d` | `c24f06ad3b5d` | = Mac mini |
| `Data/WSeq/Relation` | `.olean.private` | `9fee08ed99e6` | `5d930dcb8975` | `5d930dcb8975` | = Mac mini |
| | `.ilean` | `856835c7d8ea` | `3b27e33271fc` | `3b27e33271fc` | = Mac mini |
| `RingTheory/MvPolynomial/MonomialOrder` | `.olean.private` | `1970ebfca3a7` | `cc1aa82b6025` | `cc1aa82b6025` | = Mac mini |
| | `.ilean` | `a31b60674fa6` | `0733ef090559` | `0733ef090559` | = Mac mini |
| `Tactic/NormNum/Ineq` | `.ilean` | `37053633dd82` | `040f88d61796` | `040f88d61796` | = Mac mini |
| `Algebra/Homology/Bifunctor` (control) | las 6 | (iguales entre sí) | igual a la caché | igual a las dos | igual |

Los 4 módulos cuyo cierre de imports incluye otro de los distintos (`ContDiff/FaaDiBruno`, `IteratedDeriv/FaaDiBruno`, `WSeq/Relation`, `MonomialOrder`; ninguno con `import all`) se elaboraron aquí sobre las dependencias de la caché y en la Mac mini sobre las de B. Dan lo mismo que la Mac mini igual: en estos módulos, la parte privada de las dependencias no cambia el resultado.

## Lo que esto dice, con la regla del registro

- **Los 11 «= Mac mini»: no es la plataforma.** Con el mismo Lean, las mismas fuentes y la misma caché de dependencias, macOS arm64 (Mac mini) y Linux x86_64 (guerra) dan byte a byte lo mismo; la caché oficial da otra cosa. El binario de `lean`, los `.olean` del toolchain, la `libc`, el tamaño de página y el asignador de memoria quedan descartados como causa, para estos 11 módulos.
- **T dice que Lake ve las mismas entradas que en el CI:** el `depHash` que guarda la caché en cada `.trace` (calculado donde se compiló la caché) es el que calcula Lake en guerra, en los 12. Eso cubre la versión de Lean, el hash de la fuente, las opciones `-D…` que Lake pasa a `lean` y los artefactos importados. Lo que lo explique tiene que estar fuera de lo que Lake registra.
- Lo que queda, **sin probar**: cómo arma el CI la caché. Por ejemplo, que esos artefactos vengan de un build con otro binario de `lean` del mismo nombre de versión, con variables de entorno u opciones que no entran en la traza (`--wfail`, `-K…`, `LEAN_…`), en condiciones que cambien la numeración (carga, orden), o que se hayan subido desde otra corrida. Las exploratorias de la Mac mini ya descartaron los hilos de `lean` y el azar de la máquina, y el build completo de B (con 10 procesos a la vez y carga 31) también dio B.

## Medición: lo que costó

| | Valor |
|---|---|
| Corrida entera | **524,8 s (8,7 min)**: `preparar` 18,9 s, `cache_get` 243,4 s (compilar el ejecutable `cache` y bajar y descomprimir 2 376 archivos), `reelaborar` 246,5 s, el resto menos de 2 s |
| Cada elaboración (r1 / r2) | De 2,5 s (`VerticalComposition`) a 15,6 s (`ContDiff/FaaDiBruno`); el primer build, 115,5 s (disco frío) |
| Memoria | Memoria disponible de WSL mínima 6,50 GB de 7,6; el `lean` más grande, 1,27 GB de RSS |
| Disco del proyecto (`du`) | 2,79 GB en total: los artefactos de Mathlib 2,11 GB, la caché comprimida 0,16 GB, las copias 0,08 GB, las fuentes de mathlib 0,15 GB |
| Disco libre de C: | 13,18 GB al empezar la corrida, **mínimo 9,63 GB**, 10,10 GB al terminar. El freno (4 GB) no saltó |
| Lo que quedó gastado en C: | El disco de WSL no se encoge: `ext4.vhdx` pasó de 12,34 GB (antes de este trabajo) a 17,14 GB, y C: de 15,26 GB libres a 10,27 GB (toolchain, ensayos y corrida). Dentro de WSL quedaron ≈ 7 GB libres para reusar, después de borrar todo |

## Qué quedó en guerra

- Se borraron: el proyecto (`~/tc022al/w`: fuentes, caché, copias), el clon del repo, el bundle, los archivos de paso en `C:\Users\criguex` y la tarea programada `TC022a-L`. El toolchain v4.33.1 se desinstaló (`elan toolchain uninstall`); quedó elan (14 MB, sin toolchains).
- Quedan, en `~/tc022al` (312 KB): `lanzar_guerra.sh`, `instalar-elan.log`, `TC022a-L.lanzador.log`, `TC022a-L.hecho` y `repetir/` con los 6 scripts, `reelaborar.json`, `veredictos.json`, `tabla.tsv` y `hashes_copias.sha256` (los SHA-256 de las 564 copias de la caché y de las repeticiones). Con eso se puede repetir sin Mathlib: hay que volver a instalar Lean v4.33.1.
- No se tocó nada de `predictor-debugger`, `sqe-prueba-linux`, `run_r1_linux.sh`, `tc024`, `tc025` ni `node`.

## Video

`evidence/TC022a-L/video/TC022a-L.mp4` (y `.gif` y `.cast`), hecho en la MacBook con `tools/video_terminal.py` desde la grabación de `script -T`: **5× y con pausas recortadas a 1,5 s**, 18 s de video para 524,8 s reales. No muestra el tiempo real; los datos están en `TC022a-L.video.json`.

## Qué dice y qué NO dice

- **Dice:** para Mathlib `0df444a` con Lean v4.33.1, los 10 `.olean.private` y los 11 `.ilean` que en TC022a difieren entre la caché oficial y la Mac mini salen en Linux x86_64 (guerra, WSL2) iguales a los de la Mac mini, byte a byte y de forma reproducible, y distintos de la caché. Con el mismo `depHash` de Lake que la caché.
- **No dice:**
  - Qué hace distinto el CI de Mathlib. Solo descarta la plataforma (macOS arm64 frente a Linux x86_64) y lo que Lake registra en la traza.
  - Que la caché esté mal o bien. No se corrió el kernel. Los tipos públicos eran iguales (TC022a); son pruebas distintas de los mismos enunciados.
  - Que valga para otros módulos u otras versiones de Mathlib: se miraron estos 12.
  - WSL no es una Linux nativa (el kernel es de Microsoft). Para Lean es Linux x86_64, pero no se comparó con una máquina nativa.
  - Elaborar un módulo solo, sobre la caché, no reproduce un build completo del CI.
  - Nada sobre la prueba de Alpöge ni sobre RH.
  - Lo corrió una IA: no es una reproducción independiente.
