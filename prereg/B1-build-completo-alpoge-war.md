# Prueba B1 · Build completo de la prueba de Alpöge en war

Registrado el 2026-11-25, después del piloto B0 y antes de lanzar el build completo.
Versión legible: [`features/alpoge/08-build-completo.feature`](../features/alpoge/08-build-completo.feature).

Uso de IA: lo escribe y lo lanza un asistente de IA (Claude Code en la Mac de Cristian, Opus 5.5) a pedido de Cristian Guerra, que aprobó lanzarlo («sí, dale con eso»). **No es una reproducción independiente.**

## Por qué

El build completo es la base de TC017 (axiomas), TC019 (Comparator), TC020 (trampas sembradas), TC021 (kernel independiente) y TC022 (caché envenenada).
B0 midió que tarda unas 42 a 47 h en war, que la RAM alcanza (10,2 GB de 30) y que el disco solo alcanza si se borran los `*.setup.json` de los módulos ya compilados.

## Entradas fijadas

- **El mismo directorio de trabajo de B0** (`/home/nse/alpoge_build/lean`), que es una copia del árbol `9631b4f0…49c7fc` y ya tiene 2 014 módulos compilados y la caché de Mathlib. **El build continúa desde ahí; no empieza de cero.** Se declara así.
- Lean `v4.33.1`, Mathlib `0df444a`, caché oficial de Mathlib (la prueba sin caché es TC022).
- Se lanza como **tarea programada de Windows**, para que no dependa de la Mac ni de una sesión de ssh.
- **Barrendero** (`barrendero.py`): cada 5 minutos borra los `*.setup.json` cuyo `.olean` ya existe y es más nuevo, y que tienen más de 2 minutos. Anota cuántos borró y cuántos bytes. Se apoya en lo medido en B0-posterior: `lake` no los necesita después de compilar.
- **Freno:** si el disco C: de Windows (visto desde `/mnt/c`) baja de **30 GB libres**, se manda `SIGINT` a `lake` y se anota en `freno.txt`. `lake` retoma lo que falte si se vuelve a lanzar, como B1-b.

## Hipótesis

| Id | Qué | Predicción | Regla |
|---|---|---|---|
| H1 | `lake build` (los 11 objetivos por defecto) | Termina con exit 0 y **0 líneas `error:`** | PASS si los dos se cumplen |
| H2 | Módulos | Al final hay un `.olean` por cada uno de los **175 187** `.lean` de `src/` (cifra de TC014) | PASS si son iguales; si no, se publica la diferencia |
| H3 | Disco | El freno nunca salta: C: no baja de 30 GB libres | PASS si `freno.txt` no existe |
| H4 | Barrendero | No provoca recompilaciones: ningún módulo aparece dos veces como `Built` en el log | PASS si hay 0 repetidos |
| H5 | Memoria | Ningún proceso muerto por falta de memoria (`oom_kill` sin cambio) | PASS si el delta es 0 |
| M1 · medición | Duración, ritmo por hora, RAM máxima, mínimo de C: libre, bytes que borró el barrendero | Sin predicción numérica. B0 estimó de 42 a 47 h y ~160 GB | Se publica tal cual |

## Qué NO dice

- **Exit 0 no es «demostrado»**: en este repo `sorry` y teoremas de tipo `False` ya compilaron con exit 0 (FINDINGS). Qué axiomas usa la prueba es TC017, y se mide sobre este build.
- Nada sobre la caché de Mathlib (TC022) ni sobre un kernel independiente (TC021).
- Si el build se corta (por el freno, un reinicio de Windows o un corte de luz), se declara y se sigue con otro id.
