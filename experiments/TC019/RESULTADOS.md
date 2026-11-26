# TC019 · Resultados: solo TC019-a (Comparator contra las trampas, Mac mini)

**Aquí está solo TC019-a.** TC019-b (la base `Desafio` contra `Main`, los mutantes M1 a M5 y los controles C1 y C2) corre en war sobre el build B1 y sigue pendiente.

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
