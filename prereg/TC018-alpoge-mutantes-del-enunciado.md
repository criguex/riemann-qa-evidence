# Prueba TC018 · Prueba de Alpöge: mutantes del enunciado

Registrado el 2026-11-25, antes de escribir las pruebas en Lean, antes de escribir `experiments/TC018/` y antes de compilar nada con Mathlib `0df444a`.
La versión legible está en [`features/alpoge/06-mutantes-del-enunciado.feature`](../features/alpoge/06-mutantes-del-enunciado.feature).

Uso de IA: lo escribe y lo corre un asistente de IA (Claude Code, Opus 5.5, como subagente en la MacBook de Cristian) a pedido de Cristian Guerra. Las predicciones salen del razonamiento del asistente y del brief. **No es una reproducción independiente.**

## Qué se revisa

`src/Statements.lean` de Alpöge define los cuatro enunciados que `Main` demuestra. Si un enunciado dice menos de lo que parece, la prueba demuestra menos de lo que se anuncia. Aquí se cambia **un símbolo** de un enunciado y se pregunta si el cambio importa: un mutante que Lean refuta (KILLED) muestra que el símbolo original está haciendo trabajo; uno equivalente (EQUIVALENT) muestra que ese símbolo sobra.

El oráculo es **semántico**: no se compila `Main` (eso es la fase con build completo), sino teoremas puente que solo importan Mathlib y el `Statements.lean` original. Matar un mutante aquí quiere decir «Lean demuestra que el mutante es falso», no «la prueba de Alpöge deja de compilar con el mutante».

## Entradas fijadas

- `Statements.lean`, `Main.lean`, `lean-toolchain`, `lakefile.toml` y `lake-manifest.json` del árbol de war, que viene del `.tar.gz` `9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc`. Copia en `experiments/TC018/entradas-alpoge/` (commit `f8ef4c6`). Sus SHA-256 coinciden con `manifests/files.sha256` de `tamnd/riemann-lean` en `54f24d40`; el script de la corrida los vuelve a calcular.
- Proyecto Lean `lean-alpoge/`: `lean-toolchain` copiado byte a byte (`leanprover/lean4:v4.33.1`), Mathlib `0df444a360eaa60ab8c11dca51a86af692955474` y las mismas `leanOptions` que el `lakefile.toml` de Alpöge. `Statements.lean` va copiado byte a byte.
- Caché oficial de Mathlib (`lake exe cache get`). Si no existe para `0df444a`, se declara el bloqueo y **no** se compila Mathlib desde la fuente en la Mac mini sin preguntar.
- Máquina: Mac mini de Cristian (M2 Pro, 10 núcleos, 16 GB, macOS 26.2). Cada corrida va envuelta en `tools/evidencia.py`, con log sellado (`experiments/B0/sellar.py`) y grabación `asciinema`.
- FLINT (python-flint en un venv de la Mac mini) solo para la premisa numérica de M1 y M5.

## Veredictos

| Veredicto | Cuándo |
|---|---|
| KILLED | Lean demuestra `¬ mutante` con solo los axiomas estándar y sin depender de la prueba de Alpöge |
| KILLED condicional | Lean demuestra `premisa → ¬ mutante`, la premisa es numérica y FLINT la certifica con bolas de 128 bits. La premisa queda como hipótesis en Lean, no como axioma |
| EQUIVALENT | Lean demuestra `mutante ↔ original` |
| INDECIDIDO en Lean | Ni lo uno ni lo otro dentro de 90 minutos de desarrollo por mutante. Se publica con lo que sí se demostró (una reducción, un caso particular) y con el argumento matemático escrito, marcado como no verificado por máquina |
| BLOQUEADO | La infraestructura no deja correr (caché, red, API ausente en `0df444a`) |

Reglas:
- **Guarda obligatoria.** Cada teorema puente pasa una guarda de independencia derivada de `#guard_independent` (`scientific-qa-evidence/experiments/mathlib-controls/lean/QAControls/Guard.lean`, copiada sin cambios). Como aquí no se importa `Main`, los nombres `rhOfAll`, `allChi`, `claimAll` y `critAll` no existen y la guarda original no los puede resolver. La versión adaptada (a) busca esos cuatro nombres como **último componente** de cualquier constante del cierre del teorema, y (b) exige que toda constante del cierre venga de un módulo de `Init`, `Std`, `Lean`, `Mathlib`, `Batteries`, `Aesop`, `Qq`, `ProofWidgets`, `Plausible`, `ImportGraph`, `LeanSearchClient`, `Statements`, `QAGuard`, `TC018` o `TC023`. La guarda se prueba con un señuelo (control C2).
- **Exit 0 no es «demostrado».** Cada teorema puente se juzga por su `#print axioms`: solo `propext`, `Classical.choice` y `Quot.sound`. Si aparece `sorryAx`, `Lean.ofReduceBool` u otro, el teorema no cuenta.
- **Rechazar no es refutar.** Un mutante que «no compila» contra algo no está refutado; aquí solo cuenta una refutación demostrada.
- Los mutantes se generan con un script desde el `Statements.lean` original: el texto original más un `namespace` y **un** cambio. El script guarda el diff de cada uno.
- Si algo se corre mal, se repite con otro id (`TC018-b`, …) y se declara. Las predicciones no se ajustan después de ver resultados.

## Controles

| Id | Qué | Predicción |
|---|---|---|
| C0 | `Statements.lean` original compila con v4.33.1 y Mathlib `0df444a` (exit 0) y sus SHA-256 coinciden con el manifiesto de tamnd | PASS |
| C1 | `example : RiemannZetaZerosOnLine = RiemannHypothesis := rfl` (el control del brief) | Compila: PASS |
| C2 | La guarda detecta un señuelo: un teorema que depende de una constante llamada `critAll` y otro que depende de una constante con ese nombre en otro namespace. Se captura con `#guard_msgs` | La guarda falla en los dos: PASS |
| C3 | Las versiones resueltas en nuestro `lake-manifest.json` coinciden con las del manifiesto de Alpöge en los 9 paquetes | Coinciden: PASS |
| K-EQ | Mutante neutro: `1 / 2` → `2⁻¹` en `RiemannZetaZerosOnLine` | EQUIVALENT (el oráculo no mata todo) |

## Mutantes y predicciones

| Id | Enunciado | Cambio | Predicción | Testigo o camino |
|---|---|---|---|---|
| M1 | `RiemannZetaZerosOnLine` | `s.re = 1 / 2` → `s.re = 1 / 3` | **KILLED condicional** | Si `hardyZ a · hardyZ b < 0`, valor intermedio da un cero `½ + it`, no trivial y ≠ 1, con parte real ½ ≠ ⅓. FLINT certifica Z(14) < 0 < Z(15). Además, sin premisa: `M1 ∧ original → ζ no tiene ceros no triviales`. Si `0df444a` no trae `hardyZ`, se define Z con Λ y se declara |
| M2 | `RiemannZetaZerosOnLine` | Quitar `(¬∃ n : ℕ, s = -2 * ((n : ℂ) + 1)) →` | **KILLED** | ζ(−2) = 0 y Re(−2) ≠ ½ (es E1 de TC001, ahora con la definición de Alpöge y Mathlib `0df444a`) |
| M3 | `DirichletLNonvanishingRightOfHalf` | Quitar `(χ ≠ 1 ∨ s ≠ 1) →` | **EQUIVALENT matemáticamente; INDECIDIDO en Lean** (ver abajo) | La única diferencia es el punto χ = 1, s = 1. M3 ↔ original se reduce a `∀ N [NeZero N], LFunction (1 : DirichletCharacter ℂ N) 1 ≠ 0`, un valor basura |
| M4 | `DirichletLZerosOnLine` | `0 < s.re` → `0 ≤ s.re` | **KILLED** | N = 2, χ = 1 (trivial, no primitivo), s = 0: L(χ, s) = (1 − 2^(−s))·ζ(s) y el factor de Euler se anula en s = 0. Parte real 0 ≠ ½ |
| M5 (agregado) | `DirichletLNonvanishingRightOfHalf` | `1 / 2 < s.re` → `1 / 2 ≤ s.re` | **KILLED condicional** | N = 1: L = ζ, y un cero en la recta crítica (misma premisa FLINT que M1) contradice el «≠ 0» |

### M3 en detalle (predicción registrada)

- **M3a.** Lean demuestra `M3 → original` (M3 tiene una hipótesis menos). Predicción: PASS.
- **M3b.** Lean demuestra `original → (∀ N [NeZero N], LFunction (1 : DirichletCharacter ℂ N) 1 ≠ 0) → M3`, o sea, que todo depende de ese valor basura. Predicción: PASS.
- **M3c.** Caso N = 1: `LFunction 1 1 = ζ(1) ≠ 0` en Lean. Predicción: PASS.
- **M3d.** Caso general (N ≥ 2) en Lean, con 90 minutos de límite. Predicción: **no se logra** (INDECIDIDO en Lean). Mi argumento, de memoria y sin haber leído la definición en `0df444a`: Mathlib define L(χ, s) = N^(−s)·Σ_j χ(j)·ζ_H(j/N, s), y en s = 1 la parte par de Hurwitz toma el valor que deja `1/(1 − s) = 1/0 = 0`. Si eso es así, el valor basura sería (φ(N)/N)·[(γ − log 4π)/2 + log N + Σ_{p | N} log p/(p − 1)], que no se anula: es negativo para N = 1 y positivo para N ≥ 2. Ese argumento **no lo revisa una máquina**: se publica marcado así.
- Si M3d sale, es una predicción fallida (en el buen sentido) y se publica como tal. Si algún N da `LFunction 1 1 = 0`, M3 es **falso** y el veredicto cambia a KILLED; eso también se publica tal cual.

## Qué NO dice

- Nada sobre si la prueba de Alpöge es correcta ni sobre la verdad de RH o de GRH. Los mutantes miden **el enunciado**, no la prueba.
- No dice que `Main` rechace los mutantes: `Main` no se compila aquí.
- Los axiomas de las declaraciones de Mathlib se leen de la caché oficial, no de un build desde la fuente (eso es TC022).
- M1 y M5 dependen de FLINT para el signo de Z; el núcleo de Lean no revisa ese cálculo.
- No cubre `PrimitiveDirichletLZerosOnLine` con `0 ≤ s.re`: el testigo necesitaría un carácter par primitivo no trivial (conductor ≥ 5) construido a mano en Lean. Queda fuera.

## Ya visto antes de registrar (se declara)

- El texto de `Statements.lean` y `Main.lean` de Alpöge (leídos de war; los hashes coinciden con tamnd).
- TC001: E1 (quitar «no trivial») ya fue KILLED, E2 (recta movida) KILLED condicional con FLINT y E3 (quitar `s ≠ 1`) EQUIVALENT, todo con Mathlib v4.36.0. Las pruebas de `lean/RH/Defs/ZetaCriticalLine.lean` y `Fronteras.lean` ya están leídas y se van a reutilizar.
- **No** he leído el código fuente de Mathlib `0df444a` ni compilado nada con esa versión. La fórmula del valor basura de M3d sale de memoria.
- El brief da las predicciones de M1 a M4 (con signo de pregunta en M3 y M4); las de arriba son las mías.
