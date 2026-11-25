# Prueba TC023 · Prueba de Alpöge: ¿el `riemannZeta` de Mathlib es la zeta de verdad?

Registrado el 2026-11-25, antes de escribir las pruebas en Lean, antes de escribir `experiments/TC023/` y antes de compilar nada con Mathlib `0df444a`.
La versión legible está en [`features/alpoge/07-es-la-zeta.feature`](../features/alpoge/07-es-la-zeta.feature).

Uso de IA: lo escribe y lo corre un asistente de IA (Claude Code, Opus 5.5, como subagente en la MacBook de Cristian) a pedido de Cristian Guerra. **No es una reproducción independiente.**

## Qué se revisa

La superficie de ataque 2 de `docs/CONTEXTO-ALPOGE.md`: si `riemannZeta` o `DirichletCharacter.LFunction` de Mathlib `0df444a` no fueran las funciones clásicas, la prueba de Alpöge demostraría otra cosa. Se revisa por dos lados:

1. **En Lean (Mathlib `0df444a`, solo axiomas estándar):** las identidades que fijan la función. Si coincide con la serie Σ n^(−s) en Re s > 1 y es derivable en ℂ ∖ {1}, entonces es **la única** continuación analítica: eso es lo que hace que «la zeta» quiera decir algo.
2. **Con números (FLINT y la tabla de Odlyzko):** los valores que Lean da en forma cerrada, la serie truncada y los primeros ceros.

Mismo proyecto `lean-alpoge/` que TC018 (toolchain v4.33.1, Mathlib `0df444a`, caché oficial), misma máquina (Mac mini), misma guarda de independencia y la misma regla de axiomas. FLINT corre en un venv con python-flint. La tabla `zeros1` de Odlyzko se toma de `evidence/A/zeros1.gz`, que ya está en el repo con su SHA-256 en `evidence/A/zeros1.gz.sha256`. No se baja de la red.

## Hipótesis en Lean

| Id | Qué se demuestra | Predicción |
|---|---|---|
| L1 | Módulo 1 es ζ: `∀ (χ : DirichletCharacter ℂ 1) s, LFunction χ s = riemannZeta s` | PASS |
| L2 | L(χ, 1) ≠ 0 si χ ≠ 1, para todo N | PASS |
| L3 | Re s > 1 → ζ(s) = Σ' n, 1/(n + 1)^s, y L(χ, s) es la serie L de χ | PASS |
| L4 | Producto de Euler de ζ para Re s > 1 | PASS |
| L5 | **Unicidad:** toda f derivable en ℂ ∖ {1} que coincide con Σ n^(−s) en Re s > 1 es igual a `riemannZeta` en ℂ ∖ {1}. Límite de desarrollo: 90 minutos | PASS |
| L6 | Valores cerrados: ζ(2) = π²/6, ζ(4) = π⁴/90, ζ(0) = −½, ζ(−1) = −1/12, ζ(−2) = 0, polo en 1 con residuo 1, y el valor basura ζ(1) = (γ − log 4π)/2 | PASS |
| L7 | Carácter trivial módulo N: L(1_N, s) = ∏_{p \| N}(1 − p^(−s))·ζ(s) para s ≠ 1 | PASS |

## Hipótesis numéricas (FLINT a 128 bits)

| Id | Qué | Predicción | Regla |
|---|---|---|---|
| F1 | La bola de FLINT para ζ(2), ζ(4), ζ(0), ζ(−1), ζ(−2) contiene el valor cerrado de L6 (o se solapa con su bola) | PASS en los 5 | Solapamiento de bolas |
| F2 | Serie truncada: \|ζ(s) − Σ_{n ≤ M} n^(−s)\| ≤ M^(1−σ)/(σ − 1) con M = 10⁴, en s = 2, 3, 1,5 + 10i y 3 + 4i | PASS en los 4 | Cota de la cola por la integral |
| F3 | Primeros 100 ceros de `zeros1` contra `acb.zeta_zeros(1, 100)` | Diferencia máxima < 10⁻⁹ | La tabla trae 9 decimales |
| F4 | L de Dirichlet en FLINT: el carácter de módulo 1 da ζ en s = 2 y en s = ½ + 14i; L(1_N, 2) = ζ(2)·∏(1 − p⁻²) para N = 6 y N = 10; L(χ, 1) ≠ 0 (el 0 fuera de la bola) para todo χ ≠ 1 de módulo ≤ 30; L(χ₄, 1) = π/4 | PASS | Solapamiento de bolas; «≠ 0» si la bola no contiene el 0 |

## Mutantes (probar al que prueba)

| Id | Qué se siembra | Predicción |
|---|---|---|
| MZ1 | En Lean, `riemannZeta 2 = π^2 / 8` | KILLED: Lean demuestra su negación |
| MZ2 | En Lean, L5 **sin** la hipótesis de derivabilidad | KILLED: Lean demuestra su negación con `Function.update riemannZeta 0 5` (coincide con la serie en Re s > 1, no con ζ en 0) |
| MZ3 | En el comparador de F1, el valor cerrado de ζ(2) cambiado a π²/8 | KILLED: el comparador da DISTINTO |
| MZ4 | En el comparador de F3, el cero 50 de la tabla corrido 10⁻⁶ | KILLED |
| MZ5 | El mismo cero corrido 10⁻¹⁰ | **SURVIVED** (por debajo de la resolución de la tabla). Muestra el límite del comparador |

Controles: la guarda de independencia (la de TC018) sobre cada teorema de L1–L7 y MZ1–MZ2, y `#print axioms` con solo `propext`, `Classical.choice` y `Quot.sound`.

## Reglas

- L1–L7: PASS si el teorema compila, pasa la guarda y su `#print axioms` es el estándar. Si un nombre de Mathlib no existe en `0df444a`, se busca el equivalente y se declara. Si no hay forma en 90 minutos, ese punto queda INDECIDIDO en Lean.
- F1–F4: PASS si se cumple la regla de la tabla. Un número que no cumple se publica tal cual.
- Si algo se corre mal, se repite con otro id y se declara. Las predicciones no se ajustan después de ver resultados.

## Qué NO dice

- Nada sobre la verdad de RH ni sobre la prueba de Alpöge. Solo dice si la ζ de la que habla el enunciado es la clásica.
- No demuestra en Lean que FLINT calcule la misma función que Mathlib. L5 dice que hay una sola función con esas propiedades; que `acb.zeta` de FLINT sea esa función es un hecho de la biblioteca FLINT que aquí no se revisa. F1 a F4 lo contrastan en puntos, no lo prueban.
- Los axiomas de las declaraciones de Mathlib vienen de la caché oficial (eso es TC022).
- La tabla de Odlyzko solo se compara en sus primeros 100 ceros; el millón completo ya se comparó en TC003 y TC003C contra FLINT.

## Ya visto antes de registrar (se declara)

- Con Mathlib v4.36.0 (TC001 y TC002) ya se demostraron ζ(0), ζ(−1), ζ(−2), ζ(1) basura, el residuo y la ausencia de ceros en Re s ≥ 1. Esas pruebas están leídas y se van a reutilizar.
- FLINT ya dio los ceros de Odlyzko (TC003, TC003C) y Z(14), Z(15) (TC001).
- **No** he leído el código fuente de Mathlib `0df444a` ni compilado nada con esa versión. Los nombres de lemas que voy a buscar (`LFunction_modOne_eq`, `LFunction_apply_one_ne_zero`, `zeta_eq_tsum_one_div_nat_add_one_cpow`, `riemannZeta_eulerProduct`, `riemannZeta_two`, `riemannZeta_four`, `LFunctionTrivChar_eq_mul_riemannZeta`) son de memoria.
