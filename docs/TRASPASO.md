# Traspaso: estado al 2026-11-30 (para seguir en otra sesión)

Escrito por la sesión de Claude Code en la MacBook (obsidian-cris), con el contexto casi lleno. Rama de trabajo: `alpoge-negativos` (PR #2 hacia `main`). El PR #1 ya se fusionó en `main` (`f233940`).

> **Al día el 2026-12-03 (tarde).** La comunidad de Lean ya había verificado la prueba de Alpöge del 20 al 24-nov (declaración conjunta del 21-nov, math.mit.edu/~drew/grh) y otros revisaron la de Navier-Stokes antes que nosotros (Sebastián Rodrigo, 8-sep; con-leche). Desde hoy los dos repos y el perfil lo dicen: lo nuestro es el **método y la reproducibilidad**, no un veredicto nuevo. Riemann: `d7971af` en `main`. Navier-Stokes: PR #8 fusionado (`0cfb027`), descripción del repo cambiada. Perfil `criguex`: `c50877c`. El borrador de Zulip pasó a la versión 2 (el método, con crédito a la comunidad); la versión 1 no se publica. **Falta:** que Cristian publique la versión 2 en un tema nuevo del canal «Riemann Hypothesis»; ver la figura 3D en el navegador.

> **Al día el 2026-12-03 (mañana, después de reiniciar).** Del bloque de las 10:05:
> 1. **scientific-qa-evidence:** Pages publicó `main` (`63f3ff0`), `https://criguex.github.io/scientific-qa-evidence/animations/` da 200 y carga `rc.html` y `docs/assets/flow-scene.gif`, y los 14 GIF de la portada están en `main`. CI de `main`: **8 de 8 en verde** (run 47133137186, intento 2). En el primer intento GitHub canceló `verify (macos-latest, 3.9)` a los 21 min porque no consiguió un runner de macOS arm64 (falta de capacidad, no un test); relanzado solo ese job, pasó.
> 2. **Riemann:** (a) hecho: la línea de licencia de `README.md` y `README.es.md` dice Apache-2.0 + CC BY 4.0 y remite a `LICENSE_STATUS*.md`. (b) hecho: la sala 7 de la figura 3D tiene la licencia en verde (`datos.js`, `datos-en.js`), reconstruida con el motor en `707a184`; **falta verla en el navegador** (la MacBook estaba con presión de memoria; ver `docs/3d/auditoria-alpoge/LEEME.md`). (c) hecho: `docs/alpoge/REVISION-remark.md` pasa A4 y A5 a «medida, y coincide» con B1-b, TC017-c, TC020, TC021-c2 y TC021-c3 (8 medidas, 0 pendientes, 17 no comprobables), con lo que no dice; el Gherkin `features/alpoge/09-…` y su versión en inglés, igual (232 + 232 escenarios se leen con gherkin-official 39.0.0). `verificar.py`: 6 de 6, huella `51D7-B980-598B`. (d) el PR #2 ya se había fusionado (3-dic, 01:23 UTC); los 34 commits siguientes entraron con el **PR #3, fusionado el 3-dic a las 15:19 UTC** (`ea0091d`, 8 de 8 checks en verde). **Público desde el 3-dic** (comandos de Cristian con `!`): Pages con `build_type: workflow`, despliegue 47141046506 en verde, https://criguex.github.io/riemann-qa-evidence/ abre y los 23 enlaces del sitio a `main` existen. Lo que sigue es el reply de Zulip (punto 3). Desde ahora, todo push a este repo lo corre Cristian.

> **Al día el 2026-12-03 a las 10:05 hora de Colombia (Cristian reinicia la MacBook).** Qué sigue, en orden:
> 1. **scientific-qa-evidence:** el PR #7 (portada con los 14 GIF y las escenas interactivas publicadas en Pages) se fusionó en `main` el 3-dic a las 14:59 UTC (commit `63f3ff0`). Falta comprobar que el CI de `main` salga en verde y que `https://criguex.github.io/scientific-qa-evidence/animations/` abra. La rama `ns-unforced` sigue sin subir (decisión aparte).
> 2. **Riemann, antes de hacerlo público:** (a) la línea «Licencia: todavía no se ha elegido» de `README.md` y `README.es.md` (línea 277) debe decir Apache-2.0 + CC BY 4.0 (ya están `LICENSE`, `LICENSE-CC-BY-4.0.txt`, `LICENSE_STATUS*.md` y `CITATION.cff`, commit `113102e`); (b) la sala 7 de la figura 3D (`docs/3d/auditoria-alpoge/datos.js` y `datos-en.js`) pone la licencia en rojo: pasarla a verde y reconstruir con el motor explain-in-3d; (c) `docs/alpoge/REVISION-remark.md` sigue con A4 y A5 «pendientes de TC019 y TC021»: ponerlos al día con con-leche (TC021-c2 y TC021-c3); (d) unir `alpoge-negativos` en `main` (PR) y que Cristian corra los comandos para hacerlo público y activar Pages (el sistema de permisos bloquea a Claude para subir a repos públicos; Cristian los corre con `!`). Decisión de Cristian: el historial con la IP de Tailscale se deja como está.
> 3. **Zulip:** mandar el reply del hilo de con-leche (versión final en `docs/borradores/zulip-hilo-con-leche.md`), al final, cuando todo lo anterior esté hecho.
> 4. ADN vuelve sola el viernes 4-dic a las 23:05 (tarea `ADN-Rehabilitar-Viernes`; borrarla después). La MacBook tiene ~4,8 GB libres.

> **Al día el 2026-12-03 (01:15 hora de Colombia).** Lo de abajo es el estado del 30-nov; lo nuevo:
> - **con-leche respondió las dos preguntas que war no podía contestar:** acepta los 5 teoremas de `Main` (TC021-c2, hallazgo 16) y `--compare` confirma que demuestran exactamente los enunciados del desafío, y rechaza el mutante M1 (TC021-c3, hallazgo 17). TC019 y TC021 siguen sin veredicto con Comparator, nanoda y lean4lean (memoria).
> - **Disco de war:** en TC021-c, C: se llenó y el kernel de WSL entró en pánico (F31). Toda corrida pesada lleva `experiments/TC021-c/freno_c.py` (para si C: baja de 8 GB). El 2-dic se borraron `main5.ndjson` y los volcados, y se compactó el disco virtual de Ubuntu (C: con 52 GB libres al empezar TC021-c3 y 43,7 GB al terminar).
> - **war:** el clon toma el repo de `/home/nse/alpoge_piloto/rqa.bundle` (mandar un bundle incremental desde la Mac); entrar con `ssh criguex@war`. ADN deshabilitada hasta el viernes 4-dic a las 23:05 (tarea `ADN-Rehabilitar-Viernes`; borrarla después). Tareas `AlpogeTC021c`, `AlpogeTC021c2` y `AlpogeTC021c3` terminadas.
> - Pendientes y decisiones de Cristian: `docs/PENDIENTES.md` (B6: disco de war y de la MacBook; scientific-qa-evidence: portada sin subir, CI y animaciones).

## Dónde va cada cosa

| Qué | Estado | Dónde |
|---|---|---|
| B1 (build completo, 30 GB) | Cortado el 28-nov: WSL llegó a su tope de memoria. Última muestra: 160 830 `.olean`, 0 errores. Sin recibo final | war: `/home/nse/riemann-qa-evidence/evidence/B1/B1/` (sin commitear todavía) |
| **B1-b (48 GB, 6 hilos)** | **Terminó: exit 0, 175 187 de 175 187 `.olean`, 0 líneas `error:`, H1 a H5 PASS**, 38 717 s, terminó el 2026-11-29 a las 07:00 UTC | war: `evidence/B1/B1-b/` (recibo `B1-b.run.json`, `resumen.json`), **sin commitear todavía** |
| B1-c (40 GB, 9 hilos) | Lanzado el 29-nov por error, después de que B1-b terminara: solo repasa lo ya compilado. Se declara como confirmación | war: tarea programada `AlpogeB1c`, `evidence/B1/B1-c/` |
| El árbol compilado | 175 187 módulos | war: `/home/nse/alpoge_build/lean` (`.lake/build`, ~80 GB de `.olean`; los `setup.json` los borró el barrendero) |
| **TC017 (war)** | **Hecho el 30-nov (cuenta TC017-c)**: los 5 teoremas y todo el proyecto, solo los tres axiomas; H7 falla (guardián sin las opciones del lakefile). TC017 y TC017-b pararon A2 por dos cuellos de la herramienta (F22, F23) | `experiments/TC017/RESULTADOS.md`, `evidence/TC017-c/` |
| **TC019-b y TC019-b2 (war)** | **Sin veredicto (30-nov).** TC019-b: Comparator no corrió (F25). TC019-b2: `base` exportó 23 GB de `Main` sin terminar, llenó los 64 GB de swap y la paré a las 3,1 h; M1 a C2 no corrieron (decisión de Cristian). Comparator no cabe en war con `Main` | `experiments/TC019/RESULTADOS.md`, `evidence/TC019-b2/LEEME.md` |
| **TC021 (war)** | **Sin veredicto (1-dic).** K0 vale (los 3 kernels responden). El export de `Main` se atascó a los 23 GB (la tabla de lean4export se duplica en 402 653 184 expresiones con todo en swap); parado a las 3 h 16 min con acuerdo de Cristian. El export parcial queda en war, `~/fase-build-trabajo/main5.ndjson` (23 GB) | `experiments/TC021/RESULTADOS.md`, `evidence/TC021/LEEME.md` |
| **TC020 (war)** | **Hecho (2-dic): 21 de 21 como se predijo** (T1 y T2 en TC020-b; T3 repetida en TC020-c porque la primera quitaba una línea de `BuildAid/D1.lean`, F29). `#print axioms` del teorema final no ve ninguna trampa; `axiomas-entorno-c` y `leanchecker` juntos, las 3 | `experiments/TC020/RESULTADOS.md` |
| TC017-macmini, TC019-a | Hechos (Mac mini) | `experiments/TC017/RESULTADOS.md`, `experiments/TC019/RESULTADOS.md` |

## Lo que falta, en orden (una sola cosa pesada a la vez en war)

1. **Subir B1 y B1-b al repo.** Hecho el 29-nov: `evidence/B1/B1/`, `evidence/B1/B1-b/` y `experiments/B1/RESULTADOS.md`. Falta traer `evidence/B1/B1-c/` cuando Cristian lo decida.
   - Traer `evidence/B1/B1` y `evidence/B1/B1-b` desde war por tar. B1 tiene `build.tsv` (182 MB) y `build.typescript` (164 MB) sin comprimir: comprimirlos con gzip antes del commit (B1 no tiene recibo).
   - Escribir `experiments/B1/RESULTADOS.md` (B1 cortado y declarado, B1-b PASS, B1-c confirmación), con los estados en `features/alpoge/08-build-completo.feature`.
   - Actualizar `docs/HALLAZGOS.md` («¿Compila entera?» → sí), la estación 8 (`site/datos/generar_alpoge.py` se detiene adrede si existe `evidence/B1`: enseñarle a leer B1-b) y `trazabilidad/registro.json`.
   - Regenerar Merkle; `verificar.py` debe dar 6 de 6.
2. **Antes de la fase final en war,** cuando no corra nada: memoria de WSL y swap. Hoy `.wslconfig` dice `memory=40GB` y `autoMemoryReclaim=dropcache`. La sesión de Riemann en la nube propuso agregar `swap=64GB`: **lo decide Cristian**. Reiniciar WSL con `wsl --shutdown`: el clasificador de permisos de Claude Code puede pedir que lo corra Cristian.
3. ~~TC017 (war)~~ (hecho el 30-nov) → ~~TC019-b / TC019-b2~~ (sin veredicto, memoria) → ~~TC021~~ (sin veredicto, memoria) → ~~TC020~~ (hecho, 21 de 21) → **auditoría de Navier-Stokes sin fuerza en `scientific-qa-evidence` (lo siguiente; plan en la rama local `ns-unforced`)**, cada uno con su registro previo ya commiteado. Cada corrida va como tarea programada de Windows (modelo: `experiments/TC017/lanzar_war_c.sh` y la tarea `AlpogeTC017c`, ya borrada), con recibo `tools/evidencia.py` y log sellado. Cada resultado va a `docs/HALLAZGOS.md`, aunque falle o sobreviva algo.
4. Actualizar la descripción del PR #2: el #1 ya está fusionado, no «superado».

### Antes de TC019-b (lecciones de TC017, 30-nov)

- **Lectura anticipada del disco de WSL:** `echo 128 > /sys/block/sdd/queue/read_ahead_kb` (como root, `wsl -u root`). Viene en 8 192 y con eso importar `Main` tarda 44 a 59 min en vez de 5 a 7,5. Se pierde cada vez que WSL se apaga (pasa solo, al quedarse sin procesos): el 30-nov, al terminar TC017-c, ya había vuelto a 8 192. Ponerlo justo antes de lanzar, revisar con `cat` y declararlo en el registro previo.
- **El clon de war está en `47e7a70`** (con la evidencia de TC017 ya commiteada; quedan sin commitear `evidence/B1/B1-c/`, los logs grandes sin comprimir de B1 y de las tres corridas de TC017, y los `.out` crudos, que `.gitignore` excluye).
- **Memoria comprometida de Windows, no la física:** con WSL lleno, Windows quedó con 0,7 a 3,3 GB de memoria virtual libre (`Win32_OperatingSystem.FreeVirtualMemory`) y sshd cortó 9 min con 10,7 GB físicos libres. Stable Diffusion Forge (`python … launch.py --api --port 7860`, desde el 25-nov) ocupa 17,7 GB comprometidos y ComfyUI 2,2 GB: **preguntarle a Cristian si se cierran antes de TC019-b**, que guarda el export entero en memoria.
- **Herramientas de TC019, TC020 y TC021:** probarlas con un entorno grande antes (o medir con dos tamaños): `axiomas-entorno` tenía dos cuellos que solo aparecieron con `Main` (F22, F23). Cualquier uso de `env.header.moduleNames` dentro de un recorrido de constantes es O(constantes × módulos).
- **Guardianes que reelaboran archivos de Alpöge:** pasar las `leanOptions` y `moreLeanArgs` del lakefile (`experiments/TC017/guardian_b.py` lo hace con `--opcion=`). Sin ellas, `CutMainCpt.lean` no compila (FINDINGS, «Fase con build, war»).
- **Para parar un proceso de una corrida:** su PID exacto, no `pgrep -f` (F24).
- Queda la tarea programada `AlpogeB1c` en war (lista, sin correr): no la creé yo; borrarla cuando Cristian decida qué hacer con `evidence/B1/B1-c/`.

## Accesos

- **war:** `ssh criguex@war` (Windows), y `wsl -u nse -e bash -s < script` (los comandos con `|` o `$` van por stdin, porque `cmd` los rompe). PowerShell: `powershell -NoProfile -Command -` por stdin, **una instrucción por línea**.
  - Si Windows queda con menos de unos 5 GB libres, sshd corta las conexiones (pasó con 48 GB). Windows Update está en pausa hasta el 2026-12-04.
- **guerra:** `ssh criguex@guerra`, WSL con el usuario `cris`. C: tiene unos 10 GB libres y su disco de WSL no se encoge.
- **Mac mini:** `ssh cris@<mac-mini>`.
  - Por ssh, `claude` no tiene la sesión iniciada (llavero). Para abrir una sesión allá: copiar un `.command` y hacer `open ~/x.command`, que la abre en la sesión gráfica.
  - Herramientas de la fase final en `~/Projects/fase-build-herramientas`, Mathlib propio en `~/Projects/tc022a-lean/B`.
  - Sesiones con Remote Control abiertas el 29-nov: «EVA · comentarios de Santiago» y «Mac mini · gestión».
- **MacBook:** al límite (16 GB). El vigía `~/.local/bin/vigia-recursos.sh --chequear` está instalado desde el 25-nov. Nada pesado aquí.

## Reglas que no cambian

- Registro previo commiteado antes de correr; recibo con `tools/evidencia.py`; si una corrida sale mal, se repite con otro id y se anota en `experiments/G2/corridas-repetidas.tsv`. Nunca se mueven archivos de un recibo (F9).
- Lo que no se versiona va fuera de `evidence/`, `experiments/`, `prereg/` y `plan-externo/` (F14).
- Ninguna cifra de memoria. Todo lo hace una IA: no es una revisión independiente.
- **Correo de los commits:** desde el 29-nov, este repo firma con `criguex@gmail.com` (`git config --local`; decisión de Cristian). Los commits anteriores quedaron con el correo de EVERTEC del `~/.gitconfig` global: no se reescribe el historial porque los recibos y Merkle citan sus SHA.

### Antes de TC021 (lecciones de TC019-b2, 30-nov)

- **El export del cierre de `Main` pasa de 23 GB** (TC019-b2 lo cortó a los 23,04 GB sin terminar). lean4export usaba ~32 GB propios a esa altura. TC021 lo escribe a disco (697 GB libres), así que el paso X debería terminar, pero sus revisores (nanoda, lean4lean, `ReplayExport.lean`) cargan el export en memoria: en la prueba de humo, de 2 a 5,5 veces el tamaño del archivo. Con más de 23 GB, probablemente no caben en 40 GB + 64 de swap. Un revisor sin memoria no se cae: se queda sin avanzar (como Comparator), y los `timeout` de TC021 son de 12 y 24 h.
- `ReplayExport.lean` corre con `lean --run` (el parser de lean4export, interpretado).
- **`ADN-Generation-Server` vuelve sola** (tiene un disparador con 30 s de retraso): el 30-nov la paré a las ~16:40 UTC y volvió a las 18:31 con Forge (15,5 GB comprometidos) y ComfyUI. Desde ahí, Windows tuvo de 1,3 a 2,9 GB comprometidos libres (F26). Antes de TC021: pararla otra vez (o deshabilitarla, si Cristian quiere) y comprobar que Forge, ComfyUI y el supervisor no están.
- **Otras cargas en war:** el 30-nov, de 18:35 a 18:57 UTC, corrió `/home/nse/pvsnp-lean-audit/correr.sh` (otro proyecto) con su propio Comparator, en medio de TC019-b2. Mirar `ps` antes de lanzar y que el vigía avise si aparece otra.
- **El clon de war está en `2e88915`** más la evidencia de TC019-b2 sin commitear allá (ya está en el repo, comprimida, desde la MacBook). Los bundles incrementales van a `/home/nse/alpoge_piloto/` y se aplican con `git fetch <bundle> alpoge-negativos` y `merge --ff-only` (si hay archivos sin seguimiento iguales, comprobar el SHA-256 y `reset --hard`, como el 30-nov).
- `read_ahead_kb` y la memoria comprometida, como antes de TC019-b.

### Después de TC021 (1-dic)

- **ADN-Generation-Server está deshabilitada** desde el 30-nov (decisión de Cristian): hay que habilitarla al terminar la fase (`Enable-ScheduledTask ADN-Generation-Server` y `Start-ScheduledTask`).
- **Para revisar `Main` con Comparator o con otros kernels hace falta más memoria.** Opciones para Cristian: subir WSL a ~56 GB (war tiene 64 físicos; con ADN apagada alcanza; requiere `wsl --shutdown`), una máquina con más RAM, o un lean4export con `visitedExprs` creada de 2³⁰ o 2³¹ casillas desde el principio (cambio de herramienta, con su registro).
- El export parcial de TC021 (23 GB) ocupa disco en war; se puede borrar cuando Cristian decida.

### Auditoría de Navier-Stokes sin fuerza (2-dic, en curso)

- Vive en **`scientific-qa-evidence`**, rama local **`ns-unforced`** (worktree `~/Projects/scientific-qa-ns`; **no está subida**: Cristian tiene que decidir si el plan se publica). Plan registrado antes de correr: `experiments/unforced-blowup/PLAN.md` (+ `.es.md`, adenda 1). Resultados parciales: `RESULTS.md` (+ `.es.md`), commit `c8f01ef`. Ese repo firma con `criguex3@gmail.com` (su configuración local).
- En war: `/home/nse/unforced` (clon `tristanbuckmaster/navier-stokes` en `ad53419`, scripts, `run/` con recibos), tarea `QAUnforcedNS`.
- Hecho: U1 compila (2 270 módulos, 0 errores), U2, U3 (solo 3 axiomas), U4 y U5 (Comparator 6 de 6, también con nanoda), U6 (4 mutantes rechazados, control aceptado), U8. U7: los tipos muestran que todo teorema de explosión es condicional; la búsqueda en todo el entorno se repite como `u7b` (error de tipos en mi script, corregido). U10: `leanchecker` y lean4lean aceptan `Solution` (813 127 declaraciones). U9: los 8 puentes con el texto de Clay demostrados (commits `e07a7c6`, `1993c8a`). **La auditoría está completa**; falta solo la decisión de publicar (ver `docs/PENDIENTES.md`).
- Al terminar: traer `run/` otra vez, completar RESULTS, y borrar la tarea `QAUnforcedNS`.
- `ADN-Generation-Server` sigue **deshabilitada** (decisión de Cristian del 1-dic): habilitarla al terminar la fase.

- **2-dic, 21:12 (Colombia):** ADN estaba corriendo otra vez; Cristian pidió apagarla hasta el viernes. Quedó deshabilitada, y la tarea `ADN-Rehabilitar-Viernes` la rehabilita y arranca el 2026-12-04 a las 23:05. TC021-c (con-leche) corre en war desde el 3-dic 01:42 UTC, con límite el viernes 23:00.
