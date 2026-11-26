# Prueba TC018-m3 · M3d en Lean: el valor basura `LFunction 1 1` para N ≥ 2

Registrado el 2026-11-25 a las 21:06 (hora de Colombia), antes de escribir la prueba en Lean, antes de escribir `experiments/TC018-m3/` y antes de compilar nada para este caso.
Sigue a [TC018](TC018-alpoge-mutantes-del-enunciado.md), que dejó M3 como «EQUIVALENT matemáticamente; INDECIDIDO en Lean» (ver `experiments/TC018/RESULTADOS.md`).

Uso de IA: lo escribe y lo corre un asistente de IA (Claude Code, Opus 5.5, como subagente en la MacBook de Cristian) a pedido de Cristian Guerra. **No es una reproducción independiente.**

## Qué se revisa

M3 quita `(χ ≠ 1 ∨ s ≠ 1) →` de `DirichletLNonvanishingRightOfHalf`. TC018 demostró en Lean `m3_iff : M3 ↔ (original ∧ ∀ N [NeZero N], LFunction (1 : DirichletCharacter ℂ N) 1 ≠ 0)` y el caso N = 1 (`m3c_modulo_uno`). Falta N ≥ 2, que solo tiene respaldo numérico (FLINT, N ≤ 30).

Objetivo: demostrar en Lean, con Mathlib `0df444a` y el toolchain de Alpöge (v4.33.1),

1. `∀ N [NeZero N], DirichletCharacter.LFunction (1 : DirichletCharacter ℂ N) 1 ≠ 0`, y con eso
2. `M3.DirichletLNonvanishingRightOfHalf ↔ DirichletLNonvanishingRightOfHalf` (M3 **EQUIVALENT demostrado**).

## Camino previsto (de leer la fuente de `0df444a`, sin compilar)

Leí `DirichletContinuation.lean`, `ZMod.lean` y `ZetaAsymp.lean` de `0df444a`, unos 10 minutos. El carácter trivial es par, así que para s ≠ 0
`LFunction χ s = completedLFunction χ s / Gammaℝ s` y `completedLFunction = completedLFunction₀ − N^(−s)·χ(0)/s − N^(−s)·(Σ_j χ j)/(1 − s)`. En s = 1 el último término es `x/0 = 0`. Entonces, con `A(s) = (completedLFunction₀ s − N^(−s)·χ(0)/s)/Gammaℝ s` (continua en 1):

- `L_N(1) = A_N(1)` (el valor basura) y `L_N(s) = A_N(s) + N^(−s)·c_N/((s − 1)·Gammaℝ s)` para s ∉ {0, 1}, con `c_N = Σ_j χ(j)`.
- Lo mismo con N = 1 da ζ(s) = A_1(s) + 1/((s − 1)·Gammaℝ s) y A_1(1) = ζ(1) = (γ − log 4π)/2 (`riemannZeta_one`).
- `LFunctionTrivChar_eq_mul_riemannZeta`: L_N(s) = P(s)·ζ(s) para s ≠ 1, con P(s) = ∏_{p|N}(1 − p^(−s)).
- Los dos residuos (`ZMod.LFunction_residue_one` y `LFunctionTrivChar_residue_one`) dan c_N/N = P(1).
- Con Q(s) = P(s) − N^(−s)·c_N (Q(1) = 0): A_N(s) = P(s)·A_1(s) + Q(s)/((s − 1)·Gammaℝ s) → P(1)·ζ(1) + Q′(1), y por continuidad ese límite es L_N(1).
- Fórmula: L_N(1) = P(1)·(γ − log 4π)/2 + Σ_{p|N} (∏_{q|N, q≠p}(1 − 1/q))·(log p)/p + P(1)·log N, un número real. Es la misma de TC018, escrita de otra forma.
- Positividad para N ≥ 2, con p = el menor primo de N y E = ∏_{q≠p}(1 − 1/q) > 0: el valor es ≥ E·[(1 − 1/p)·(γ − log 4π)/2 + log p]. Si p = 2 basta γ > 0 y π < 4; si p ≥ 3 basta γ > 1/2 (`Real.one_half_lt_eulerMascheroniConstant`), log x ≤ x − 1 y π < 3,15.

## Predicción

| Id | Qué | Predicción | Confianza |
|---|---|---|---|
| M3d | `∀ N [NeZero N], LFunction (1 : DirichletCharacter ℂ N) 1 ≠ 0` en Lean | **Demostrado** | 75 % de cerrarlo dentro del presupuesto; 97 % de que es verdad |
| M3 | `M3 ↔ original` | **EQUIVALENT demostrado** (sale de M3d, `m3_iff` y `m3c_modulo_uno`) | la misma de M3d |
| F | La fórmula de arriba como teorema de Lean, para todo N | Demostrada | 70 % |

Si en algún N el valor fuera 0, M3 sería falso y el veredicto pasaría a KILLED; se publica tal cual.

## Reglas

- **Presupuesto: 3 horas de trabajo** desde las 21:03 (inicio de la sesión). Si no cierra, se publica el intento y M3d queda INDECIDIDO con lo aprendido.
- Prueba en `lean-alpoge/TC018/M3N.lean`, módulo `TC018.M3N`, que solo importa Mathlib y lo ya publicado de TC018 (`Statements`, `TC018.Mutantes.M3`, `TC018.Puentes`, `QAGuard.Alpoge`). No se cambia ningún archivo de TC018.
- Cada teorema que cuenta pasa `#guard_alpoge` y su `#print axioms`, compilado desde la fuente de ese archivo con `lake env lean`, da exactamente `[propext, Classical.choice, Quot.sound]`. Sin `sorry`, sin `native_decide` y sin `decide` de cosas grandes; el resumen busca esos textos en la fuente.
- Exit 0 no es «demostrado»: cuenta el `#print axioms`.
- Corrida registrada en la Mac mini con `tools/evidencia.py`, id `TC018-m3`, log sellado con `experiments/B0/sellar.py` y grabación con asciinema; evidencia en `evidence/TC018-m3/`. La corrida borra `.lake/build` **de su copia** y recompila. Otro agente usa la Mac mini: `LEAN_NUM_THREADS=4` y se mira la RAM libre antes de compilar.
- Ensayos de humo antes de la corrida registrada, fuera del repo, se declaran. Si algo corre mal, se repite con otro id (`TC018-m3-b`).

## Qué NO dice

- Nada sobre la prueba de Alpöge ni sobre RH o GRH: mide el enunciado.
- Que el valor basura no sea 0 es un hecho de las convenciones de Mathlib (división por 0 = 0), no de la función L.
- Los axiomas de las declaraciones de Mathlib se leen de la caché oficial (TC022a).

## Ya visto antes de registrar (se declara)

- Todo TC018: resultados, la fórmula numérica de `premisa_flint.py` (N ≤ 30, menor valor 0,2047 en N = 2).
- Los enunciados y las firmas de `LFunction_eq_completed_div_gammaFactor`, `ZMod.completedLFunction_eq`, `differentiable_completedLFunction₀`, `LFunctionTrivChar_eq_mul_riemannZeta`, `LFunctionTrivChar_residue_one`, `ZMod.LFunction_residue_one`, `riemannZeta_one`, `hasDerivAt_Gammaℝ_one`, `HasDerivAt.finsetProd` y las cotas de γ en `0df444a`.
