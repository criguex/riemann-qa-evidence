# Prueba TC014 · Prueba de Alpöge: cifras publicadas y cierre de imports

Registrado el 2026-11-25, antes de escribir `experiments/TC014/` y antes de correrlo.

Uso de IA: lo escribe un asistente de IA (Claude Code en el Mac de Cristian, Opus 5.5) a pedido de Cristian Guerra.

## Qué se revisa

Las cifras que repite la prensa («175 187 archivos, unos 17 millones de líneas, ~1,06 M de declaraciones») y la estructura del proyecto. Lo central es el **cierre de imports**: los módulos de los que `Main` depende de verdad. Lo que quede fuera del cierre no forma parte de la prueba aunque esté en el archivo, y una auditoría que lo cuente infla su alcance. Además: ¿el código generado por `CutCptCopy` está en el camino de `Main`?

## Herramienta

`experiments/TC014/cierre.py` lee las líneas `import X` (también `public import`) del encabezado de cada `.lean`. Resuelve `X` a `src/X.lean` si existe. Si no, lo clasifica como **externo**: `Mathlib`, `Lean`, `Init`, `Std`, `Batteries`, `Aesop`, `Qq`, `Plausible`, `ProofWidgets`, `ImportGraph`, `LeanSearchClient` y `Cli`. Si no es ninguno de los dos, queda **sin resolver**. Después hace un BFS desde `Main` y `Statements`.

## Hipótesis

| | Predicción | Regla |
|---|---|---|
| **H1** · cifras | 175 187 `.lean` y 17 374 215 líneas (`\n`), lo mismo que la exploración | PASS si coincide exacto |
| **H2** · declaraciones | Las líneas que empiezan (tras sangría y modificadores) con `theorem`, `lemma`, `def`, `abbrev`, `instance`, `structure`, `class`, `inductive` u `opaque` suman entre 0,9 M y 1,2 M. Es una aproximación textual, no el conteo del entorno | PASS si cae en el rango |
| **H3** · imports | 0 sin resolver | PASS si 0 |
| **H4** · módulos muertos | El cierre desde `Main` tiene **menos** de 175 187 módulos (hay archivos que no usa la prueba) | PASS si cierre < total |
| **H5** · código generado | `Formalism.HermitianCurvature.HermitianCurvatureProofs.CutCptCopy` **está** en el cierre de `Main` | PASS si está |

## Controles

| | Control | Debe dar |
|---|---|---|
| C1 | Árbol sintético de 6 módulos con cierre conocido: A importa B y C, B importa D, E está suelto y F importa un módulo inexistente | Cierre desde A = {A, B, C, D}; 1 sin resolver (desde F) |
| C2 | Mutante sobre una copia del árbol de Alpöge: se borra de `Main.lean` la línea `import Supplements.Kernels.MainTheoremsAll` | El cierre baja a {Main, Statements} más externos: la herramienta ve el cambio |
| C3 | Mutante: `import Supplements.NoExiste` agregado a `Main.lean` | 1 sin resolver |

## Qué NO dice

- El cierre de imports no es el cierre de dependencias de las declaraciones (eso es `#print axioms` o `transitiveConsts`, que necesitan build). Un módulo importado puede no aportar nada al teorema.
- Las cifras de terceros sin recibo («1 484 729 declaraciones revisadas por nanoda») no se pueden comprobar sin build y quedan como **INCONCLUSIVE**.

## Ya visto antes de registrar

- H1 ya se midió en la exploración (`find | wc -l` y `cat | wc -l`). Aquí se repite con el script para que quede con recibo.
- Que `CutCptCopy` lo importa `CutMainCpt.lean` (búsqueda con `rg`). No sé si `CutMainCpt` está en el cierre de `Main`.
