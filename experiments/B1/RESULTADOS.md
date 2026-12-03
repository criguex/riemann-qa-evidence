# B1 · Resultados: la prueba de Alpöge compila entera (en B1-b)

Registros previos:
- B1: [prereg/B1-build-completo-alpoge-war.md](../../prereg/B1-build-completo-alpoge-war.md), commit `2b39293`.
- B1-b: [prereg/B1-b-build-completo-con-48gb.md](../../prereg/B1-b-build-completo-con-48gb.md), commit `fb1c59c`.
- B1-c: [prereg/B1-c-build-con-40gb-y-9-hilos.md](../../prereg/B1-c-build-con-40gb-y-9-hilos.md), commit `0a8fe4b`.

Versión legible: [features/alpoge/08-build-completo.feature](../../features/alpoge/08-build-completo.feature).

Uso de IA: lo diseñó, lo lanzó y lo resume un asistente de IA (Claude Code, Opus 5.5) a pedido de Cristian Guerra. **No es una reproducción independiente.**

## En una línea

**Con B1-b, los 175 187 módulos de la prueba de Alpöge compilan en war con exit 0 y 0 líneas `error:`; H1 a H5 PASS, y también H5b.** Hicieron falta dos corridas: B1 se cortó el 28-nov por la memoria de WSL, y B1-b retomó desde los `.olean` que B1 dejó. **Compilar no es demostrar**: qué axiomas usa, si un kernel independiente la acepta y si prueba exactamente el enunciado lo deciden TC017 a TC021.

## Dónde y con qué corrió

- **Máquina:** war, WSL2 Ubuntu 24.04 (kernel `6.18.33.2-microsoft-standard-WSL2`), 12 hilos. Lean `v4.33.1` (`819816b2`), Lake `5.0.0`, Mathlib `0df444a` con su caché oficial.
- **Directorio:** el de B0, `/home/nse/alpoge_build/lean`, con 2 020 `.olean` al empezar B1 (`evidence/B1/B1/entorno.txt`).
- **Cómo se lanzó:** cada corrida, como tarea programada de Windows (`lanzar.sh`, `lanzar_b.sh`, `lanzar_c.sh`).

| Corrida | Memoria de WSL | Hilos | Recibo | Desde → hasta (UTC) | Final |
|---|---|---|---|---|---|
| B1 | 30 GB (sin `.wslconfig`) | por defecto (12) | **ninguno**: se cortó | 2026-11-25 21:26 → 2026-11-28 ~20:13 (última muestra) | cortada en 160 830 `.olean`, 0 errores |
| **B1-b** | 48 GB | `LEAN_NUM_THREADS=6` | `evidence/B1/B1-b/B1-b.run.json` (repo en `476f1f0`, `cambios_sin_commit: true`) | 2026-11-28 20:15:32 → 2026-11-29 07:00:49 | **exit 0, 175 187 de 175 187** |
| B1-c | 40 GB, `autoMemoryReclaim=dropcache` | `LEAN_NUM_THREADS=9` | todavía no está en el repo | lanzada el 29-nov, después de que B1-b terminara | confirmación; sin resultados en el repo todavía |

**`cambios_sin_commit: true` en B1-b:** el repo de war tenía sin commitear la carpeta `evidence/B1/`, con lo de B1 y lo que B1-b iba escribiendo. Las cuatro entradas del recibo (`build_b.sh`, `barrendero.py`, `resumen.py`, `sellar.py`) tienen en este commit el mismo SHA-256 que el recibo.

**Hashes:** traje `evidence/B1/B1/` y `evidence/B1/B1-b/` de war con `tar` el 29-nov. Los SHA-256 de los 24 archivos coinciden con un `sha256sum` hecho en war, y los 12 archivos que nombra `B1-b.run.json` (2 salidas y 10 resultados) cuadran con el recibo.

## B1: cortada el 28-nov (declarado)

- **Qué pasó:**
  - B1 arrancó el 2026-11-25 a las 21:26:46 UTC.
  - El 2026-11-28, hacia las 19:45 UTC, WSL no respondía ni a `/bin/echo`, y `vmmemWSL` estaba en **30,8 GB**, el tope de WSL sin `.wslconfig`.
  - Se reinició WSL con `wsl --shutdown`, lo que cortó B1. Está declarado en `prereg/B1-b-…`, antes de relanzar.
- **Lo que dejó:**
  - B1 no dejó recibo ni `resumen.json`. `B1.out` solo tiene la línea de inicio.
  - `oom.txt` tiene solo la lectura inicial (0), porque la final no llegó a escribirse.
- **Hasta el corte:**
  - La última muestra de `recursos.csv` es de las 20:13 UTC del 28-nov: **160 830 `.olean`**. B1-b empezó con esa misma cifra (`evidence/B1/B1-b/entorno.txt`). El `.feature` decía 142 401: era la última lectura del 27-nov a las 16:44 UTC, y B1 siguió avanzando despacio después.
  - El log (`build.tsv`) tiene **158 810 módulos `Built`, 0 líneas `error:` y 0 módulos repetidos**.
  - El freno no saltó: C: nunca bajó de **129,2 GB** libres.
  - El barrendero borró 160 826 `setup.json`, unos **984 GB**: lo que B0 había estimado que no cabría.
  - La RAM usada en WSL llegó a **19,8 GB** y el swap a **8,0 GB** (`recursos.csv`). El tamaño total del swap no quedó anotado. Que el corte haya sido por memoria es la lectura más probable, y no está comprobada.
- **Ritmo:**
  - En las primeras 13 horas, medido hora por hora, de 67 a 94 `.olean`/min, por encima de los 62 a 68 de B0.
  - Desde el 27-nov fue bajando, y en las últimas 5 horas iba a 1 por minuto.
- **Tres cambios en la copia del repo, solo de forma:**
  - `build.tsv` (182 MB), `build.typescript` (164 MB) y `build.timing` (16 MB) se comprimieron con `gzip -9 -n` antes del commit. Eso los deja como los de B1-b: `resumen.py` ya lee `build.tsv.gz`.
  - Se borró `.corriendo`, un archivo vacío que la corrida usa para saber que sigue viva. Quedó porque B1 se cortó.
  - **B1 no tiene recibo, así que ningún hash registrado cambia.** Los SHA-256 de los tres archivos sin comprimir, tal como estaban en war:

| Archivo en war | SHA-256 sin comprimir | En el repo |
|---|---|---|
| `build.tsv` | `aaeab64a247149ffa4ef530848bff6d7e312ea2681807d2f9b4132fcc99aff2b` | `build.tsv.gz` |
| `build.typescript` | `75f0afd30c183a4c08a59b46140c424b42113c8fa75eeb70cf53fa3d69cdef1c` | `build.typescript.gz` |
| `build.timing` | `a224eb955a4e14253d2f1464e0020e78288824751f9329edf5c9ebb84ac2065a` | `build.timing.gz` |

(`gunzip -c build.tsv.gz | sha256sum` da el mismo hash.)

**Veredictos de B1 como corrida:**
- H1 y H2 FALLAN porque se cortó, no por errores: no hay código de salida, y quedaron 160 830 de 175 187 `.olean`.
- H3 y H4 se cumplieron hasta el corte.
- H5 no se puede decidir, porque falta la lectura final de `oom_kill`.

## B1-b: veredictos (`evidence/B1/B1-b/resumen.json`)

| Id | Predicción | Observado | Veredicto |
|---|---|---|---|
| H1 | `lake build` termina con exit 0 y 0 líneas `error:` | exit 0; 0 líneas `error:` en 2 336 314 líneas de log | **PASS** |
| H2 | 175 187 `.olean`, uno por cada `.lean` de `src/` | 175 187 `.olean` y 175 187 `.lean` (`oleans_final.txt`) | **PASS** |
| H3 | El freno no salta (C: ≥ 30 GB libres) | `freno` nulo; C: libre mínimo **108,7 GB** | **PASS** |
| H4 | Ningún módulo `Built` dos veces dentro de B1-b | 14 357 módulos `Built`, 0 repetidos | **PASS** |
| H5 | `oom_kill` no cambia | delta 0 (`oom.txt`: 0 y 0) | **PASS** |
| H5b | La memoria disponible nunca baja de 2 GB: `memoria.txt` no existe | `memoria.txt` **no existe**. Mínimo en `recursos.csv`: **36,2 GB** disponibles | **PASS** |

`resumen.py` no evalúa H5b: el registro previo la puso dentro de H5. Aquí se agrega a mano, desde los archivos.

**Cuadre con B1:**
- Son 14 357 módulos `Built` en B1-b, 158 810 en B1 y los 2 020 de B0, que suman 175 187.
- B1-b empezó en 160 830 `.olean` y terminó en 175 187: la diferencia es 14 357.
- Ningún módulo aparece como `Built` en B1 **y** en B1-b. El barrendero no provocó recompilaciones entre corridas.

## Mediciones (M1)

| Medida | B1-b | De dónde sale |
|---|---|---|
| Duración | **38 717 s** en el recibo (10,75 h); el `lake build`, 38 634 s | `B1-b.run.json`, `resumen.json` |
| Ritmo medio | 14 357 módulos en 643,9 min: **22,3 por minuto** | `resumen.json` |
| Ritmo por hora | 36, 16, 13, 32, 45, 47 y 43 por minuto en las primeras 7 horas. Después 5,5, y **casi 0 en las últimas 3 h 40 min** | `recursos.csv` |
| Los últimos módulos | De 30 a 36 min cada uno, uno tras otro: `CharacterBoxes.MainConclusion` 2 016 s, `Supplements.Kernels.MainTheorems` 1 858 s, `…MainTheoremsCritical` 1 865 s, `…MainTheoremsAll` 1 797 s y **`Main` 1 947 s** | `build.tsv.gz` |
| RAM usada máxima en WSL | **10,8 GB** de 48 | `resumen.json` |
| Swap máximo | 6,5 GB, con 36 GB o más siempre disponibles | `recursos.csv` |
| Procesos `lean` a la vez | máximo **6**, el mismo número que `LEAN_NUM_THREADS` (el registro previo dudaba de que esa variable los limitara) | `recursos.csv` |
| C: libre mínimo | **108,7 GB** | `resumen.json` |
| Barrendero | **14 361** `setup.json` borrados, **105,1 GB** | `resumen.json`, `barrendero.csv` |
| `.lake/build` al final | 101 245 814 471 bytes (**101,2 GB**), más 7,6 GB de `.lake/packages` | `lake_du.txt` |

**Contra la estimación de B0:**
- **Tiempo:** B0 estimó de 42 a 47 h. Sumando B1 (unas 70,8 h hasta el corte) y B1-b (10,75 h), el build tardó unas **81 h**. El ritmo no se mantuvo, como ya advertía B0.
- **Disco:** B0 estimó unos 160 GB sin `setup.json`. Medido: unos **109 GB** (101,2 de `build` y 7,6 de `packages`).

**Sobre el «8 por minuto» del registro previo de B1-c:**
- Fue una lectura corta, cerca de las 23:00 UTC del 28-nov. Por horas, B1-b iba a 13 o 16 por minuto en ese tramo.
- El registro previo de B1-c decía que se reiniciaría WSL y que eso cortaría B1-b. **No pasó**: `B1-b.out` tiene un solo arranque, `recursos.csv` no tiene huecos y B1-b terminó sola.

## B1-c: confirmación, sin resultados todavía

- **Cuándo se lanzó:** el 29-nov, después de que B1-b terminara. No había nada que compilar: solo repasa el árbol ya compilado, y queda como **confirmación**.
- **Qué falta:** su carpeta `evidence/B1/B1-c/` todavía no está en el repo. Cuando se traiga, se anota aquí.
- **H6 y H7 no aplican:** H6 (ritmo de compilación mayor que el de B1-b) y H7 (Windows con 8 GB libres o más mientras compila) suponían módulos por compilar, y ya no quedaba ninguno. Se declara aquí, antes de traer su evidencia.
- **El escenario** `@CA-B1c.1` queda `@pendiente`.

## Qué NO dice

- **Compilar no es demostrar.** En este repo, `sorry` y teoremas de tipo `False` ya compilaron con exit 0 (FINDINGS). Exit 0 y 0 errores dicen que Lean aceptó cada módulo con lo que el módulo declara. No dicen si usa «créeme» escondidos: axiomas extra, `sorry` o `native_decide`. Lo deciden:
  - **TC017:** los axiomas, recalculados desde las pruebas.
  - **TC019-b:** Comparator, contra el desafío.
  - **TC020:** las trampas en el fondo del cierre.
  - **TC021:** kernels independientes.
- **Nada sobre la caché de Mathlib:** se usó la oficial, y eso es TC022.
- **Que la causa del corte de B1 sea la memoria:** es la lectura más probable, sin comprobar.
- **Nada sobre otras máquinas:** es un build en una máquina (war), con un directorio que viene del piloto B0.
- **No es una reproducción independiente:** lo corrió una IA.
