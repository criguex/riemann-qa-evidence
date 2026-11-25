# Prueba TC016 · Prueba de Alpöge: ¿el kernel de Lean v4.33.1 tiene los parches de solidez?

Registrado el 2026-11-25, antes de correr `experiments/TC016/`.

Uso de IA: lo escribe un asistente de IA (Claude Code en el Mac de Cristian, Opus 5.5) a pedido de Cristian Guerra.

## Qué se revisa

La prueba se compiló con `leanprover/lean4:v4.33.1`. En 2026 se corrigieron varios errores de solidez del kernel de Lean 4 (postmortems del #14576 y de la búsqueda posterior; parches #14806, #14807 y #14808 en v4.33.1). Si el kernel que aceptó la prueba tuviera un hueco conocido, la aceptación valdría menos. Se repite el método de `scientific-qa-evidence/evidence/formal/kernel-currency.es.md`: comparar el SHA del árbol git de `src/kernel` entre las etiquetas.

## Hipótesis

| | Predicción | Regla |
|---|---|---|
| **H1** | El árbol `src/kernel` de `v4.33.1` empieza por `636837af`, como dice la tabla de SQE (verificada el 2026-10-21) | PASS si coincide |
| **H2** | `v4.34.0` y `v4.34.1` tienen el mismo árbol de kernel que `v4.33.1` | PASS si coinciden |
| **H3** · exploratoria | Lista de etiquetas posteriores a v4.34.1 que **cambian** `src/kernel`, con los commits que tocan esa carpeta. No hay predicción firme: si alguna corrige solidez, se anota como riesgo (la prueba se revisó con un kernel anterior a ese parche) y pasa a la fase con build: replay con el kernel nuevo | Medición |

## Control

C1: el árbol de `src/kernel` de `v4.33.0` debe ser **distinto** del de `v4.33.1` (la tabla de SQE dice `2de8c537…`). Si sale igual, el método no ve los parches y la prueba es INVÁLIDA.

## Qué NO dice

- Que el kernel v4.33.1 no tenga errores: solo si tiene los parches conocidos.
- Nada de los kernels independientes (nanoda, con-leche, con-ron).
