# TC021 · Resultados: K0 vale; el export de `Main` no cabe en war (sin veredicto de los kernels)

Registro previo: [prereg/TC021-alpoge-kernel-independiente.md](../../prereg/TC021-alpoge-kernel-independiente.md) y, para war, [prereg/TC021-war-freno-de-memoria.md](../../prereg/TC021-war-freno-de-memoria.md) (commit `9b04f38`, antes de correr).

Uso de IA: lo diseñó, lo escribió y lo corrió un asistente de IA (Claude Code, Opus 5.5, en la MacBook de Cristian, con ssh a war) a pedido de Cristian Guerra. **No es una reproducción independiente.**

## En una línea

**Los tres revisores responden en el control chico (K0), pero el export del cierre de los 5 teoremas de `Main` no cabe en war:** `lean4export` se atasca a los 23 GB, cuando su tabla de expresiones tiene que duplicarse con todo en swap. No hay veredicto de ningún kernel sobre la prueba de Alpöge.

## Dónde y con qué corrió

war (WSL2, 12 hilos, `memory=40GB`, `swap=64GB`), 2026-12-01 de 13:41:52 a 16:59:35 UTC, tarea programada `AlpogeTC021` → `experiments/TC021/lanzar_war.sh` → `correr_b.sh`. `read_ahead_kb` del disco de `/` en 128; ADN deshabilitada (sin Forge ni ComfyUI); ningún otro proceso pesado (el vigía no vio ninguno). Herramientas: las de `herramientas.sh` (lean4export `15f6055`, lean4lean `f38a450`, nanoda `0da9f98`, Lean v4.33.1).

| Recibo | Código | Duración | `cambios_sin_commit` |
|---|---|---|---|
| `evidence/TC021/TC021.run.json` | −15 (parada a mano, decisión de Cristian) | 11 862 s | true (evidencia sin commitear de corridas anteriores en el clon de war) |

## Resultados frente al registro

| Id | Predicción | Observado | ¿Coincide? |
|---|---|---|---|
| K0 | N, L4L y L1 aceptan la base del fixture y rechazan el mutante (0,95) | **Sí, los tres.** N: «Checked 18 declarations with no errors» / código 101, `panicked at src/tc.rs:988:71`. L4L: «checked 9 declarations» / 1, «declaration type mismatch». L1: `LEAN_KERNEL_ACCEPT` / 2, `LEAN_KERNEL_REJECT … declaration type mismatch` | Sí |
| X | `lean4export` termina con 0 (0,8) | **No terminó**: 23 040 806 912 bytes y atascado; parado a las 3 h 16 min (código 143) | No (INFRA) |
| X-tam | Más de 23 GB (0,95) | Más de 23 040 806 912 bytes: se cumple, pero sin el tamaño final | Sí (cota) |
| F-X | El freno no se activa en `x_export` (0,75) | No se activó (el swap llegó a 29,5 de 64 GB) | Sí |
| K1, H1 a H4, F | — | **No corrieron** (la corrida se paró en X) | — |
| R | Ningún paso muere por memoria (0,6) | Ninguno murió; X quedó atascado por memoria | No |

## Qué pasó con el export

- `x_export` empezó a las 13:43:49 UTC. Escribió **18,2 GB en 31 min**, después se fue frenando (21,4 GB a la hora, 23,0 GB a las ~2 h) y desde las ~15:45 **no escribió nada más**.
- La última expresión escrita tiene id 402 653 120. `lean4export` guarda cada expresión ya exportada en `visitedExprs : HashMap Expr Nat := HashMap.emptyWithCapacity 10000000` (`Export.lean`, línea 38). La tabla se duplica cuando se llena al 75 %; con 2²⁹ casillas eso pasa en **0,75 × 2²⁹ = 402 653 184** entradas. En ese punto hay que crear una tabla de 2³⁰ casillas (8 GB de punteros) y mover 400 millones de entradas, que estaban en buena parte en swap.
- Medido en 120 s a las ~16:50 UTC: **0 bytes escritos, 26 s de CPU, 662 282 fallos mayores de página** (~5 500 por segundo). `lean4export`: 12,9 GB en RAM, 19,1 GB en swap y ~19,6 GB de `.olean` mapeados; RSS máximo del paso, 35,2 GB.
- **TC019-b2 se atascó en el mismo lugar**: allí lean4export, dentro de Comparator, había escrito 23 040 405 754 bytes cuando lo paré. La diferencia es de 401 160 bytes. El atasco no fue (solo) por la memoria de Comparator: es el mismo reacomodo de la tabla de `lean4export`.
- El freno (swap libre < 2 GB durante 30 min) no se activó porque el swap no se llenó: el reacomodo no pide más memoria de golpe, solo la recorre desde el disco. **Un paso puede quedarse sin avanzar con swap libre**, y para eso el freno no sirve (FINDINGS F27).

## Qué dice y qué no

- **Dice:** los tres revisores, compilados en war, distinguen un teorema bien tipado de uno mutado (K0). Y el cierre de los 5 teoremas de `Main` tiene **más de 402 millones de expresiones** y su export pasa de 23 GB: con 40 GB de RAM para WSL, `lean4export` no lo termina en un tiempo razonable.
- **No dice nada sobre la prueba de Alpöge.** Ningún kernel revisó el export de `Main`. No es un rechazo.
- Para seguir hace falta más memoria: subir la de WSL (war tiene 64 GB físicos) o una máquina con más RAM, y para los revisores probablemente mucho más (en la prueba de humo usaron de 2 a 5,5 veces el tamaño del export). Otra vía es un `lean4export` con la tabla creada del tamaño final desde el principio, para que no se duplique; eso cambia la herramienta y pediría su propio registro.
- Lo corrió una IA: no es una reproducción independiente.
