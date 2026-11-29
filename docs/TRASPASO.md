# Traspaso: estado al 2026-11-29 (para seguir en otra sesión)

Escrito por la sesión de Claude Code en la MacBook (obsidian-cris), con el contexto casi lleno. Rama de trabajo: `alpoge-negativos` (PR #2 hacia `main`). El PR #1 ya se fusionó en `main` (`f233940`).

## Dónde va cada cosa

| Qué | Estado | Dónde |
|---|---|---|
| B1 (build completo, 30 GB) | Cortado el 28-nov: WSL llegó a su tope de memoria. Última muestra: 160 830 `.olean`, 0 errores. Sin recibo final | war: `/home/nse/riemann-qa-evidence/evidence/B1/B1/` (sin commitear todavía) |
| **B1-b (48 GB, 6 hilos)** | **Terminó: exit 0, 175 187 de 175 187 `.olean`, 0 líneas `error:`, H1 a H5 PASS**, 38 717 s, terminó el 2026-11-29 a las 07:00 UTC | war: `evidence/B1/B1-b/` (recibo `B1-b.run.json`, `resumen.json`), **sin commitear todavía** |
| B1-c (40 GB, 9 hilos) | Lanzado el 29-nov por error, después de que B1-b terminara: solo repasa lo ya compilado. Se declara como confirmación | war: tarea programada `AlpogeB1c`, `evidence/B1/B1-c/` |
| El árbol compilado | 175 187 módulos | war: `/home/nse/alpoge_build/lean` (`.lake/build`, ~80 GB de `.olean`; los `setup.json` los borró el barrendero) |
| TC017, TC019-b, TC020, TC021 | Registrados, **pendientes de correr en war** | `prereg/TC017-…`, `TC019-…`, `TC020-…`, `TC021-…`; los comandos exactos están en `docs/PLAN-fase-build.md` |
| TC017-macmini, TC019-a | Hechos (Mac mini) | `experiments/TC017/RESULTADOS.md`, `experiments/TC019/RESULTADOS.md` |

## Lo que falta, en orden (una sola cosa pesada a la vez en war)

1. **Subir B1 y B1-b al repo.** Hecho el 29-nov: `evidence/B1/B1/`, `evidence/B1/B1-b/` y `experiments/B1/RESULTADOS.md`. Falta traer `evidence/B1/B1-c/` cuando Cristian lo decida.
   - Traer `evidence/B1/B1` y `evidence/B1/B1-b` desde war por tar. B1 tiene `build.tsv` (182 MB) y `build.typescript` (164 MB) sin comprimir: comprimirlos con gzip antes del commit (B1 no tiene recibo).
   - Escribir `experiments/B1/RESULTADOS.md` (B1 cortado y declarado, B1-b PASS, B1-c confirmación), con los estados en `features/alpoge/08-build-completo.feature`.
   - Actualizar `docs/HALLAZGOS.md` («¿Compila entera?» → sí), la estación 8 (`site/datos/generar_alpoge.py` se detiene adrede si existe `evidence/B1`: enseñarle a leer B1-b) y `trazabilidad/registro.json`.
   - Regenerar Merkle; `verificar.py` debe dar 6 de 6.
2. **Antes de la fase final en war,** cuando no corra nada: memoria de WSL y swap. Hoy `.wslconfig` dice `memory=40GB` y `autoMemoryReclaim=dropcache`. La sesión de Riemann en la nube propuso agregar `swap=64GB`: **lo decide Cristian**. Reiniciar WSL con `wsl --shutdown`: el clasificador de permisos de Claude Code puede pedir que lo corra Cristian.
3. **TC017 (war)** → **TC019-b** → **TC020** → **TC021**, cada uno con su registro previo ya commiteado. Cada corrida va como tarea programada de Windows (modelo: `experiments/B1/lanzar_c.sh` y la tarea `AlpogeB1c`), con recibo `tools/evidencia.py` y log sellado. Cada resultado va a `docs/HALLAZGOS.md`, aunque falle o sobreviva algo.
4. Actualizar la descripción del PR #2: el #1 ya está fusionado, no «superado».

## Accesos

- **war:** `ssh criguex@war` (Windows), y `wsl -u nse -e bash -s < script` (los comandos con `|` o `$` van por stdin, porque `cmd` los rompe). PowerShell: `powershell -NoProfile -Command -` por stdin, **una instrucción por línea**.
  - Si Windows queda con menos de unos 5 GB libres, sshd corta las conexiones (pasó con 48 GB). Windows Update está en pausa hasta el 2026-12-04.
- **guerra:** `ssh criguex@guerra`, WSL con el usuario `cris`. C: tiene unos 10 GB libres y su disco de WSL no se encoge.
- **Mac mini:** `ssh cris@100.100.36.82`.
  - Por ssh, `claude` no tiene la sesión iniciada (llavero). Para abrir una sesión allá: copiar un `.command` y hacer `open ~/x.command`, que la abre en la sesión gráfica.
  - Herramientas de la fase final en `~/Projects/fase-build-herramientas`, Mathlib propio en `~/Projects/tc022a-lean/B`.
  - Sesiones con Remote Control abiertas el 29-nov: «EVA · comentarios de Santiago» y «Mac mini · gestión».
- **MacBook:** al límite (16 GB). El vigía `~/.local/bin/vigia-recursos.sh --chequear` está instalado desde el 25-nov. Nada pesado aquí.

## Reglas que no cambian

- Registro previo commiteado antes de correr; recibo con `tools/evidencia.py`; si una corrida sale mal, se repite con otro id y se anota en `experiments/G2/corridas-repetidas.tsv`. Nunca se mueven archivos de un recibo (F9).
- Lo que no se versiona va fuera de `evidence/`, `experiments/`, `prereg/` y `plan-externo/` (F14).
- Ninguna cifra de memoria. Todo lo hace una IA: no es una revisión independiente.
- **Correo de los commits:** desde el 29-nov, este repo firma con `criguex@gmail.com` (`git config --local`; decisión de Cristian). Los commits anteriores quedaron con el correo de EVERTEC del `~/.gitconfig` global: no se reescribe el historial porque los recibos y Merkle citan sus SHA.
