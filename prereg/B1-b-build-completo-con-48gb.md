# Prueba B1-b · Build completo de Alpöge en war, retomado con 48 GB

Registrado el 2026-11-28, antes de reiniciar WSL y antes de relanzar.
Versión legible: escenarios `@B1-b` en [`features/alpoge/08-build-completo.feature`](../features/alpoge/08-build-completo.feature).

Uso de IA: lo escribe un asistente de IA (Claude Code en la Mac de Cristian, Opus 5.5) a pedido de Cristian Guerra, que aprobó reiniciar WSL y relanzar («sí, adelante», 28-nov). **No es una reproducción independiente.**

## Qué pasó con B1 (declarado)

- B1 (`prereg/B1-build-completo-alpoge-war.md`) arrancó el 2026-11-25 a las 21:26 UTC. La última lectura con WSL respondiendo fue el 2026-11-27 a las 16:44 UTC: **142 401 de 175 187 `.olean`, 0 líneas `error:`**, freno sin saltar.
- El 2026-11-28 hacia las 19:45 UTC, WSL no respondía ni a `/bin/echo`. `vmmemWSL` estaba en **30,8 GB**, el tope que WSL tiene sin `.wslconfig` (la mitad de la RAM de war), y seguía usando unos 6 núcleos. No se pudo ver si avanzaba.
- **Lectura más probable, sin comprobar:** los módulos del final importan casi todo el árbol (`Main` importa los 175 187), y varios a la vez no caben en 30 GB, así que el sistema pagina a disco.
- Se reinicia WSL con `wsl --shutdown`. Eso **corta B1**: no deja `B1.run.json` ni `resumen.json`, y su carpeta `evidence/B1/B1/` queda tal cual, con lo que alcanzó a escribir. Lake retoma desde los `.olean` ya escritos; se pierde solo lo que estaba a medio compilar.

## Qué cambia en B1-b

- **Memoria de WSL: 48 GB** (`C:\Users\criguex\.wslconfig`, aprobado el 27-nov y anotado en `docs/PLAN-fase-build.md`).
- **`LEAN_NUM_THREADS=6`**, para que Lake lance menos módulos a la vez. Lake 5.0 no tiene opción `-j`, así que no está probado que esta variable limite los trabajos en paralelo: se mide (procesos `lean` simultáneos en `recursos.csv`).
- **Una columna nueva en `recursos.csv`:** la memoria disponible y el número de procesos `lean`. Si la memoria disponible baja de 2 GB, se anota en `memoria.txt`; no se corta nada.
- Todo lo demás es igual a B1: el mismo directorio de trabajo (`/home/nse/alpoge_build/lean`), el barrendero de `setup.json`, el freno de 30 GB en C:, la tarea programada de Windows y el recibo con `tools/evidencia.py`.

## Hipótesis (las de B1, ahora sobre B1-b)

| Id | Predicción |
|---|---|
| H1 | `lake build` termina con exit 0 y 0 líneas `error:` |
| H2 | Al final hay un `.olean` por cada uno de los 175 187 `.lean` de `src/` |
| H3 | El freno no salta |
| H4 | Ningún módulo aparece dos veces como `Built` **dentro de B1-b** (los que B1 dejó a medias pueden aparecer una vez aquí) |
| H5 | `oom_kill` no cambia **y** la memoria disponible nunca baja de 2 GB (`memoria.txt` no existe) |
| M1 | Duración, ritmo, RAM máxima, procesos `lean` simultáneos y C: mínimo: se publican |

## Qué NO dice

- Que B1 haya fallado por un error de la prueba de Alpöge: hasta la última lectura había 0 errores. El corte es de infraestructura.
- Exit 0 no es «demostrado»: eso es TC017.
