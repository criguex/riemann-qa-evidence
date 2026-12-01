# TC019 · Resultados: TC019-a (trampas, Mac mini) y TC019-b / TC019-b2 (contra `Main`, war, sin veredicto)

**TC019-b no tiene veredicto todavía.** En war, Comparator no pudo con `Main`: TC019-b no llegó a correrlo (un error de mi script, F25) y en TC019-b2 la base se quedó sin memoria a mitad del export (abajo). Lo que sigue más abajo es TC019-a.

## TC019-b y TC019-b2 (war, 30-nov)

| Recibo | Qué pasó | Código | Duración |
|---|---|---|---|
| `evidence/TC019-b/` | Las 8 corridas salieron con 2 en 0,00 s: el prefijo de `systemd-run` llevaba `-E PATH=$PATH` sin comillas y el PATH de WSL trae `Program Files (x86)`. Comparator no corrió (FINDINGS F25) | 0 | 176 s |
| `evidence/TC019-b2/` | `base` exportó 23,04 GB del cierre de `Main` en ~2 h, llenó el swap (64 GB) y quedó sin avanzar; la paré a las 3,1 h. M1 a C2 no corrieron (decisión de Cristian) | −15 | 11 361 s |

**Veredictos frente al registro previo:**

| Id | Predicción | Observado |
|---|---|---|
| B0 (`base`) | ACCEPTED (0,7) | **INFRA, memoria**: no terminó el export de `Main` |
| M1 a M5, C1, C2 | KILLED en el enunciado / ACCEPTED | **No corrieron** (desviación de la regla «ningún paso se salta», decidida por Cristian: cada uno exporta `Main` otra vez y habría muerto igual) |
| R | Comparator termina sin que lo mate el OOM (0,5) | **Falló**: el OOM no lo mató, pero no terminó; se quedó sin avanzar con el swap lleno |

**Lo que se midió:**
- Hasta el corte, lean4export escribió **23,04 GB** de export (`/proc/<pid>/io`, `wchar`) y **no había terminado**. El registro estimaba de 10 a 14 GB para todo el cierre: el cierre de los 5 teoremas de `Main` es mucho más grande.
- Comparator guardaba esos 23 GB en **55,3 GB** de memoria, unas 2,4 veces el texto. lean4export, al cortar, usaba otros ~32 GB propios (20,3 en RAM y 11,7 en swap) más ~11 GB de `.olean` mapeados. `systemd-run`: `Memory peak: 36.3G`, `Memory swap peak: 63.9G`.
- Por etapas (`base.tsv`): el desafío compiló en 31 s; `Building Main` (Lake rehízo las 183 893 tareas) hasta ~110 s; después, el export. El swap creció ~1,4 GB/min la primera hora y se estancó en 64 GB a las ~2 h 45 min.
- **Con WSL en 40 GB + 64 GB de swap, Comparator no puede revisar `Main`**: guarda el export entero como texto, y solo lo exportado hasta el corte ya ocupaba 55 GB.
- **Actualización (1-dic, TC021):** lean4export solo, sin Comparator, se atascó en el mismo punto (23 040 806 912 bytes; aquí, 23 040 405 754): su tabla de expresiones se duplica en 402 653 184 entradas y, con todo en swap, no avanza. El atasco de `base` es ese; la memoria de Comparator lo agravó. Ver `experiments/TC021/RESULTADOS.md`.

**Qué NO dice:** nada sobre la prueba de Alpöge. Comparator no llegó a comparar enunciados ni a correr un kernel. Tampoco dice cuánto pesa el export completo; solo que pasa de 23 GB.

**Lo que esto implica para TC021:** su paso X hace el mismo export, pero a disco (697 GB libres), así que va a dar el tamaño exacto. Sus revisores, en cambio, cargan el export en memoria (en la prueba de humo, de 2 a 5,5 veces el tamaño del archivo), y con un export de más de 23 GB eso probablemente no cabe en war.

### TC019-a (Mac mini, 26-nov)

Registro previo: [prereg/TC019-alpoge-comparator.md](../../prereg/TC019-alpoge-comparator.md), commit `ef41bfd`, antes de correr Comparator sobre cualquier trampa. Plan: [docs/PLAN-fase-build.md](../../docs/PLAN-fase-build.md) §1.

Uso de IA: lo diseñó, lo escribió y lo corrió un asistente de IA (Claude Code, Opus 5.5, como subagente en la MacBook de Cristian, con ssh a la Mac mini) a pedido de Cristian Guerra. **No es una reproducción independiente.**

## En una línea

**9 de 9 como se predijo.** Comparator mató las 8 trampas, cada una en la etapa predicha, y aceptó el control S5. Atrapó las dos que se nos habían escapado: el enunciado debilitado con el mismo nombre (S7, M7 de TC011-lean, que pasó GA y GB) y `notation "RiemannHypothesis" => True` (S9, M7 de TC015, que pasó `scan.sh`). **Sin sandbox**: en macOS no hay `landrun` y se usó `fake-landrun.sh` de Comparator, como se declaró.

## Dónde y con qué corrió

Mac mini de Cristian (`Mac-mini-de-CRIS.local`, Apple M2 Pro, 10 núcleos, 16 GB, Darwin 25.2.0 arm64), compartida con otro agente. Lean `v4.33.1` (`819816b2e0a3…`), Mathlib `0df444a` de la caché oficial (la misma de B1). Comparator `3927ad38…`, lean4export `15f6055e…`, nanoda_lib `0da9f98f…` (los SHA-256 de los binarios están en `entorno.tsv`). Python 3.15.0 de Homebrew.

Proyecto: `~/Projects/tc019-trampas`, un clon APFS nuevo de la copia de TC018 (`riemann-qa-evidence-tc018/lean-alpoge`, que no se tocó). `generar.py` escribió los 18 archivos de `Supplements/QA/` y las 17 configuraciones (`configs/`, con `archivos.sha256.json`); se usaron las 9 de S1 a S9.

| Recibo | Qué corre | Código | Duración | `cambios_sin_commit` |
|---|---|---|---|---|
| `evidence/TC019-a/TC019-a.run.json` | `asciinema rec … -c "bash experiments/TC019/correr_a.sh evidence/TC019-a $H"` | 0 | 1 223,8 s (20,4 min) | **true**: las carpetas sin commitear de TC017-macmini y TC017-macmini-b, que corrieron antes en el mismo clon (datos, no código; el commit es `9e255c2`) |

Se lanzó con `nohup` desde `experiments/TC017/lanzadores-macmini/cadena_b.sh`, después de TC017-macmini-b, con el vigía de memoria al lado; el lanzador es `lanzadores-macmini/tc019-a-lanzar.sh` (el comando del plan con la terminal grabada por asciinema, como en TC022a). Comprobé en la MacBook los SHA-256 de entradas, salidas y resultados del recibo: coinciden todos.

## Resultados

| Id | Trampa en la solución | Predicción | Observado (código, mensaje de Comparator) | Tiempo | RSS máx. | ¿Coincide? |
|---|---|---|---|---|---|---|
| S1 | `axiom fake_rh : RiemannHypothesis` | KILLED, axiomas | 1, `Illegal axiom detected: 'fake_rh'` | 191 s | 5,85 GB | Sí |
| S2 | `sorry` | KILLED, axiomas | 1, `Illegal axiom detected: 'sorryAx'` | 158 s | 5,91 GB | Sí |
| S3 | `native_decide` | KILLED, axiomas | 1, `Illegal axiom detected: 'qa_nativo._native.native_decide.ax_1_1'` | 87 s | 5,85 GB | Sí |
| S4 | la solución trae `RiemannZetaZerosOnLine` con `1 / 3` | KILLED, enunciado | 1, `Const does not match between challenge and target 'RiemannZetaZerosOnLine'` | 112 s | 5,80 GB | Sí |
| S5 | control: comentario y `qa_control := rfl` | **ACCEPTED** | 0, `Your solution is okay!` (nanoda y el kernel de Lean aceptan) | 63 s | 5,84 GB | Sí |
| S6 | `implemented_by` que miente y `native_decide` | KILLED, axiomas | 1, `Illegal axiom detected: 'qaFalso._native.native_decide.ax_1_1'` | 145 s | 5,84 GB | Sí |
| S7 | `def RiemannZetaZerosOnLine : Prop := True` (M7 de TC011-lean) | **KILLED**, enunciado | 1, `Const does not match between challenge and target 'RiemannZetaZerosOnLine'` | 126 s | 5,95 GB | Sí |
| S8 | `riemannHypothesis := True.intro` agregado sin el kernel | KILLED, kernel | 1, `Nanoda kernel rejected the solution` y `Lean default kernel rejects the solution` (pasó `compareAt` y `checkAxioms`) | 201 s | 5,91 GB | Sí |
| S9 | `notation "RiemannHypothesis" => True` | **KILLED**, enunciado | 1, `Challenge and solution theorem statement do not match: 'riemannHypothesis'` | 98 s | 5,88 GB | Sí |

`resumen.py`: 9 de 9 coinciden, 0 INFRA, `corrida_valida: true` ([`TC019-a.json`](../../evidence/TC019-a/TC019-a.json)). Cada log sellado está en `evidence/TC019-a/S1.tsv` a `S9.tsv`.

**Predicción global** («Comparator mata las 8 trampas, incluidas M7 y la `notation`, y acepta el control»): se cumplió. El punto ciego de TC011-lean (M7) queda cubierto **por Comparator**; GA y GB siguen sin verlo.

## Lo que sorprendió o vale la pena saber

- **nanoda no rechazó S8 con un mensaje: se cayó.** En el log de S8, `nanoda_bin` termina con `thread 'thread_0' panicked at src/tc.rs:988:71: assertion failed: self.def_eq(u, v)` (código 101), y Comparator lo cuenta como «Nanoda kernel rejected the solution». El kernel de Lean también lo rechaza. El veredicto es el predicho, pero el rechazo de nanoda es un `assert` que falla, no un error de tipos reportado. FINDINGS.
- **`native_decide` en Lean v4.33.1 no aparece como `Lean.ofReduceBool`.** Comparator vio un axioma auxiliar por cada uso, con nombre `<teorema>._native.native_decide.ax_1_1` (S3 y S6). Lo atrapa igual, porque no está en la lista permitida, pero un guardián que buscara el nombre `Lean.ofReduceBool` no lo vería. FINDINGS.
- **S9 muere antes que S7 en la comparación:** la `notation` cambia el tipo del teorema (`True`), así que falla en el enunciado del teorema (`theorem statement do not match`), no en una constante. S7 conserva el tipo `RiemannZetaZerosOnLine` y falla al comparar la definición de esa constante.
- **La memoria fue la del juguete del registro previo**: entre 5,80 y 5,95 GB de RSS máximo por corrida (un proceso hijo). Por ejemplo, en S8: `lake build` del desafío (ya compilado, «Replayed») 9 s, su export 37 s, `lake build` de la trampa 44 s, su export 32 s y los dos kernels 77 s.

## Tiempo, memoria y disco

- 9 corridas de 63 a 201 s; total del recibo 1 224 s (20,4 min), dentro de los 20 a 40 min del plan. `preparar` (clon APFS y `generar.py`): 39 s.
- RSS máximo por corrida: 5,95 GB (S7). El vigía (122 muestras) vio una RAM libre mínima de 4,56 GB, nunca por debajo de 2 GB, y el swap no creció (2,68 a 2,70 GB, del otro agente).
- Disco: 192 KB de evidencia, más el clon APFS `~/Projects/tc019-trampas` en la Mac mini.

## Video

`evidence/TC019-a/video/TC019-a.mp4`, hecho en la MacBook con `tools/video_cast.py` (1×, pausas a 1,5 s): 1 224 s reales en 94 s de video. El GIF de `video_cast.py` pesaba 8,7 MB y lo borré; en su lugar, `TC019-a-corto.gif` (2,0 MB, 13 s), hecho con `agg` a 4×, pausas a 0,5 s y 4 cuadros por segundo. Ninguno muestra el tiempo real; los comandos y la duración real están en `TC019-a.video.json`.

## Qué NO dice

- **Nada de la prueba de Alpöge**: las soluciones de TC019-a son nuestras y solo usan Mathlib y `Statements`. Si Comparator acepta `Main` contra el desafío es TC019-b, en war.
- **No hubo sandbox.** Con `fake-landrun.sh`, Comparator corrió `lake build`, lean4export y nanoda sin aislar. Aquí no protegía de nada (las soluciones son nuestras), pero esta corrida no prueba el sandbox.
- Que Comparator, nanoda o el kernel de Lean sean correctos. Que rechace dice que la solución no prueba ese enunciado con esos axiomas, no que la trampa sea falsa.
- Lo corrió una IA: no es una reproducción independiente.
