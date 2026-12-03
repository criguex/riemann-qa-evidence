# Prueba B1-c · Build completo de Alpöge en war, con 40 GB, devolución de caché y 9 hilos

Registrado el 2026-11-28, antes de reiniciar WSL y antes de relanzar.
Versión legible: escenarios `@B1-c` en [`features/alpoge/08-build-completo.feature`](../features/alpoge/08-build-completo.feature).

Uso de IA: lo escribe un asistente de IA (Claude Code en la Mac de Cristian, Opus 5.5) a pedido de Cristian Guerra, que aprobó el ajuste («adelante con todo», 28-nov). **No es una reproducción independiente.**

## Qué pasó con B1-b (declarado)

- B1-b (`prereg/B1-b-build-completo-con-48gb.md`) arrancó el 2026-11-28 a las 20:15 UTC con 48 GB y `LEAN_NUM_THREADS=6`.
- A las 23:02 UTC iba en **164 376 de 175 187 `.olean`, 0 líneas `error:`**, con un máximo de 6 procesos `lean` a la vez. La memoria disponible dentro de WSL nunca bajó de 36,5 GB, pero el ritmo era de solo **8 módulos por minuto**.
- **Efecto en Windows:** `vmmemWSL` retenía 47,8 GB (la caché de páginas de WSL no vuelve sola a Windows) y a Windows le quedaban **4,3 GB libres** de 61,7. Entre las 22:55 y las 23:00 UTC, el servidor ssh de war cortaba todas las conexiones (`Connection reset`), desde la MacBook y desde la Mac mini. Volvió a responder a las 23:02.
- Se reinicia WSL otra vez con `wsl --shutdown`, lo que **corta B1-b**: no deja recibo final y su carpeta queda tal cual. Lake retoma desde los `.olean` escritos.

## Qué cambia en B1-c

- **WSL: 40 GB**, con `[experimental] autoMemoryReclaim=dropcache`, para que la caché de WSL vuelva a Windows y le queden unos 20 GB.
- **`HILOS=9`** (`LEAN_NUM_THREADS=9`): con 6 sobró memoria, con 12 y 30 GB se ahogó (B1).
- El script de build es el mismo `experiments/B1/build_b.sh`, ya con recibo de B1-b, y solo cambia la variable `HILOS` desde el lanzador nuevo `lanzar_c.sh`.

## Hipótesis

Las de B1-b (H1 a H5, M1), sobre B1-c. Además:

| Id | Predicción |
|---|---|
| H6 | El ritmo de B1-c en su primera hora de compilación es mayor que los 8 módulos por minuto de B1-b (confianza media: los módulos que faltan son de los más pesados) |
| H7 | Windows no baja de 8 GB libres en las lecturas que se hagan por ssh, y ssh no vuelve a cortar conexiones (confianza media) |

## Qué NO dice

- Nada sobre la prueba de Alpöge: hasta ahora, 0 errores. Los cortes son de infraestructura.
