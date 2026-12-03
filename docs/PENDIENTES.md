English: [PENDIENTES.en.md](PENDIENTES.en.md)

# Pendientes, en orden

Lista única de lo que falta, para no publicar por publicar. Actualizada el 2026-12-03. Cada punto dice quién decide, qué hace falta y dónde está lo relacionado. Cuando algo se cierra, se tacha aquí y se anota en `docs/TRASPASO.md`.

## A. Decisiones de Cristian antes de publicar

| # | Qué | Por qué importa | Dónde |
|---|---|---|---|
| ~~A1~~ | ~~**Licencia** del repo~~ | **Hecho (3-dic):** Apache-2.0 para el código y CC BY 4.0 para textos y datos (`113102e`); los README lo dicen y la sala 7 de la figura 3D la pone en verde | `LICENSE`, `LICENSE-CC-BY-4.0.txt`, `LICENSE_STATUS*.md` |
| ~~A2~~ | ~~**Quitar datos de la red de casa**~~ | **Hecho (3-dic):** la IP de Tailscale de la Mac mini salió de los archivos (`3f54f5c`); sigue en commits viejos y Cristian decidió dejar el historial como está | `docs/PLAN-fase-build.md`, su traducción y `docs/TRASPASO.md` |
| ~~A3~~ | ~~**Unir en `main` lo último de `alpoge-negativos`**~~ | **Hecho (3-dic):** PR #3 fusionado a las 15:19 UTC (`ea0091d`), 8 de 8 checks en verde | GitHub, PR #3 |
| ~~A4~~ | ~~**Hacer público el repo** y activar GitHub Pages~~ | **Hecho (3-dic):** público y Pages con `build_type: workflow` (comandos de Cristian); el despliegue 47141046506 salió en verde, https://criguex.github.io/riemann-qa-evidence/ y las escenas dan 200, y los 23 enlaces del sitio a `main` existen | Configuración del repo |
| A5 | **Publicar o no** los borradores: dos issues de herramientas (lean4export y Comparator) y dos mensajes para el Zulip de Lean (hilo de la hipótesis de Riemann e hilo de con-leche), al día con TC021-c2 y TC021-c3 | Aporte útil y concreto a la comunidad: el resultado de con-leche en una máquina modesta | `docs/borradores/` |

## B. Técnico, en war

| # | Qué | Estado | Dónde |
|---|---|---|---|
| B1 | ~~**¿`Main` demuestra exactamente el enunciado? ¿Otro kernel la acepta?**~~ Respondidas con con-leche: acepta los 5 teoremas (TC021-c2) y `--compare` confirma los 5 enunciados y rechaza el mutante (TC021-c3). Comparator, nanoda y lean4lean siguen sin veredicto en war por memoria | Opcional: repetirlos en una máquina con más memoria | Hallazgos 12, 13, 16 y 17 |
| B2 | **`ADN-Generation-Server` deshabilitada** hasta el viernes (pedido de Cristian, 2-dic) | La tarea `ADN-Rehabilitar-Viernes` la vuelve a habilitar y arrancar sola el **2026-12-04 a las 23:05** (hora de Colombia), para el generador de video del fin de semana. Borrar esa tarea después | war |
| B3 | **Windows Update en pausa** hasta el 2026-12-04 | Se reactiva solo; revisar que no reinicie en medio de una corrida | `docs/PLAN-fase-build.md` |
| B4 | ~~**Export parcial de 23 GB** de TC021 en `~/fase-build-trabajo/main5.ndjson`~~ | Borrado el 2-dic con acuerdo de Cristian (con los volcados de la caída de TC021-c, 2,6 GB) | war |
| B5 | **Evidencia de B1-c** y tarea `AlpogeB1c` | Decidir si se trae al repo y borrar la tarea | `docs/TRASPASO.md` |
| B6 | **C: de war casi lleno**: unos 33 GB libres, con `swap=64GB` de WSL en C: (un swap lleno nunca cupo). En TC021-c, C: se llenó y el kernel de WSL entró en pánico (F31); en TC021-c2 el freno de disco paró CMP a tiempo | 2-dic: borrados el export de 23 GB y los volcados (2,6 GB), y compactado el disco virtual de Ubuntu (349,5 GB) con diskpart: C: pasó de 30,7 a 52,2 GB libres (el disco virtual, de 349,5 a 328,2 GB). Si no alcanza: bajar el swap en `.wslconfig` o liberar más. La **MacBook** tiene 4,8 GB libres (99 %) | F31, `experiments/TC021-c/RESULTADOS-c2.md` |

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
| ~~D2~~ | ~~Errata en un registro previo (TC004: «h = 0,01 > w = 0,0377» debería ser «<»); no se edita, se anota~~ | **Hecho (2-dic):** anotada como F30 en `FINDINGS.md` y `FINDINGS.en.md`, sin tocar el registro; la traducción `prereg/en/TC004-…` lleva una nota al pie que remite a F30. Commit `84612d7` (rama `limpieza-d`) |
| ~~D3~~ | ~~Un escenario Gherkin mal formado desde el original (`features/alpoge/11-axiomas.feature`, línea 87)~~ | **Hecho (2-dic):** la línea de continuación se unió a su «Pero» (en español e inglés); con `gherkin-official` 39.0.0 se leen sin error los 26 features en español y los 26 en inglés (232 escenarios cada uno, como dice `features/README.md`). Commit `5faa693` |
| ~~D4~~ | ~~Las escenas animadas para niños solo están en español~~ | **Hecho (2-dic):** `site/escenas/en/` (las 6 escenas y el índice), armadas con el mismo dibujo y los textos de `site/escenas/fuente/en.py`; enlace de idioma en cada escena y en el índice, y enlaces desde `site/index.html`, los README y `docs/README`. Los GIF y MP4 siguen grabados en español. Commit `56da192` |
| ~~D5~~ | ~~`TRAZABILIDAD.en.md` es traducción manual; `trazabilidad/registro.json` tiene estados viejos (TC019-b «pendiente de B1»)~~ | **Hecho (2-dic):** estado y veredicto de TC019, TC020 y TC021 tomados de sus `RESULTADOS.md` (TC017 ya estaba al día), recibos de TC019-b/b2 y TC020-b/c enlazados; `TRAZABILIDAD.md` regenerado (`--comprobar` da 0) y las mismas filas traducidas a mano en `TRAZABILIDAD.en.md`. Commit `2c05a57` |
| ~~D6~~ | ~~Las cifras de «2048 bits = el tamaño que se usa hoy» en la página para niños no están escritas así en el repo (solo en «Para grandes»)~~ | **Hecho (2-dic):** ningún archivo del repo dice «el tamaño que se usa hoy»; se quitó de `site/prueba-gigante/` y `site/giant-proof/` («un candado grande y bien hecho»), y «Para grandes» dice de dónde sale 2048 bits (RSA-2048 del plan externo; claves de TC025 con FIPS 186-5 A.1.3). Commit `05222cb` |
| D8 | ~~**Escenas 4 a 6 desactualizadas**~~ | Hecho el 3-dic: los textos de las escenas 4 y 5 dicen lo que midió TC017-c, y la escena 6 se rehízo con lo medido (B1-b, TC017-c, TC021-c2 y TC021-c3), en español y en inglés; su GIF y su MP4 se grabaron de nuevo en war. Los dibujos de las escenas 4 y 5 no cambiaron | `site/escenas/fuente/` |
