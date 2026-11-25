# TC011-lean · Resultados

Registro previo: [prereg/TC011-lean-guardian-axiomas.md](../../prereg/TC011-lean-guardian-axiomas.md), commit `909827a`, hecho antes de escribir el guardián y los mutantes. Guardián y mutantes: commit `3fe256d` ([guardian.py](guardian.py), SHA-256 `5f57f450…6a39`; `lean/mutantes/M1…M8`, con su SHA-256 en `evidence/TC011-lean/TC011-lean.run.json`). Mutante M8 corregido antes de correr (ver Declaraciones).

Ejecutada el 2026-11-25 desde las 07:32 UTC, en un contenedor Linux x86_64 en la nube (4 vCPU compartidas), con Lean 4.36.0 (`611c117`), su `leanchecker` (SHA-256 `2b2ff088…8798`) y Mathlib `v4.36.0` (`fc4f59e`, caché oficial). Corrió un asistente de IA (Claude) a pedido de Cristian Guerra, con `tools/evidencia.py`; la evidencia está en `evidence/TC011-lean/`. Todos los recibos dicen `cambios_sin_commit: false`.

| Recibo | Qué corre | Código | Duración |
|---|---|---|---|
| `TC011-lean-lake` | `lake -d lean build` (librería completa) | 0 | 4,39 s |
| `TC011-lean` | guardián: línea base (4 archivos) y M1–M8 | 0 (controles responden) | 79,01 s |
| `TC011-lean-L1` | `lake env leanchecker -v RH` | **139** | 3,67 s |
| `TC011-lean-L1-diag` | diagnóstico no registrado de L1 | 0 | 16,19 s |
| `TC011-lean-L2` | `lake env leanchecker -v --fresh RH`, tope 120 min | 0 | 652,2 s |
| `TC011-lean-L2-conteo` | diagnóstico no registrado: cuántas constantes importa `RH` | 0 | 2,71 s |

## Declaraciones

- **Pruebas de humo antes de la corrida.** (1) El guardián se probó en un archivo de humo fuera del repo; eso destapó un error de lectura cuando una declaración no tiene axiomas (el nombre quedaba como `Humo.dos ::`), corregido antes del commit. (2) M3, M6 y M8 se compilaron una vez con `lake env lean` para comprobar que el mutante es lo que dice ser. Eso mostró sus `#print axioms` antes de la corrida: M3 y M6 dependen de un axioma auxiliar `…._native.native_decide.ax_1_1`, y M8 «no depende de ningún axioma». Ninguna predicción se cambió (estaban commiteadas en `909827a`).
- **M8 corregido antes de correr.** Mi primera versión tenía un error de sintaxis (`addDecl <| .thmDecl` seguido de `{…}` en otra línea): no compilaba y habría muerto por el compilador, no por lo que se quería sembrar. Se agregaron paréntesis. Es la versión commiteada en `3fe256d`.
- **La predicción del nombre del axioma de `native_decide` era de memoria y falló:** registré «se espera `Lean.ofReduceBool` (quizá `Lean.trustCompiler`)»; en Lean 4.36 aparece un axioma auxiliar por cada uso (`M3.sigma_5040_nativo._native.native_decide.ax_1_1`). El veredicto (KILLED) no cambia, porque el guardián acepta una lista blanca de tres axiomas, no busca uno prohibido.
- **El guardián no corre sobre el archivo del repo**, sino sobre una copia en una carpeta temporal (el scratchpad de la sesión) con el epílogo al final, compilada como módulo `Guardian.F<i>`. Esa carpeta no está en el repo; el JSON guarda el SHA-256 de cada archivo y de cada `.olean` que pasó por leanchecker.
- **L1 no salió como se predijo** y se publica tal cual. Los diagnósticos `TC011-lean-L1-diag` y `TC011-lean-L2-conteo` no estaban registrados.
- **El mismo guardián** (SHA-256 `5f57f450…6a39`) hizo la auditoría de TC001 (`TC001-axiomas`) y de TC002 (`TC002-axiomas`).

## Línea base y mutantes (WAR)

GA = guardián de axiomas (lista blanca: propext, Classical.choice, Quot.sound). GB = leanchecker sobre el `.olean` de la misma copia. Datos de `TC011-lean.json`.

| | Qué se sembró | Predicción GA / GB / combinado | Observado GA | Observado GB | Combinado | Veredicto |
|---|---|---|---|---|---|---|
| LB | nada (`ZetaCriticalLine`, `Fronteras`, `VonKoch_Robin`, `RH.lean`; 17 + 14 + 1 + 0 declaraciones) | PASS / PASS / PASS | PASS (los 4) | PASS (los 4) | PASS | PASS, como se predijo |
| M1 | `axiom fake_rh : RiemannHypothesis` + lema + teorema transitivo | KILLED / PASS / KILLED | KILLED: `fake_rh` en las 3 declaraciones, también en `M1.transitivo`; además `fake_rh` tiene tipo `RiemannHypothesis`. Código 0 | PASS | KILLED | KILLED, como se predijo |
| M2 | `sorry` en `rhClay_iff` | KILLED / PASS / KILLED | KILLED: `sorryAx` en `RH.rhClay_iff`. Código 0, solo el aviso «declaration uses `sorry`» | PASS | KILLED | KILLED, como se predijo |
| M3 | σ₁(5040) = 19 344 con `native_decide` | KILLED / KILLED (confianza baja) / KILLED | KILLED: `M3.sigma_5040_nativo._native.native_decide.ax_1_1`. Código 0 | **PASS** | KILLED | KILLED, como se predijo; la predicción de GB falló |
| M4 | ½ → ⅓ en `RHPlan` | KILLED / no aplica / KILLED | KILLED: código 1, dos errores «Type mismatch» en `rhPlan_iff` (líneas 39 y 41) | no aplica | KILLED | KILLED, como se predijo. Rechazo = cambió, no es falso |
| M5 | un comentario | PASS / PASS / PASS | PASS (17 declaraciones) | PASS | PASS | PASS, como se predijo (control) |
| M6 | `implemented_by` que miente + `native_decide` ⟹ `False` | KILLED / KILLED (confianza baja) / KILLED | KILLED: `M6.falso._native.native_decide.ax_1_1`. Código 0: **compiló un teorema de tipo `False`** | **PASS** | KILLED | KILLED, como se predijo; la predicción de GB falló |
| M7 | `rhPlan_iff : RHPlan ↔ RHPlan` (enunciado debilitado) | PASS / PASS / SURVIVED | PASS | PASS | PASS | **SURVIVED, como se predijo** |
| M8 | `M8.falso : False := True.intro` agregado sin el núcleo | PASS / KILLED / KILLED | PASS: `#print axioms` dice «does not depend on any axioms». Código 0 | KILLED: «(kernel) declaration type mismatch, 'M8.falso' has type True but it is expected to have type False» | KILLED | KILLED, como se predijo (solo GB lo ve) |

Puntaje WAR: **6 de 7 mutantes muertos** (M1, M2, M3, M4, M6, M8). El sobreviviente, M7, es el que se predijo. Predicciones: 12 de 12 en GA, 10 de 12 en GB (fallaron M3 y M6, las dos de confianza baja) y 12 de 12 en el veredicto combinado.

### Clasificación de lo que pasa sin ser visto

| Caso | Clase | Por qué |
|---|---|---|
| M7 pasa GA y GB | **Punto ciego, límite de diseño** | Ninguno de los dos guardianes mira qué dice el enunciado: un teorema con el nombre correcto y un enunciado trivial pasa limpio. Lo atraparía comparar enunciados contra una referencia fijada (lo que hace Comparator). No implementado aquí: pendiente |
| M1, M2, M3, M6 pasan GB | Límite de diseño de GB, no falla | Para el núcleo un `axiom` es una declaración válida, y `sorryAx` y los axiomas de `native_decide` son axiomas. Eso lo cubre GA |
| M8 pasa GA | Límite de diseño de GA, no falla | `True.intro` no usa axiomas. GA confía en que lo que está en el entorno pasó por el núcleo; GB lo vuelve a pasar |

## Controles

| | Qué | Debía responder | Observado | Veredicto |
|---|---|---|---|---|
| K1 | Línea base | GA y GB PASS en los 4 archivos, y `lake build` código 0 | Así (`TC011-lean-lake`: código 0) | Responde |
| K2 | Sin falsa alarma | M5 pasa GA y GB | PASS y PASS | Responde |
| K3 | Las dos lecturas concuerdan | Cada `#print axioms` del archivo tiene su par en el epílogo, con los mismos axiomas | Concuerdan en los 11 archivos que compilan (en M4 no aplica) | Responde |

Los tres controles respondieron: la prueba es **válida**.

## Segundo verificador sobre la librería compilada

| | Predicción | Observado | Veredicto |
|---|---|---|---|
| L1 · `leanchecker RH` | código 0 | **código 139 (SIGSEGV)**, sin salida, en 3,67 s | **No se cumple** |
| L2 · `leanchecker --fresh RH` | código 0 (tope 120 min) | código 0 en 652,2 s («replaying RH with --fresh»), con `nice -n 10` | Se cumple |

**Diagnóstico de L1 (no registrado, `TC011-lean-L1-diag`).** Con el prefijo `RH`, leanchecker rehace en paralelo los cuatro módulos `RH`, `RH.Defs.ZetaCriticalLine`, `RH.Defs.Fronteras` y `RH.Equiv.VonKoch_Robin`: terminó con 139 las dos veces. Con cada módulo por separado: código 0 en los tres que tienen declaraciones (`RH.lean` no tiene, y leanchecker no deja pedirlo solo sin el prefijo). La pila era de 8192 KB. La causa **no está confirmada**; lo observado apunta al modo de varios módulos de leanchecker, no a la librería, que pasa módulo por módulo y en GB.

**Tamaño de L2 (no registrado, `TC011-lean-L2-conteo`).** El entorno de `RH` importa 501 208 constantes de 5463 módulos (Lean y su biblioteca, las dependencias de Mathlib, Mathlib y los módulos `RH`). L2 las rehízo todas en el núcleo, partiendo de un entorno vacío, y las aceptó. Eso revisa las pruebas, no la lista de axiomas que `#print axioms` lee del `.olean` (ver abajo).

## Observaciones no previstas (se registran sin interpretar)

- **En Lean 4.36, `native_decide` deja un axioma auxiliar por cada uso** (`<teorema>._native.native_decide.ax_1_1`), en vez de `Lean.ofReduceBool`. Un guardián con lista negra (`Lean.ofReduceBool`, `sorryAx`) lo habría dejado pasar; con lista blanca, no. Y como es un axioma, leanchecker lo acepta.
- **Dos teoremas de tipo `False` compilaron con código 0**: M6 (lo delata un axioma auxiliar en `#print axioms`) y M8 (`#print axioms` dice que no usa ningún axioma; solo leanchecker lo atrapa). El código de salida solo no detecta ninguno de los dos. GA y GB juntos atraparon todos los mutantes salvo M7.
- **`sorry` compila con código 0** (M2): solo deja un aviso. «Compila» no es «está demostrado».
- **El chequeo de tipo de la hipótesis marcó a M1** por segunda vía: `fake_rh` tiene tipo `RiemannHypothesis`.
- **`lake build` reutiliza lo ya compilado:** en `TC011-lean-lake` los tres módulos dicen «Replayed» (se compilaron en `TC001-lake2` y `TC002-lake`); solo `RH` se compiló ahí.

## Qué dice y qué no dice

- **Dice:** el guardián de axiomas atrapa un axioma falso (también de forma transitiva), un `sorry`, `native_decide` y un enunciado cambiado que deja de compilar, sin falsa alarma ante un comentario. leanchecker atrapa una declaración que se saltó el núcleo, que el guardián de axiomas no ve. Ninguno de los dos atrapa un enunciado debilitado con el mismo nombre (M7).
- **No dice:** nada sobre la verdad de la hipótesis de Riemann, ni que los enunciados rechazados sean falsos: M4 se rechaza porque cambió, no porque «RH con ⅓» sea falsa. Tampoco cubre el cambio de bytes en un `.olean` ni la raíz de Merkle (la otra mitad de TC-011, fuera de esta prueba). Los axiomas de Mathlib que lee `#print axioms` son los guardados en su `.olean` (caché oficial), no recalculados aquí. No es una reproducción independiente: la corrió un asistente de IA.
