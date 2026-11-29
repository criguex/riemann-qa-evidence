# TC002 · Resultados

Registro previo: [prereg/TC002-fronteras-lean.md](../../prereg/TC002-fronteras-lean.md), commit `fded506`, hecho antes de escribir las pruebas. Pruebas: commit `c05a06d` ([`lean/RH/Defs/Fronteras.lean`](../../lean/RH/Defs/Fronteras.lean), SHA-256 `f5bb3e6d…799b`; [`lean/RH/Equiv/VonKoch_Robin.lean`](../../lean/RH/Equiv/VonKoch_Robin.lean), SHA-256 `bd7b422e…8f60`).

Ejecutada el 2026-11-25 a las 07:32 UTC, en el mismo contenedor y con las mismas versiones que [TC001](../TC001/RESULTADOS.md) (Lean 4.36.0 `611c117`, Mathlib `v4.36.0` `fc4f59e`). Corrió un asistente de IA (Claude) a pedido de Cristian Guerra, con `tools/evidencia.py`; la evidencia está en `evidence/TC002/`. Los dos recibos dicen `cambios_sin_commit: false`.

| Recibo | Qué corre | Código | Duración |
|---|---|---|---|
| `TC002-lake` | `lake -d lean build RH.Defs.Fronteras RH.Equiv.VonKoch_Robin` | 0 | 5,27 s |
| `TC002-axiomas` | guardián de TC011-lean sobre los dos archivos (H8) | 0 | 11,65 s |

## Declaraciones

- **Pruebas de humo antes de la corrida.** Cada archivo se compiló en desarrollo con `lake env lean`. `Fronteras.lean` falló la primera vez en el borde σ = 0: supuse que `simp` dejaba «π = 0 ∨ t = 0» y dejaba «t = 0»; se corrigió en unos minutos (el límite registrado era 60 min). `VonKoch_Robin.lean` falló la primera vez porque `norm_num` no probaba `Nat.Prime 2` sin importar `Mathlib.Tactic.NormNum.Prime`. Mientras hubo errores, `#print axioms` mostró `sorryAx` en los teoremas afectados (la recuperación de errores de Lean); en la versión commiteada ya no. Se vieron los `#print axioms` antes de la corrida registrada.
- **Desviación de nombres, registrada.** TC-002 va en `RH/Defs/Fronteras.lean`, no en `RH/Defs/ZetaCriticalLine.lean` como dice la matriz del plan. σ(5040) va en `RH/Equiv/VonKoch_Robin.lean` (REQ-RH-003), que por ahora solo tiene ese dato.
- **La ecuación funcional de esta Mathlib** es ζ(1 − s) = 2·(2π)^(−s)·Γ(s)·cos(πs/2)·ζ(s), no la forma con seno del encargo. Se usó esa.
- **Sistema de módulos.** Lake avisa que los archivos importan módulos de Mathlib sin usar `module` (avisos, no errores).

## Hipótesis

Todas se leen de `TC002-lake.out` (compila, código 0) y de `TC002-axiomas.json`. Los 15 teoremas de los dos archivos dependen exactamente de {propext, Classical.choice, Quot.sound}.

| | Predicción registrada | Observado | Veredicto |
|---|---|---|---|
| H1 | ζ(−2) = ζ(−4) = ζ(−6) = 0 | `zeta_neg_dos`, `zeta_neg_cuatro`, `zeta_neg_seis` compilan (de `riemannZeta_neg_two_mul_nat_add_one` con n = 0, 1, 2) | Se cumple |
| H2 | ζ(0) = −1/2 | `zeta_cero` compila (`riemannZeta_zero`) | Se cumple |
| H3 | Polo en 1 con residuo 1 | `zeta_residuo_uno : Tendsto (fun s ↦ (s - 1) * riemannZeta s) (𝓝[≠] 1) (𝓝 1)` compila | Se cumple |
| H4 | ζ(1) = (γ − log 4π)/2 y ζ(1) ≠ 0 | `zeta_uno_valor_basura` y `zeta_uno_ne_cero` compilan | Se cumple |
| H5 | ζ(s) ≠ 0 si Re s ≥ 1 | `zeta_ne_cero_re_ge_uno` compila (`riemannZeta_ne_zero_of_one_le_re`) | Se cumple |
| H6 | Borde σ = 0: ζ(t·I) ≠ 0 si t ≠ 0, con la ecuación funcional, en ≤ 60 min | `zeta_borde_cero` compila: los cinco factores (2, (2π)^(−s), Γ(1 − tI), cos(π(1 − tI)/2), ζ(1 − tI)) son no nulos. Corolario `zeta_recta_cero : ∀ t : ℝ, riemannZeta (t * I) ≠ 0` (t = 0 por H2) | Se cumple |
| H7 | σ₁(5040) = 19 344 con `isMultiplicative_sigma`, sin `native_decide` | `sigma_5040` compila; axiomas {propext, Classical.choice, Quot.sound}, sin `Lean.ofReduceBool` ni axiomas auxiliares de `native_decide` | Se cumple. Coincide con R0/H3 (Python), ahora revisado por el núcleo de Lean |
| H8 | Auditoría: axiomas estándar en todo `Fronteras.lean` y `VonKoch_Robin.lean` | Guardián: 14 + 1 declaraciones, GA PASS y leanchecker (GB) PASS en los dos archivos; los `#print axioms` del archivo concuerdan con el epílogo (K3) | Se cumple |

## Mutantes del enunciado (refutados en Lean)

| Mutante | Qué afirma | Predicción | Observado | Veredicto |
|---|---|---|---|---|
| MT1 | `∀ n : ℕ, riemannZeta (-2 * n) = 0` (el «ζ(−2n) = 0» del plan con n desde 0) | KILLED | `mutante_MT1_refutado` compila: en n = 0 da ζ(0) = −1/2 | KILLED, como se predijo |
| MT2 | ζ(−1) = 0 | KILLED | `zeta_neg_uno : riemannZeta (-1) = -1 / 12` y `mutante_MT2_refutado` compilan | KILLED, como se predijo |
| MT3 | ζ(1) = 0 | KILLED | `mutante_MT3_refutado` compila (`riemannZeta_one_ne_zero`) | KILLED, como se predijo |

## Controles

| | Qué | Debía responder | Observado | Veredicto |
|---|---|---|---|---|
| K1 | Guardián de TC011-lean despierto | Línea base PASS, M5 PASS, M1–M3 KILLED | Así fue ([TC011-lean](../TC011-lean/RESULTADOS.md)) | Responde |
| K2 | Discriminación de la frontera | MT1 y MT2 refutados | Refutados | Responde |

## Observaciones no previstas (se registran sin interpretar)

- **La frontera del plan está mal escrita para n = 0.** «ζ(−2n) = 0» con n natural incluye n = 0, donde ζ(0) = −1/2. Mathlib lo escribe bien: `-2 * (n + 1)`. Es el mismo tipo de error de borde que el valor basura en s = 1.
- **El borde σ = 0 vale entero, con t = 0 incluido,** porque ζ(0) = −1/2 ≠ 0. La ecuación funcional sola no lo cubre en t = 0: ahí s = 1 − 0·I = 1, que `riemannZeta_one_sub` excluye.
- **El borde σ = 0 salió más rápido que lo previsto** (minutos, no una hora): Mathlib ya tenía cada pieza (`Gamma_ne_zero_of_re_pos`, `cos_eq_zero_iff`, `cpow_eq_zero_iff`, `riemannZeta_ne_zero_of_one_le_re`).

## Qué dice y qué no dice

- **Dice:** los valores frontera que pide TC-002 (ceros triviales en −2, −4, −6; ζ(0) = −1/2; polo con residuo 1; ζ(1) ≠ 0 por convención; sin ceros en Re s ≥ 1 ni en Re s = 0) están demostrados en Lean con Mathlib v4.36.0 y solo los axiomas estándar. Tres versiones mutadas de esas fronteras quedan refutadas. σ(5040) = 19 344 lo revisa el núcleo, sin `native_decide`.
- **No dice:** nada sobre la verdad de la hipótesis de Riemann. H1–H5 son teoremas que ya estaban en Mathlib: aquí se comprueba que existen, que dicen lo que el plan afirma y qué axiomas usan. σ(5040) no dice nada de la desigualdad de Robin para n > 5040, que equivale a la hipótesis y no está en Mathlib (DEF-02). No es una reproducción independiente.
