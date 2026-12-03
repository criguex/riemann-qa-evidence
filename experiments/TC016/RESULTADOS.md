# Prueba TC016 · Resultados

Registro previo: [prereg/TC016-alpoge-vigencia-del-kernel.md](../../prereg/TC016-alpoge-vigencia-del-kernel.md), commit `be3942f`.
Ejecutada el 2026-11-25 (16:48 UTC, 12,5 s) en el MacBook Pro de Cristian con `gh` contra la API pública de GitHub (`leanprover/lean4`). Corrió un asistente de IA (Claude Code, Opus 5.5) a pedido de Cristian Guerra. Recibo: `evidence/TC016/TC016.run.json` (commit `9efdf60`, `cambios_sin_commit: true` por la evidencia de TC013 sin commitear; `correr.sh` estaba commiteado).

## Observado

| Etiqueta | Commit | Árbol de `src/kernel` |
|---|---|---|
| v4.33.0 | `d8b18978` | `2de8c5378faa02dd2d5564100ea02cd0dcaed455` |
| **v4.33.1 (la de Alpöge)** | `819816b2` | `636837af92156cf17226e56106f08eb553bfb961` |
| v4.34.0 | `293d5d0c` | `636837af…` |
| v4.34.1 | `5045d005` | `636837af…` |
| v4.35.0 | `eb6cafb7` | `68ab7b95…` |
| v4.36.0 | `611c117b` | `0f94940e…` |

Commits que tocan `src/kernel` desde v4.33.1 (2026-08-21) hasta v4.36.0:

| Commit | Fecha | Título |
|---|---|---|
| `8af42c4e` | 2026-08-25 | fix: correct lean_kernel_diag_is_enabled declaration to match generated C (#14886) |
| `2a7175c7` | 2026-08-28 | feat: remove deprecated in-kernel native reduction (#14953) |
| `f03441b0` | 2026-09-22 | chore: remove unreachable C++ code (#15268) |

## Veredictos

| | Predicción | Observado | Veredicto |
|---|---|---|---|
| H1 | v4.33.1 → `636837af…` | `636837af…` | **PASS** |
| H2 | v4.34.0 y v4.34.1 = v4.33.1 | Iguales | **PASS** |
| H3 · exploratoria | Cambios posteriores, si alguno es de solidez | 3 commits. Por su título, **ninguno es un parche de solidez**: una declaración de C, quitar la reducción nativa dentro del kernel y quitar código muerto | Medición |
| C1 · control | v4.33.0 ≠ v4.33.1 | `2de8c537…` ≠ `636837af…` | responde |

## Qué se aprende

- El kernel que aceptó la prueba de Alpöge (v4.33.1) **ya trae** los parches de solidez de 2026 (#14806, #14807 y #14808) y es la misma fuente que v4.34.x. Coincide con la tabla de `scientific-qa-evidence` del 21-oct.
- **Un riesgo para la fase con build:** v4.33.1 todavía tiene la reducción nativa dentro del kernel, que se quitó en v4.35 (#14953). Una prueba que la use dependería del axioma `Lean.ofReduceBool`. La búsqueda de texto (exploración y TC015) dio **0** apariciones de `ofReduceBool`, `reduceBool` y `native_decide`, pero eso solo lo confirma `#print axioms` sobre el entorno compilado.
- La clasificación de H3 sale del **título** de cada commit, no de leer el diff: queda **sin confirmar**.

## Qué NO dice

- Que el kernel v4.33.1 no tenga errores: solo que tiene los parches conocidos hasta v4.36.0.
- Nada de los kernels independientes (nanoda, con-leche, con-ron).
