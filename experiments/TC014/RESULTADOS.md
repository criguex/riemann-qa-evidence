# Prueba TC014 · Resultados

Registro previo: [prereg/TC014-alpoge-cifras-y-cierre-de-imports.md](../../prereg/TC014-alpoge-cifras-y-cierre-de-imports.md), commit `be3942f`, hecho antes de escribir y correr el script.
Ejecutada el 2026-11-25 (16:50 UTC, 56 s) en el MacBook Pro de Cristian (macOS 26.6.2 arm64, Python 3.14.7). Corrió un asistente de IA (Claude Code, Opus 5.5) a pedido de Cristian Guerra. Recibo: `evidence/TC014/TC014.run.json` (commit `4b0af37`). Salidas: `TC014.out`, `.err` y `.json`.

Entrada: el árbol `lean/src` extraído de `lean.tar.gz` de alpo.ge (SHA-256 `9631b4f0…49c7fc`).

## Declaraciones

- **`cambios_sin_commit: true`:** en el momento de la corrida había carpetas de evidencia sin commitear (`evidence/TC013/`, que estaba corriendo, y `evidence/TC016/`). El script `cierre.py` sí estaba commiteado y su hash está en el recibo.
- **Desviación del registro en C2 y C3:** el registro decía «mutante sobre una copia del árbol». Se hicieron cambiando en memoria la lista de imports de `Main`, ya leída por el mismo parser. Prueban el cálculo del cierre, no la lectura del archivo mutado. La lectura de archivos la cubre C1.

## Hipótesis

| | Predicción | Observado | Veredicto |
|---|---|---|---|
| H1 · cifras | 175 187 `.lean` y 17 374 215 líneas | 175 187 y 17 374 215 | **PASS** |
| H2 · declaraciones | Entre 0,9 M y 1,2 M (conteo textual) | **1 061 425**, igual al «~1,06 M» publicado | **PASS** |
| H3 · imports | 0 sin resolver | 0. Externos usados: `Mathlib`, `Lean` y `Batteries` | **PASS** |
| H4 · módulos muertos | El cierre desde `Main` tiene menos de 175 187 | **175 187: todos los módulos están en el cierre de `Main`**, 0 fuera | **FAIL: la predicción falló** |
| H5 · código generado | `CutCptCopy` está en el cierre | Sí | **PASS** |

## Controles

| | Debe dar | Observado | Resultado |
|---|---|---|---|
| C1 · árbol sintético | Cierre desde A = {A, B, C, D}; 1 sin resolver (F → NoExiste) | Igual | responde |
| C2 · sin `import Supplements.Kernels.MainTheoremsAll` | Cierre = {Main, Statements} | Igual | responde |
| C3 · `import Supplements.NoExiste` | 1 sin resolver más | Igual | responde |

## Qué se aprende

- Las cifras de la prensa sobre archivos, líneas y declaraciones **cuadran** con el archivo de alpo.ge. Las de declaraciones solo como conteo textual.
- **No hay código muerto a nivel de módulos:** todo el archivo está en el camino de importación de `Main`. Mi predicción falló. Una auditoría no puede descartar ninguna parte del archivo por «no usada»: los 17,4 M de líneas entran.
- El código que `CutCptCopy` genera por metaprogramación (`addDecl`) está en el camino de `Main`, así que lo que no se ve en el texto también hay que revisarlo. Eso necesita el build (`transitiveConsts` o `#print axioms` sobre el entorno).

## Qué NO dice

- El cierre de imports no es el cierre de dependencias de las declaraciones: un módulo importado puede no aportar nada al teorema. La cifra «1 484 729 declaraciones revisadas por nanoda» (Waterloo) sigue **INCONCLUSIVE** sin build.
- Nada sobre la corrección de la prueba.
