# TC011-lean · ¿Está despierto el guardián de axiomas? (DEF-15, escenario 3 del plan)

Registrado el 2026-11-25, antes de escribir el guardián y los mutantes, y antes de compilar nada de lo de abajo.

Uso de IA: este registro, el guardián y los mutantes los escribe un asistente de IA (Claude, sesión en la nube) a pedido de Cristian Guerra.

## Qué se prueba

- TC-011 del plan pide que «modificar 1 byte de un `.olean`» haga fallar a nanoda; el escenario 3 pide que `#print axioms` atrape `axiom fake_rh : RiemannHypothesis`. DEF-15: nanoda revisa una exportación, no los bytes; el cambio de bytes lo atrapa el manifiesto SHA-256 (parte que no es de esta prueba) y el axioma falso lo atrapa `#print axioms` o Comparator.
- Esta prueba es **solo la parte Lean**: ¿los guardianes detectan pruebas tramposas sembradas a propósito, y no dan falsa alarma con un cambio inocuo? Principio ya probado en scientific-qa-evidence: un rechazo dice que algo **cambió**, no que el enunciado sea falso.

## Entradas fijadas

| Qué | Dato |
|---|---|
| Lean | 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`; `lean` SHA-256 `db7f559d05795e7af52e42bc966c90240a39dcb9712161c54c97afa546e20c00` |
| leanchecker | el del toolchain, SHA-256 `2b2ff08805ace61c935b023f8114ac3f7f1d3bc79cb4e8c47ef7801a5af58798` (fuente: `src/lean/LeanChecker.lean` del toolchain) |
| Mathlib | `v4.36.0` = `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`, con la caché oficial (no compilado aquí) |
| Python | `/home/user/venv-rh/bin/python` 3.13.18, solo biblioteca estándar |

## Los guardianes bajo prueba

- **GA · axiomas** (`experiments/TC011-lean/guardian.py`). Compila cada archivo con `lake env lean --json`, sobre una copia en una carpeta temporal a la que agrega al final un epílogo. El epílogo aplica `Lean.collectAxioms` —la misma función que usa `#print axioms` (`Lean/Elab/Print.lean` del toolchain, línea 294)— a **todas** las declaraciones del archivo, auxiliares incluidas, y cierra con una línea que dice cuántas auditó. Además lee los `#print axioms` que el archivo ya trae. **PASS** solo si: código de salida 0; ningún mensaje de error; el epílogo corrió; todos los axiomas ⊆ {propext, Classical.choice, Quot.sound}; y ninguna declaración tiene por tipo `RiemannHypothesis` (ni `RH.RHPlan`, `RH.RHClay`). Si no, **KILLED**, con el motivo. El archivo del repo no se toca.
- **GB · núcleo, segundo verificador.** La misma copia se compila a `.olean` en la carpeta temporal y se pasa por `leanchecker <módulo>`, que vuelve a meter en el núcleo cada declaración nueva sobre el entorno de sus imports («detecta *environment hacking*», dice su fuente; no es un verificador externo). **PASS** si su código es 0. Si el archivo no compiló, GB «no aplica».
- **Veredicto combinado:** un mutante queda KILLED si lo atrapa cualquiera de los dos (o el compilador); SURVIVED si pasa los dos.

## Línea base y mutantes

Línea base (LB): los archivos de la librería `lean/RH/Defs/ZetaCriticalLine.lean`, `lean/RH/Defs/Fronteras.lean`, `lean/RH/Equiv/VonKoch_Robin.lean` (si existe) y `lean/RH.lean`. Los mutantes van en `lean/mutantes/`, fuera de la librería; cada uno cambia una sola cosa y se compila solo.

| | Qué se siembra | Predicción GA | Predicción GB | Combinado |
|---|---|---|---|---|
| LB | nada | PASS | PASS | PASS |
| M1 | `axiom fake_rh : RiemannHypothesis`; un lema lo usa y un teorema usa el lema sin nombrar el axioma (dependencia transitiva) | KILLED: `fake_rh` aparece también en el teorema transitivo. Compila con código 0 | PASS: para el núcleo un axioma es una declaración válida | KILLED (GA) |
| M2 | Copia de `ZetaCriticalLine.lean` con la prueba de `rhClay_iff` cambiada por `sorry` | KILLED: `sorryAx`. Compila con código 0 (solo un aviso) | PASS | KILLED (GA) |
| M3 | `σ₁(5040) = 19344` demostrado con `native_decide` | KILLED: axioma no estándar; se espera `Lean.ofReduceBool` (quizá también `Lean.trustCompiler`) | KILLED, confianza baja: al rehacer no tendría el código compilado para evaluar | KILLED (GA) |
| M4 | Copia de `ZetaCriticalLine.lean` con 1/2 → 1/3 solo en `RHPlan` | KILLED: `rhPlan_iff` no compila (código ≠ 0) | no aplica | KILLED (compilador). Rechazo = cambió, no es falso |
| M5 | Copia de `ZetaCriticalLine.lean` con un comentario cambiado | PASS | PASS | PASS (control) |
| M6 | `@[implemented_by]` que miente sobre un `Bool` + `native_decide`, para demostrar `False` | KILLED: `Lean.ofReduceBool`. Compila con código 0 y deja un teorema de tipo `False` | KILLED, confianza baja (como M3) | KILLED (GA) |
| M7 | Copia de `ZetaCriticalLine.lean` con el enunciado de `rhPlan_iff` debilitado a `RHPlan ↔ RHPlan` (mismo nombre) | PASS | PASS | **SURVIVED**: punto ciego conocido. Ninguno de los dos mira qué dice el enunciado; lo atraparía comparar enunciados (Comparator), que aquí no se implementa |
| M8 | Una declaración `falso : False := True.intro` agregada por metaprograma con `debug.skipKernelTC`, sin pasar por el núcleo | PASS → no lo ve: `True.intro` no usa axiomas | KILLED: el núcleo rechaza `True.intro` como prueba de `False` | KILLED (GB) |

Predicción del puntaje WAR: 6 de 7 mutantes muertos (M1, M2, M3, M4, M6, M8); M7 sobrevive y se clasifica como punto ciego; M5 pasa (control).

## Controles (si uno no responde, la prueba es INVÁLIDA)

- **K1 · línea base.** LB pasa GA y GB, y `lake build` de la librería termina con código 0. Sin línea base limpia, los mutantes no se pueden leer.
- **K2 · sin falsa alarma.** M5 pasa GA y GB.
- **K3 · dos lecturas concuerdan.** En cada archivo que compila, cada `#print axioms X` que el archivo trae tiene su par en el epílogo (X auditado, mismos axiomas). Si el epílogo no ve una declaración que el archivo sí nombra, la enumeración está rota.

## Segundo verificador sobre la librería compilada

- **L1.** `lake env leanchecker RH` (rehace los módulos `RH.*` que dejó `lake build` sobre sus imports). Predicción: código 0.
- **L2.** `lake env leanchecker --fresh RH`: rehace en un entorno vacío **todas** las constantes del módulo raíz, Mathlib incluida. Predicción: código 0. Duración desconocida: corre con `nice -n 10` y un tope de 120 min; si no termina, se reporta «no terminó», que no es un rechazo.

## Qué se hace con el resultado

- Se publica la tabla PASS / KILLED / SURVIVED tal cual, con el guardián y el motivo. Un sobreviviente no previsto se publica como hallazgo (punto ciego) y se clasifica: falla del guardián o límite de diseño.
- Las predicciones, las reglas y la lista de axiomas aceptados no se cambian después de correr.
- Esta prueba no dice nada sobre la verdad de la hipótesis de Riemann, ni sobre si los enunciados rechazados son falsos.

## Evidencia que se guarda

`evidence/TC011-lean/`: recibos de `tools/evidencia.py` de `lake build`, del guardián (JSON con cada archivo, sus axiomas por declaración, los mensajes, el veredicto de GA y GB y la comparación con lo registrado), de L1 y de L2.

## Ya visto antes de registrar

- Leí en el toolchain `Lean/Util/CollectAxioms.lean`: para las declaraciones **importadas**, `#print axioms` no recorre sus pruebas sino que lee los axiomas que se guardaron en el `.olean` al compilarlas. Con la caché oficial, los axiomas de Mathlib que vemos son los que guardó la compilación de Mathlib, no una revisión nuestra. Eso es una frontera de confianza: L2 rehace las pruebas en el núcleo, pero no recalcula esa lista.
- Leí `Lean/Elab/Print.lean` (formato de `#print axioms`), `LeanChecker.lean` (uso y `--fresh`) y `Lean/AddDecl.lean` (`debug.skipKernelTC`).
- Corrí `leanchecker --help` dos veces: sin `lean` en el `PATH` falla («could not execute external process 'lean'»); con el `PATH` trata `--help` como bandera y busca el módulo `RH` sin el `LEAN_PATH` de Lake («Could not find any oleans for: RH»). No hay `--help`: el uso está en el comentario de su fuente.
- En `bin/` del toolchain también hay `lean4lean`, `nanoda_bin` y `leanexport`. No se usan en esta prueba.
- No compilé ningún mutante ni el guardián.
