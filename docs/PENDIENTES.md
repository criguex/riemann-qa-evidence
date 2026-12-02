English: [PENDIENTES.en.md](PENDIENTES.en.md)

# Pendientes, en orden

Lista única de lo que falta, para no publicar por publicar. Actualizada el 2026-12-02. Cada punto dice quién decide, qué hace falta y dónde está lo relacionado. Cuando algo se cierra, se tacha aquí y se anota en `docs/TRASPASO.md`.

## A. Decisiones de Cristian antes de publicar

| # | Qué | Por qué importa | Dónde |
|---|---|---|---|
| A1 | **Licencia** del repo (el de Navier-Stokes usa CC-BY 4.0) | Sin licencia, nadie puede reusar el trabajo legalmente | Raíz del repo |
| A2 | **Quitar datos de la red de casa** antes de hacer público: la IP de Tailscale de la Mac mini aparece en `docs/PLAN-fase-build.md`, su traducción y `docs/TRASPASO.md` (no en la evidencia) | Privacidad y seguridad | Esos tres archivos |
| A3 | **Fusionar el PR #2** (`alpoge-negativos` → `main`) y actualizar su descripción (el PR #1 ya está fusionado, no «superado») | Las páginas enlazan a `main`; hoy esos enlaces dan 404 | GitHub, PR #2 |
| A4 | **Hacer público el repo** y activar GitHub Pages (`.github/workflows/pages.yml` ya está) | Para que otros lo vean y lo repitan | Configuración del repo |
| A5 | **Publicar o no** los borradores: dos issues de herramientas y el mensaje para el Zulip de Lean | Aporte útil y concreto a la comunidad | `docs/borradores/` |

## B. Técnico, en war

| # | Qué | Estado | Dónde |
|---|---|---|---|
| B1 | **TC019-b y TC021 sin veredicto por memoria**: Comparator y los kernels independientes no caben con 40 GB | Opciones: subir WSL a ~56 GB (war tiene 64 físicos), una máquina más grande, un lean4export con la tabla de expresiones del tamaño final, o con-leche leyendo los `.olean` (TC021-c, por registrar) | Hallazgos 12 y 13 |
| B2 | **`ADN-Generation-Server` deshabilitada** desde el 2026-12-01 | Volver a habilitarla cuando termine la fase (`Enable-ScheduledTask` y `Start-ScheduledTask`) | `docs/TRASPASO.md` |
| B3 | **Windows Update en pausa** hasta el 2026-12-04 | Se reactiva solo; revisar que no reinicie en medio de una corrida | `docs/PLAN-fase-build.md` |
| B4 | **Export parcial de 23 GB** de TC021 en `~/fase-build-trabajo/main5.ndjson` | Borrarlo cuando Cristian decida | war |
| B5 | **Evidencia de B1-c** y tarea `AlpogeB1c` | Decidir si se trae al repo y borrar la tarea | `docs/TRASPASO.md` |

## C. Navier-Stokes sin fuerza (en `scientific-qa-evidence`)

| # | Qué | Estado |
|---|---|---|
| ~~C1~~ | ~~U9: puentes con el texto de Clay~~ | **Hecho (2-dic):** los 8 puentes demostrados en Lean, sin `sorry`, solo los 3 axiomas; (D) y ¬(B) **sin** la errata de la presión (la predicción decía que la necesitaban: predicción no cumplida). Rama `ns-unforced`, commits `e07a7c6` y `1993c8a` |
| ~~C2~~ | ~~Figura 3D de esa auditoría~~ | **Hecha (2-dic):** `scientific-qa-ns/docs/3d/explosion-sin-fuerza/` (español e inglés), commits `8f31c04` y `179cf20` (rama `ns-unforced`, local) |
| C3 | Subir la rama `ns-unforced` (plan, resultados, recibos) | Decisión de Cristian |
| C4 | Issue o comentario para el repo de los autores y mensaje para el Zulip | Por redactar cuando termine U9; decisión de Cristian |

## D. Orden y limpieza del repo

| # | Qué | Dónde |
|---|---|---|
| ~~D1~~ | ~~Figura 3D de la auditoría de Alpöge~~ | **Hecha (2-dic):** `docs/3d/auditoria-alpoge/` (español e inglés), commit `43d0d94` |
| D7 | **Motor 3D:** las dos figuras usan una opción nueva del motor (`stage.mark`, para no poner ✓ donde no hubo veredicto), en un commit local `707a184` de `~/Projects/explain-in-3d` (repo público, sin subir). Decidir si se sube; sin él, al reconstruir, ⏸ y 🔑 salen como ✓ | `~/Projects/explain-in-3d` |
| D2 | Errata en un registro previo (TC004: «h = 0,01 > w = 0,0377» debería ser «<»); no se edita, se anota | `prereg/TC004-…`, FINDINGS |
| D3 | Un escenario Gherkin mal formado desde el original (`features/alpoge/11-axiomas.feature`, línea 87) | `features/` |
| D4 | Las escenas animadas para niños solo están en español | `site/escenas/` |
| D5 | `TRAZABILIDAD.en.md` es traducción manual; `trazabilidad/registro.json` tiene estados viejos (TC019-b «pendiente de B1») | `trazabilidad/` |
| D6 | Las cifras de «2048 bits = el tamaño que se usa hoy» en la página para niños no están escritas así en el repo (solo en «Para grandes») | `site/prueba-gigante/` |
