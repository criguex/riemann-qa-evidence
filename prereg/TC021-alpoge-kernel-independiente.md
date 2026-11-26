# Prueba TC021 · Prueba de Alpöge: replay en kernels independientes

Registrado el 2026-11-25, **antes de que exista el build completo** (B1 sigue en war). Las pruebas de humo de las herramientas, con un proyecto chico que solo usa Mathlib, están declaradas al final con sus tiempos y su RAM.
La versión legible está en [`features/alpoge/14-kernel-independiente.feature`](../features/alpoge/14-kernel-independiente.feature). Orden y comandos: [`docs/PLAN-fase-build.md`](../docs/PLAN-fase-build.md).

Uso de IA: lo diseña, lo escribe y lo va a correr un asistente de IA (Claude Code, Opus 5.5, subagente en la MacBook de Cristian, con ssh a la Mac mini y a war) a pedido de Cristian Guerra. **No es una reproducción independiente.**

## Qué se revisa

Que lo que demuestra `Main` lo acepten kernels que no son el que lo compiló. Se exporta con lean4export el cierre de los 5 teoremas de `Main` (cada constante de la que dependen, con su tipo y su valor) y se reproduce en tres revisores, más el `leanchecker --fresh` del propio Lean sobre los `.olean`. **Antes**, el control del brief: el kernel tiene que **rechazar** un export mutado.

## Las herramientas, y qué tan independientes son

| Revisor | Qué es | Lee | ¿Independiente del kernel de Lean? |
|---|---|---|---|
| L0 · `leanchecker --fresh Main` | El kernel C++ de Lean v4.33.1, desde un entorno vacío | Los `.olean` | No: es el mismo kernel que compiló. Sirve de referencia |
| L1 · `ReplayExport.lean` | El kernel C++ de Lean (`Environment.replay`), desde el export | El export, con el parser `Export.Parse` de lean4export | No: mismo kernel; cambia la entrada (export en vez de `.olean`) |
| N · nanoda (`nanoda_lib` `0da9f98`, v0.4.32) | Kernel escrito en Rust por otra persona | El export, con su propio parser | **Sí**, salvo que comparte la entrada: el export de lean4export |
| L4L · lean4lean `--import` (rama `arena-v4.33.0`, `f38a450`) | Kernel en Lean; su README dice que está «derivado directamente de la implementación C++ … no es realmente una implementación independiente» | El export, con **el mismo** `Export.Parse` que L1 y Comparator | Parcial: otro código, mismo diseño y mismo parser que L1 |

Lección del brief aplicada: no se cuentan «tres kernels». Hay **uno** independiente de verdad (nanoda) y uno parcial (lean4lean). con-leche y con-ron (Lean FRO, «Lean now ships with verified kernels», octubre de 2026) **no** se usan aquí: vienen con versiones de Lean posteriores a v4.33.1 y no comprobé si leen este export; además con-ron es una traducción de con-leche, así que tampoco serían dos independientes entre sí. Queda pendiente (TC021-c).

### Versiones para Lean v4.33.1

Ninguna herramienta tiene versión para v4.33.1 (el brief decía «solo hay rc2, 4.34.0 y 4.35.0»; en realidad hay tags `v4.33.0` de lean4export y Comparator, y la rama `arena-v4.33.0` de lean4lean). Se usa la de v4.33.0 y se cambia **solo** su `lean-toolchain` a `v4.33.1`: Lean rechaza un `.olean` de otro githash, así que una herramienta que lee los `.olean` de B1 tiene que estar compilada con el mismo Lean. lean4lean `arena-v4.33.0` trae Batteries `4488d40`, la misma que el manifiesto de Alpöge. nanoda no depende de la versión de Lean, sino del formato del export: lean4export v4.33.0 escribe el formato 3.1.0 y nanoda acepta de 3.1.0 a 3.2.0 (exclusivo). Todo se instala con `experiments/TC021/herramientas.sh`.

## Entradas fijadas

- El árbol de B1 en war (Lean `v4.33.1`, Mathlib `0df444a` de la caché, proyecto compilado desde la fuente). TC021 corre solo si B1 terminó con H1 y H2 en PASS.
- Las herramientas de arriba, compiladas **en war** con `herramientas.sh` (los SHA-256 de los binarios van al recibo). En la Mac mini quedan instaladas las mismas versiones para las pruebas de humo y para controles chicos.
- `mutate_export.py` de `scientific-qa-evidence` (`kernel_validation`, commit `d815cd9`, SHA-256 `6c8712ea…ac77`), copiado en `experiments/TC021/` con un único cambio: `--target` y `--wrong` (por defecto, los de antes).
- `mutar_export_flujo.py`: la misma mutación, leyendo el export en flujo. Hace falta porque `mutate_export.py` carga el export entero en memoria. Se verifica contra `mutate_export.py` en el export chico (registros iguales).
- `ReplayExport.lean` de `kernel_validation` (SHA-256 `1e8427a0…6b`), adaptado a v4.33.1 (`Environment.replay` en vez de `Kernel.Environment.replay`, que es de v4.34; se quitan `Quot.mk`, `Quot.lift` y `Quot.ind` del mapa, como hace Comparator) y leyendo el archivo en flujo.
- `KernelFixture.lean` (`target : 0 = 0 := rfl` y `wrong : True := True.intro`), el mismo del control original.
- Configuración de nanoda: axiomas permitidos `propext`, `Classical.choice` y `Quot.sound`, `unpermitted_axiom_hard_error: true`, extensiones `Nat` y `String`, `print_axioms: true`, 4 hilos.

## Pasos y predicciones

| Id | Qué | Predicción | Confianza |
|---|---|---|---|
| K0 | Control del fixture, en war: export de `target` y `wrong`, `mutate_export.py` (sin cambios de comportamiento), y la base y el mutante por N, L4L y L1 | Los tres **aceptan** la base y **rechazan** el mutante (N: código ≠ 0; L4L: «declaration type mismatch»; L1: `LEAN_KERNEL_REJECT … type mismatch`) | 0,95 |
| X | `lean4export Main -- <los 5 teoremas>` (el cierre) | Termina con 0. Tamaño: ver la estimación | 0,8 |
| K1 | Control en el export real: `mutar_export_flujo.py --target riemannHypothesis --wrong LFunction_ne_zero_of_half_lt_re` (mismo tipo de registro, otro tipo de teorema) | N, L4L y L1 **rechazan** el mutante con un error de tipo en `riemannHypothesis` | 0,9 |
| H1 | N sobre la base | Acepta (`Checked N declarations with no errors`) y sus axiomas impresos son los tres permitidos | 0,75 |
| H2 | L4L `--import` sobre la base | Acepta (`checked N declarations`) | 0,65 (tiempo y memoria; es el más lento de los tres en la prueba de humo) |
| H3 | L1 sobre la base | `LEAN_KERNEL_ACCEPT` | 0,8 |
| H4 | L0 `leanchecker --fresh Main` | Código 0 | 0,75 |
| R | Memoria | Ninguno muere por falta de memoria en WSL (30 GB visibles) | 0,6 |
| M | Medición | Tamaño del export, declaraciones que cuenta cada revisor, tiempo y RAM de cada paso. Se comparan con la cifra de terceros «nanoda revisó 1 484 729 declaraciones» (Waterloo), sin predicción | — |

Si K0 o K1 no responden (un kernel acepta un mutante), ese revisor no vale en esta corrida y se publica así. Si un revisor **rechaza** la base, es un hallazgo y se publica antes que nada, con el mensaje y la declaración; «rechazar no es refutar»: puede ser un límite del revisor (por ejemplo, una extensión que no soporta), y se investiga antes de concluir.

## Estimación (de las pruebas de humo, abajo)

- **Export:** en la Mac mini, el cierre de dos teoremas (52 688 declaraciones) pesó 362 MB, unos 6,9 KB por declaración; el entorno entero de `import Mathlib`, cortado a los 29 min, llevaba 664 810 declaraciones en 5,92 GB (8,9 KB por declaración). El cierre de los 5 teoremas de `Main` no se conoce hasta TC017 (paso M). **Si son 1,5 millones de declaraciones, el export pesa de 10 a 14 GB**; el entorno entero de `Main`, unos 20 GB. Comprimido con `zstd` (el NDJSON se repite mucho) se espera de 1 a 3 GB, que es lo que habría que llevar de war a la Mac mini.
- **No se lleva a la Mac mini.** La RAM de los tres revisores creció con el export: 0,74 GB (N), 0,74 GB (L4L) y 2,0 GB (L1) para 52 688 declaraciones. Lineal, para 1,5 millones son unos 20 GB **cada uno**: no caben en los 16 GB de la Mac mini compartida con otro agente. Por eso TC021 corre entero en war, uno detrás de otro.
- **Tiempo en war:** export de 30 a 90 min; N de 10 a 60 min (7,8 s en la prueba de humo, con 4 hilos); L4L de 1 a 4 h (47,6 s en la prueba de humo, un hilo); L1 de 1 a 2 h (96 s); L0 de 1 a 3 h (TC011 L2: 501 208 constantes en 652 s). Total: **de 4 a 10 h**, más los controles.
- **Disco en war:** el export (10 a 20 GB) más la base y el mutante del control K1 (dos copias más del mismo tamaño): **hasta 60 GB**. Se borran la base y el mutante normalizados al terminar K1 (sus SHA-256 quedan en el recibo); el export original se guarda comprimido.

## Reglas

- Orden: K0, X, K1, H1, H2, H3, H4. K1 va **antes** de las bases: un kernel que acepta el mutante no puede contar como aceptación.
- Cada revisor con `/usr/bin/time -v` y `timeout` (24 h para L4L y L0, 12 h para los demás). Un `timeout` es INFRA, no veredicto.
- Antes de cada paso se mira la RAM libre de WSL; si hay menos de 3 GB libres, se espera.
- Si algo se cae, se repite con otro id y se declara. Las predicciones no se ajustan después de ver resultados.

## Qué NO dice

- Que la prueba sea correcta en un sentido matemático: dice que los revisores aceptan el cierre exportado de los 5 teoremas. Lo que no está en el cierre (código que `Main` no usa) no se revisa aquí; eso es TC017 y TC020.
- Que nanoda, lean4lean o el kernel de Lean sean correctos. Si los tres aceptan, un error tendría que estar en los tres, o en el export que comparten N, L4L y L1 (L0 lee los `.olean` directamente).
- Que los enunciados digan lo que deben (TC018 y TC019).
- Lo corre una IA: no es una reproducción independiente.

## Ya visto antes de registrar (pruebas de humo en la Mac mini, no son corridas registradas)

Mac mini (M2 Pro, 10 núcleos, 16 GB, macOS 26.2), `LEAN_NUM_THREADS=4`, con otro agente usando la máquina. Proyecto `~/Projects/fase-build-humo/proyecto` (clon APFS de `~/Projects/tc022a-lean/B`, Mathlib `0df444a` compilado desde la fuente), módulo `Humo`: `import Statements`, `humo_rh_iff : RiemannZetaZerosOnLine ↔ RiemannHypothesis := Iff.rfl` y `humo_zeta_dos : riemannZeta 2 = π² / 6 := riemannZeta_two`. Script: `experiments/TC021/humo_macmini.sh`. Tiempo de pared y RSS máximo (`/usr/bin/time -l`):

| Paso | Resultado | Tiempo | RSS máx. |
|---|---|---|---|
| Export del fixture (`target`, `wrong`) | 212 registros, 12 437 bytes | 2,5 s | 0,91 GB |
| Export de `Humo` (2 teoremas y su cierre) | 6 716 216 líneas, 362 MB, 52 688 declaraciones | 148,8 s | 5,17 GB |
| `mutate_export.py` (fixture) | `MUTATED_TYPE_MISMATCH` | 0,3 s | 0,02 GB |
| `mutate_export.py --target humo_rh_iff --wrong humo_zeta_dos` | `MUTATED_TYPE_MISMATCH` | 273,7 s | 4,80 GB |
| `mutar_export_flujo.py`, lo mismo | Registros iguales a los de `mutate_export.py` en base y mutante (fixture y `Humo`) | 79,9 s (con la comparación) | 0,09 GB |
| N, fixture base / mutante | Acepta (18 declaraciones) / **rechaza**: código 101, `assertion failed: self.def_eq(u, v)` | 0,4 s / 0,0 s | 0,003 GB |
| L4L, fixture base / mutante | Acepta (9) / **rechaza**: código 1, «declaration type mismatch» (con avisos `PANIC … invalid environment extension` al imprimir) | 4,1 s / 0,2 s | 0,06 GB |
| L1, fixture base / mutante | `LEAN_KERNEL_ACCEPT` / **`LEAN_KERNEL_REJECT`**, código 2 | 7,8 s / 1,7 s | 1,31 GB |
| N, `Humo` base / mutante | Acepta (54 722 declaraciones; axiomas: los tres) / **rechaza**, código 101 | 7,8 s / 7,8 s | 0,74 GB |
| L4L, `Humo` base / mutante | Acepta (52 685) / **rechaza**, código 1 | 47,6 s / 47,6 s | 0,74 GB |
| L1, `Humo` base / mutante | Acepta / **rechaza**, código 2 | 96,3 s / 95,6 s | 2,02 GB |
| Export de **todo** el entorno de `Statements` (`import Mathlib`) | Cortado por mí a los 29 min (la Mac mini empezó a usar swap): 5,92 GB y 664 810 declaraciones escritas | > 29 min | 6,4 GB |

Notas de la prueba de humo:
- La primera versión de `ReplayExport.lean` no compiló con v4.33.1 (API de v4.34) y el paso dio código 1 en los cuatro casos; se adaptó y se volvió a correr (las filas L1 son de la versión adaptada).
- N y L4L cuentan distinto las mismas declaraciones (54 722 y 52 685).
- `herramientas.sh` se probó entero en una carpeta nueva de la Mac mini: dio binarios idénticos byte a byte (lean4export, comparator, lean4lean y `axiomas-entorno`) a los instalados a mano, salvo `nanoda_bin`, que no sale igual entre dos compilaciones de Rust en carpetas distintas.
- No exporté ni revisé nada del árbol de Alpöge.
