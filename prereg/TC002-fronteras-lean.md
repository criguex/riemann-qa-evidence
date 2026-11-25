# TC002 · Valores frontera de ζ en Lean

Registrado el 2026-11-25, antes de escribir los archivos Lean y antes de compilar nada de lo de abajo.

Uso de IA: este registro y las pruebas en Lean los escribe un asistente de IA (Claude, sesión en la nube) a pedido de Cristian Guerra.

## Qué se prueba

TC-002 del plan externo v1.0: «Evaluate ζ(s) at pole s = 1, trivial zeros s = −2, −4, −6, and critical strip edges σ = 0, σ = 1. Pole handled via analytic continuation; ζ(−2n) = 0 proven; non-vanishing on σ = 1 proven.» La revisión (`plan-externo/v1.0/REVISION.md`) lo deja «tal cual», con una nota: el borde σ = 0 hay que demostrarlo con la ecuación funcional.

## Entradas fijadas

| Qué | Dato |
|---|---|
| Lean, Mathlib, plan, revisión | Los mismos de `prereg/TC001-enunciado-lean.md` (Lean 4.36.0 `611c117`, Mathlib `v4.36.0` = `fc4f59e`, `lake-manifest.json` `81882b8a…3d11`) |
| Fuentes de Mathlib que se usan | `NumberTheory/LSeries/RiemannZeta.lean` `b20642cb…030fef` (`riemannZeta_neg_two_mul_nat_add_one`, `riemannZeta_zero`, `riemannZeta_residue_one`, `riemannZeta_one_sub`); `NumberTheory/Harmonic/ZetaAsymp.lean` `60283c0c…f8df` (`riemannZeta_one`, `riemannZeta_one_ne_zero`); `NumberTheory/LSeries/Nonvanishing.lean` `66b7ee2e318a271508deb0aa5dcbea2193ead4795480e5f6bea738cab2572d34` (`riemannZeta_ne_zero_of_one_le_re`); `NumberTheory/LSeries/HurwitzZetaValues.lean` `9b2ce7945e05da1058e1591280a487bec576af4595111bb994c821afa84364d0` (`riemannZeta_neg_nat_eq_bernoulli`); `NumberTheory/ArithmeticFunction/Misc.lean` `2c0163cb0efc2a962674cea3e9812e44a7ce9da974e4b1c03dbee9e497d71277` (`isMultiplicative_sigma`, `sigma_one_apply_prime_pow`) |

## Archivos

- `lean/RH/Defs/Fronteras.lean`, importado desde `lean/RH.lean`. **Desviación declarada:** la matriz del plan pone TC-001 y TC-002 en `RH/Defs/ZetaCriticalLine.lean` (REQ-RH-001). Se separan en dos archivos de la misma carpeta para que cada prueba tenga su evidencia y para que los mutantes de TC011-lean (copias del archivo de TC001) sean chicos.
- Extra: `lean/RH/Equiv/VonKoch_Robin.lean` (nombre de la matriz para REQ-RH-003), solo con σ(5040).
- La auditoría de axiomas usa el guardián de TC011-lean; si TC011-lean sale INVÁLIDA, H8 también.

## Hipótesis (cada una es un teorema en Lean)

Regla de veredicto común: se cumple si compila (código 0, sin errores) y sus axiomas ⊆ {propext, Classical.choice, Quot.sound}.

| | Qué | Predicción |
|---|---|---|
| H1 | Ceros triviales: ζ(−2) = 0, ζ(−4) = 0, ζ(−6) = 0 | Se demuestra |
| H2 | ζ(0) = −1/2 | Se demuestra |
| H3 | Polo en s = 1 con residuo 1: `Tendsto (fun s ↦ (s - 1) * riemannZeta s) (𝓝[≠] 1) (𝓝 1)` | Se demuestra |
| H4 | Valor basura en s = 1: ζ(1) = (γ − log 4π)/2 y ζ(1) ≠ 0 | Se demuestra |
| H5 | Borde σ = 1 (y todo Re s ≥ 1): `∀ s : ℂ, 1 ≤ s.re → riemannZeta s ≠ 0` | Se demuestra |
| H6 | Borde σ = 0: `∀ t : ℝ, t ≠ 0 → riemannZeta (t * I) ≠ 0`, con `riemannZeta_one_sub` en s = 1 − t·I. En esta versión de Mathlib la ecuación es ζ(1 − s) = 2·(2π)^(−s)·Γ(s)·cos(πs/2)·ζ(s), no la forma con seno del encargo: cada factor es no nulo (Γ(1 − tI) porque Re = 1 > 0; cos(π(1 − tI)/2) porque t ≠ 0; (2π)^(−s) porque la base no es 0; ζ(1 − tI) por H5). Corolario: `∀ t : ℝ, riemannZeta (t * I) ≠ 0` (t = 0 sale de H2) | Se demuestra en ≤ 60 min de trabajo. Si no, BLOQUEADO con lo que faltó |
| H7 | Extra, parte formal de TC-007 (por encargo): σ₁(5040) = 19 344, partiendo 5040 = 2⁴·3²·5·7 con `isMultiplicative_sigma`, sin `native_decide`. R0/H3 ya lo midió con Python; aquí lo revisa el núcleo de Lean | Se demuestra, y entre sus axiomas no está `Lean.ofReduceBool` |
| H8 | Auditoría: ninguna declaración de `Fronteras.lean` ni de `VonKoch_Robin.lean` depende de un axioma fuera de {propext, Classical.choice, Quot.sound} | Se cumple (guardián de TC011-lean: PASS) |

## Mutantes del enunciado (deben quedar refutados en Lean)

| Mutante | Qué afirma | Predicción |
|---|---|---|
| MT1 | «ζ(−2n) = 0» del plan, leído con n ∈ ℕ desde 0: `∀ n : ℕ, riemannZeta (-2 * n) = 0` | KILLED: se demuestra su negación, porque en n = 0 da ζ(0) = −1/2. Es una frontera mal escrita en el plan: vale solo para n ≥ 1 |
| MT2 | Un impar negativo como cero trivial: ζ(−1) = 0 | KILLED: se demuestra ζ(−1) = −1/12 ≠ 0 (con `riemannZeta_neg_nat_eq_bernoulli` y B₂ = 1/6) |
| MT3 | El valor basura fuera 0: ζ(1) = 0 | KILLED: es H4 |

## Controles

- **K1 · guardián.** La auditoría (H8) solo vale si el guardián de TC011-lean responde: línea base PASS, M5 PASS y M1–M3 KILLED. Si no, H8 es INVÁLIDA.
- **K2 · discriminación.** MT1 y MT2 deben quedar refutados: muestran que estos teoremas no se cumplen para cualquier punto de la frontera. Si alguno no se pudiera refutar, la parte de ceros triviales (H1) se reporta sin ese contraste.

## Qué se hace con el resultado

- Se publica tal cual. Lo que no salga en el tiempo de la sesión queda BLOQUEADO con la razón; nunca `sorry` ni axiomas nuevos.
- H1–H5 son reexpresiones de teoremas que ya están en Mathlib: lo que se mide es que existen, que dicen lo que el plan afirma y que sus axiomas son los estándar. H6, H7 y MT1–MT2 son pruebas nuevas, cortas.
- Nada de esto dice algo sobre la verdad de la hipótesis de Riemann.

## Evidencia que se guarda

`evidence/TC002/`: recibo de `lake build RH.Defs.Fronteras RH.Equiv.VonKoch_Robin` (salida completa con los `#print axioms`) y del guardián de TC011-lean sobre esos archivos (JSON).

## Ya visto antes de registrar

- Leí los enunciados exactos en las fuentes de la tabla. `riemannZeta_one_sub` tiene la forma con coseno de arriba; `riemannZeta_ne_zero_of_one_le_re` está en `Nonvanishing.lean` (se usa en `ZetaZeros.lean`); `riemannZeta_one_ne_zero` y `riemannZeta_one` están en `Harmonic/ZetaAsymp.lean`; `ArithmeticFunction.sigma` no está marcada `noncomputable`.
- No compilé ningún archivo de esta prueba.
