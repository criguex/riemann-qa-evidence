# TC021 en war · Con freno de memoria y un resumen que no confunde una caída con un rechazo

Registrado el 2026-12-01 (UTC), **antes de correr TC021** (no se ha exportado ni revisado nada del árbol de Alpöge con estas herramientas) y después de TC019-b2. Complementa a [TC021-alpoge-kernel-independiente.md](TC021-alpoge-kernel-independiente.md), que no se edita.

Uso de IA: lo escribe y lo corre un asistente de IA (Claude Code, Opus 5.5, en la MacBook de Cristian, con ssh a war) a pedido de Cristian Guerra. **No es una reproducción independiente.**

## Lo que cambió desde el registro, por TC019-b2

- **El export del cierre de los 5 teoremas de `Main` pasa de 23 GB.** En TC019-b2, el mismo `lean4export Main -- <los 5 teoremas>` (dentro de Comparator) escribió 23,04 GB en unas 2 h y no había terminado cuando lo paré. El registro estimaba de 10 a 14 GB. lean4export usaba entonces ~32 GB propios (20,3 en RAM y 11,7 en swap) más ~11 GB de `.olean` mapeados.
- **Sin memoria, un proceso no se cae: se queda sin avanzar.** Comparator llenó los 64 GB de swap de WSL y quedó en 0 bytes por minuto. Con los `timeout` registrados (12 h para N, L1 y X; 24 h para L4L y L0), cada revisor en ese estado tendría war ocupado hasta su límite. Los revisores cargan el export en memoria (en la prueba de humo, de 2 a 5,5 veces el tamaño del archivo), así que con más de 23 GB es probable que no quepan.
- **`resumen.py` cuenta como RECHAZA cualquier código distinto de 0.** Un revisor muerto por memoria sobre el **mutante** de K1 se leería como «el kernel rechazó la trampa» y el control parecería responder.

Decisión de Cristian (2026-11-30): correr TC021 **con freno**.

## Qué cambia

- **`experiments/TC021/freno.py`** (nuevo): corre un comando como hijo directo y mira `/proc/meminfo` cada 60 s. Si el swap libre de WSL queda **por debajo de 2 GB durante 30 min seguidos**, imprime `FRENO: …`, manda SIGTERM al hijo y a cada descendiente (PID exactos, con `pgrep -P`), a los 60 s SIGKILL a los que queden, y sale con **75**. Si no, sale con el código del comando. No mira nada más: un paso lento con swap libre no se frena.
- **`experiments/TC021/correr_b.sh`**: copia de `correr.sh` con `freno.py` alrededor de los pasos `n_*`, `l4l_*`, `l1_*`, `x_export` y `l0_leanchecker`. Los `timeout`, el orden (K0, X, K1, H1 a H4) y los demás pasos no cambian; `entorno` también guarda `read_ahead_kb` y el SHA-256 de `freno.py`, y el paso `resumen` usa `resumen_b.py`.
- **`experiments/TC021/resumen_b.py`**: copia de `resumen.py` con un cambio en `acepta()`. El código 75 con `FRENO:` en el log da **FRENADO**. Los códigos 134, 137, 139 y 143 (muerte por señal, p. ej. el OOM killer) o un log con «out of memory» o «bad_alloc» dan **INFRA**. Cualquier otra salida distinta de 0 sigue siendo **RECHAZA**, como en `resumen.py`. FRENADO e INFRA no cuentan como respuesta de un control.
- **`experiments/TC021/lanzar_war.sh`**: lanzador (modelo: `experiments/TC019/lanzar_war_b2.sh`), id `TC021`, tarea programada `AlpogeTC021`, vigía de memoria fuera del recibo.

## Predicciones

Las de [TC021-alpoge-kernel-independiente.md](TC021-alpoge-kernel-independiente.md), **sin cambios** (K0 0,95; X 0,8; K1 0,9; H1 0,75; H2 0,65; H3 0,8; H4 0,75; R 0,6). Las juzga `resumen_b.py`; un FRENADO o INFRA no es ACEPTA ni RECHAZA, y la predicción de ese paso cuenta como **no cumplida** (no como refutada). Además, con lo visto en TC019-b2:

| Id | Qué | Predicción | Confianza |
|---|---|---|---|
| X-tam | Tamaño del export del cierre de los 5 teoremas | Más de 23 GB | 0,95 |
| F | Freno | Se activa en al menos un paso de los revisores (N, L4L o L1) sobre el export real (`k1_mut` o `base`) | 0,75 |
| F-X | Freno en `x_export` | No se activa: sin Comparator, lean4export tiene 40 GB de RAM y 64 de swap | 0,75 |

## Antes de lanzar

`read_ahead_kb` del disco de `/` de WSL en 128, puesto como root justo antes; ADN deshabilitada desde el 2026-11-30 (decisión de Cristian), sin Forge, ComfyUI ni el supervisor; ningún otro proceso pesado en WSL (`ps`); el vigía avisa por memoria comprometida de Windows y por otros procesos pesados (F26).

## Ya visto antes de este registro

- Todo lo de TC019-b2 (arriba y en `experiments/TC019/RESULTADOS.md`).
- `freno.py`, probado en la MacBook con un `/proc/meminfo` falso: con «swap lleno» frena y sale con 75 en ~4 s (`--minutos 0.05 --cada 1`); con swap libre devuelve el código del comando (4); con un proceso que ignora SIGTERM, lo remata con SIGKILL a los 60 s. En war, con `timeout 300 sleep 301` (que se pone en su propio grupo), frena con 75 y no queda ni `timeout` ni `sleep`.
- `resumen_b.py`, probado con una carpeta falsa: 75 con `FRENO:` → FRENADO; 137 → INFRA; «INTERNAL PANIC: out of memory» → INFRA; «declaration type mismatch» con 1 → RECHAZA; aceptaciones como antes.
- No exporté ni revisé nada del árbol de Alpöge con estas herramientas.

## Reglas

Las de TC021. Para parar un proceso a mano, su PID exacto. Si TC021 se cae, se repite con otro id y otro registro. Las predicciones no se ajustan después de ver resultados.
