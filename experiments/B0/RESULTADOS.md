# Prueba B0 · Resultados

Registro previo: [prereg/B0-piloto-build-alpoge-war.md](../../prereg/B0-piloto-build-alpoge-war.md), commit `27749c2`.
Versión legible: [features/alpoge/01-piloto-build.feature](../../features/alpoge/01-piloto-build.feature).

- **Cuándo y dónde:** se corrió el 2026-11-25, de 19:43 a 20:16 UTC, en **war**: WSL2 Ubuntu 24.04, 12 hilos y 30 GB de RAM visibles. Lean 4.33.1 (`819816b2`) y Lake 5.0.0.
- **Quién:** un asistente de IA (Claude Code, Opus 5.5), a pedido de Cristian Guerra. **No es una reproducción independiente.**
- **Recibo:** `evidence/B0/B0.run.json` (repo en `b133282`, `cambios_sin_commit: false`, máquina `War`).

## Veredictos

| Id | Qué | Resultado | Veredicto |
|---|---|---|---|
| H1 | `lake exe cache get` | exit 0 en 290 s: 8 690 archivos de la caché de Mathlib bajados y descomprimidos | **PASS** |
| H2 | `lake build Statements` | exit 0 en 9 s | **PASS** |
| H3 | `lake build` durante 30 min, cortado con `timeout -s INT` | exit 124 (el corte por tiempo, lo esperado). **0 líneas `error:`** en 35 263 líneas, de las cuales 7 266 son `warning:` del linter. `oom_kill` no cambió | **PASS** |

## Mediciones (M1)

| Medida | Valor | De dónde sale |
|---|---|---|
| Módulos compilados en la ventana (`.olean` del proyecto) | **2 014** | `recursos.csv`, última muestra |
| Ritmo en los últimos 20 minutos | **68,3 `.olean`/min** (73,7 en los últimos 10), por el reloj de pared | `recursos.csv` |
| RAM usada máxima en WSL | **10,2 GB** de 30 | `resumen.json` |
| Swap | prácticamente 0 | `resumen.json` |
| `.lake/build` del proyecto al final | **13,9 GB** (13 854 273 119 bytes) | `lake_du.txt` |
| `.lake/packages` (Mathlib y sus dependencias) | 7,6 GB | `lake_du.txt` |
| Disco que creció en WSL durante el piloto | 20,8 GB | `resumen.json` |

### Lo que salió distinto de lo previsto (declarado antes del análisis del disco)

1. **El total de `lake` no es el total de módulos.**
   - Lo que dice `lake`: el contador `[k/N]` crece a medida que descubre módulos. Empezó en `[1/9]` y terminó en `[10724/10798]`. `resumen.py` usó ese N, y por eso su «estimación restante» de 0,02 h **no vale**.
   - El total real: TC014 midió **175 187 módulos**, todos en el cierre de `Main`.
   - Con qué se estima: el número de `.olean` producidos.
2. **`rss_lean_max_gb` = 83 GB no es memoria real.** Suma la memoria de cada proceso `lean`, y los `.olean` que comparten por `mmap` se cuentan varias veces. La medida que vale es la RAM usada de WSL, 10,2 GB.
3. **Los relojes de WSL no coinciden.**
   - Por el reloj de pared (`sellar.py` y el recibo), el build duró **1 662 s**.
   - `timeout`, que usa el reloj monotónico, lo cortó a sus **1 800 s**: lo dice el exit 124.
   - Lo más probable es que Windows haya ajustado la hora de la VM durante la corrida, unos 138 s. Por eso el ritmo real puede ser hasta un 8 % menor: **entre 62 y 68 `.olean`/min**.

## Estimación (M2), con sus supuestos

- **Tiempo:** (175 187 − 2 014) ÷ (62 a 68 por minuto) ≈ **42 a 47 horas** de build en war.
  Supuesto: que el ritmo se mantenga parejo. **No se mantiene**: los módulos no pesan lo mismo, y el orden de `lake` depende de lo que ya esté listo. Es un orden de magnitud, no una promesa.
- **RAM:** 10,2 GB de 30 en el pico, así que no es el límite.
- **Disco:** **es el límite.** El detalle está en el análisis posterior de abajo.

## Análisis posterior (no estaba en el registro previo)

Se hizo después de ver que `.lake/build` pesaba 13,9 GB con solo 2 014 módulos. La evidencia queda en `evidence/B0/posterior/`, con su propio recibo `B0-posterior.run.json`.

> **Pendiente:** WSL en war no arrancó (`ERROR_SHARING_VIOLATION`), porque diskpart tenía montado su disco virtual mientras Cristian liberaba espacio. Cuando WSL vuelva se corre `experiments/B0/posterior.sh` y se completa esta sección.

Lo que ya se vio a mano en war (sin recibo; se repite con recibo en el posterior):
- `.lake/build/ir/` pesa unos 12 GB y casi todo son archivos `*.setup.json` de unos 6 MB cada uno. Cada uno trae la lista de todas las importaciones del módulo (`importArts`, con 10 294 entradas en el que se miró).
- **`lake` no necesita el `setup.json` después de compilar.** Se quitó el de `Development.AbelianVarietyTheory.Definitions.Divisors.IsUnifAt` y `lake build` de ese módulo dijo «Build completed successfully»: no lo recompiló ni volvió a crear el archivo. Después se devolvió a su lugar.
- Los `.olean` de los 2 020 módulos que había en ese momento sumaban 1,52 GB, con una mediana de 0,38 MB.

## Evidencia

| Archivo | Qué es |
|---|---|
| `evidence/B0/entorno.txt` | Fecha, máquina, `lean --version`, `lake --version`, y los hashes de `lean-toolchain` (`3aac669c…`), `lakefile.toml` (`b831ad8c…`) y `lake-manifest.json` (`fee57ee9…`) |
| `evidence/B0/{cache,statements,build}.tsv.gz` | El log de cada paso, con los segundos de cada línea |
| `evidence/B0/{cache,statements,build}.{typescript,timing}.gz` | La grabación de la terminal (`script -T`) |
| `evidence/B0/recursos.csv` | RAM, swap, carga, disco, `.olean` y RSS de `lean`, cada 15 s (141 muestras) |
| `evidence/B0/resumen.json` | Los veredictos y las mediciones de `resumen.py` (ver los puntos 1 y 2 de arriba) |
| `evidence/B0/video/b0-build.mp4` y `.gif` | El build en video: 28 minutos reales **acelerados 60×**, con pausas recortadas a 1 s (`b0-build.video.json`) |
| `evidence/B0/video/b0-cache.mp4` y `.gif` | La descarga de la caché: 5 minutos reales **acelerados 10×** |
| `evidence/B0/video/b0-recursos.svg` | La gráfica de módulos, RAM y disco por minuto |

![Recursos del piloto B0](../../evidence/B0/video/b0-recursos.svg)

## Qué NO dice

- Nada sobre si la prueba de Alpöge es correcta: los 2 014 módulos compilaron sin errores, pero faltan más de 173 000, y lo correcto se revisa de TC017 a TC023.
- Que la caché de Mathlib sea fiel: eso es TC022.
- Que el build completo vaya a tardar exactamente 42 a 47 h o a caber en el disco: son extrapolaciones de 28 minutos.
