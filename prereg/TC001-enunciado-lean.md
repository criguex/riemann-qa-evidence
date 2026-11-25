# TC001 · El enunciado en Lean: la versión del plan y la de Clay equivalen a la de Mathlib; las mutadas no

Registrado el 2026-11-25, antes de escribir los archivos Lean y el script de FLINT, y antes de compilar o calcular nada de lo de abajo.

Uso de IA: este registro, las pruebas en Lean y el script los escribe un asistente de IA (Claude, sesión en la nube) a pedido de Cristian Guerra. Las predicciones son del asistente; por eso se ponen a prueba.

## Qué se prueba (plan externo v1.0, US-01, con la corrección de la revisión)

- **AC-01-POS** pide que «el teorema `RiemannHypothesis`» compile sin `sorry`. DEF-01: en Mathlib es una **definición**; un teorema con ese tipo sería una demostración de la hipótesis, que sigue abierta. Se implementa la corrección: probar que la formulación del plan **equivale** (↔) a la de Mathlib, con solo los axiomas estándar, y auditar que la hipótesis nunca aparezca como axioma ni como teorema.
- **AC-01-NEG** pide que el verificador «demuestre la negación» de las versiones mutadas. DEF-04: con la recta movida no se puede sin un cero no trivial, y Mathlib no tiene el teorema de Hardy. Corrección: probar en Lean que esa versión implica que ζ no tiene ceros en la recta crítica, y cerrar con un cambio de signo de Z certificado por FLINT, declarando la frontera de confianza.

## Entradas fijadas

| Qué | Dato |
|---|---|
| Plan | `plan-externo/v1.0/riemann_hypothesis_test_suite.md`, SHA-256 `77622e2c1ce9badedcc7b67b183ab86e01942443eff4e68e8efef61e822c395c` |
| Revisión | `plan-externo/v1.0/REVISION.md`, SHA-256 `665e6f2a708be8f14d10d09f91f6e538051e9c6454830579859746a81213d3eb` (DEF-01, DEF-04) |
| Lean | 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`; binario `lean` SHA-256 `db7f559d05795e7af52e42bc966c90240a39dcb9712161c54c97afa546e20c00`; Lake 5.0.0-src+611c117 |
| Mathlib | `v4.36.0` = `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`; `lean/lake-manifest.json` SHA-256 `81882b8abed4ab180f6e39ad26beaf6c308776de496dbbb4a0bd2aa1b1ac3d11`; `lean/lean-toolchain` `582a63f8…b774a`; `lean/lakefile.toml` `f204e89d…8c42` |
| Fuentes de Mathlib que se usan | `NumberTheory/LSeries/RiemannZeta.lean` `b20642cb97508fc0be50896e2922bf1b780c74c966525cc1b079d1a1dc030fef` (`RiemannHypothesis`, `riemannZeta_neg_two_mul_nat_add_one`, `riemannZeta_def_of_ne_zero`); `NumberTheory/Harmonic/ZetaAsymp.lean` `60283c0c455c0de7fdcb14ea01a3891af469f4d5a75d0fe6ea0394753161f8df` (`riemannZeta_one_ne_zero`); `NumberTheory/LSeries/HardyZ.lean` `ff24cca8f03c5a8e0a1523a08d788a31dbe194b833736dc5c760a239d74c5152` (`hardyZ`, `hardyZ_eq_zero_iff`, `continuous_hardyZ`); `Analysis/SpecialFunctions/Gamma/Deligne.lean` `21a45a48226a3fb83c0cc07b9446d6e08a15067d1d285a971cac1c9f05b22e19` (`Gammaℝ`) |
| Texto de Clay | frase 5 del PDF de Bombieri («The nontrivial zeros of ζ(s) have real part equal to ½»), transcrita en `docs/INVENTARIO.md` §1. El PDF (SHA-256 `1454b2909f99271726ffb68b056aef45b7d3e6893a66282cad596339d69bafa9`) no está en el repo: se usa la transcripción |
| FLINT | python-flint 0.9.0 (FLINT 3.6.0), Python 3.13.18 (`/home/user/venv-rh/bin/python`); precisión 128 bits |
| Puntos del cambio de signo | a = 14, b = 15 (exactos en binario) |
| Tabla | Odlyzko `zeros1.gz` (`evidence/A/zeros1.gz`, SHA-256 `0d17d50f8b2a8bd128219ea03c8bce55d7d947ec8f27d7f56f30973c2e91bad0`), solo para ubicar los ceros cerca de a y b (K6) |

## Archivos (nombres de la matriz de trazabilidad del plan)

- `lean/RH/Defs/ZetaCriticalLine.lean` (REQ-RH-001), importado desde `lean/RH.lean`. Archivo Lean sin la palabra `module` (importa módulos de Mathlib sin adoptar el sistema de módulos; se declara).
- `experiments/TC001/certificado_hardyz.py`: el cierre numérico con FLINT.
- La auditoría de axiomas usa el guardián de TC011-lean (`experiments/TC011-lean/guardian.py`); su validez se mide allá con mutantes. Si TC011-lean sale INVÁLIDA, la auditoría de TC001 (H7) también.

## Hipótesis

| | Qué | Predicción | Regla de veredicto |
|---|---|---|---|
| H1 | `def RHPlan : Prop`, la fórmula literal de AC-01-POS: `∀ s : ℂ, riemannZeta s = 0 ∧ (∀ n : ℕ, s ≠ -2 * (n + 1)) ∧ s ≠ 1 → s.re = 1/2`. `theorem rhPlan_iff : RHPlan ↔ RiemannHypothesis` | Se demuestra | Compila (código 0, sin errores) y sus axiomas ⊆ {propext, Classical.choice, Quot.sound} |
| H2 | `def RHClay : Prop`, frase 5 de Bombieri sin la cláusula `s ≠ 1`: `∀ s, riemannZeta s = 0 → (¬∃ n : ℕ, s = -2 * (n + 1)) → s.re = 1/2`. `theorem rhClay_iff : RHClay ↔ RiemannHypothesis` (la cláusula sobra por `riemannZeta_one_ne_zero`; es la «prueba B» de la fase 1, inventario §6) | Se demuestra | Igual que H1 |
| H3 | AC-01-NEG (a), sin excluir los triviales: `theorem sin_excluir_triviales_es_falso : ¬ (∀ s : ℂ, riemannZeta s = 0 → s ≠ 1 → s.re = 1/2)`, con ζ(−2) = 0 | Se demuestra: el enunciado mutado es falso | Igual que H1 |
| H4 | AC-01-NEG (b), recta movida: `def RHRecta (c : ℝ) : Prop`, la de Mathlib con `s.re = c`. (i) `c ≠ 1/2 → RHRecta c → ∀ t : ℝ, hardyZ t ≠ 0`, y lo mismo con `riemannZeta (1/2 + t * I) ≠ 0`; (ii) `∀ a b : ℝ, a ≤ b → hardyZ a * hardyZ b < 0 → ∀ c : ℝ, c ≠ 1/2 → ¬ RHRecta c` (valor intermedio con `continuous_hardyZ` y `hardyZ_eq_zero_iff`) | Se demuestran las dos | Igual que H1 |
| H5 | Puente de la expresión: `hardyZ t = (riemannZeta (1/2 + t * I) * Gammaℝ (1/2 + t * I)).re / ‖Gammaℝ (1/2 + t * I)‖`, demostrado en Lean desde la definición de Mathlib (que usa Λ; Λ = ζ·Γℝ por `riemannZeta_def_of_ne_zero`) | Se demuestra | Igual que H1 |
| H6 | Cierre numérico, fuera de Lean: FLINT evalúa con bolas la expresión de H5 en a = 14 y b = 15, con Γℝ(s) = exp(log π · (−s/2)) · Γ(s/2) (la definición de `Gammaℝ` y de `cpow` de Mathlib para base no nula) | Z(14) < 0 y Z(15) > 0; las dos bolas excluyen el 0, la del producto queda entera bajo 0, y los radios son < 10⁻²⁰ | «Certificado» si la cota superior de la bola de Z(14)·Z(15) es < 0. Si una bola contiene el 0 a 128 bits, se repite una sola vez a 256 bits, sin cambiar a ni b. Si sigue sin decidir: INDETERMINADO |
| H7 | Auditoría: ninguna declaración del archivo depende de un axioma fuera de {propext, Classical.choice, Quot.sound}, y ninguna tiene por tipo `RiemannHypothesis`, `RHPlan` o `RHClay` (la hipótesis solo aparece como premisa o dentro de un ↔) | Se cumple | Lo decide el guardián de TC011-lean sobre el archivo (PASS) |

Si salen H4 (ii) y H6, lo que se publica es un condicional: «si FLINT tiene razón en el signo de Z(14) y Z(15), ninguna recta c ≠ ½ cumple `RHRecta c`». La premisa numérica la revisa FLINT, **no el núcleo de Lean** (frontera de confianza). No se agrega como axioma: queda como hipótesis de un teorema.

## Controles (si uno no responde, la parte que controla es INVÁLIDA)

| | Qué | Debe responder así | Controla |
|---|---|---|---|
| K1 | `RHRecta (1/2) ↔ RiemannHypothesis` en Lean | Se demuestra: la recta movible, puesta en ½, es la de Mathlib. Si no, H4 hablaría de otro enunciado | H4 |
| K2 | Certificador en el par (γ₁, 15), con γ₁ la bola de FLINT del primer cero | La bola de Z(γ₁) contiene el 0: el certificador dice INDETERMINADO, nunca «certificado» | H6 |
| K3 | Certificador en el par (15, 16), sin cero en medio | Dice «sin cambio de signo» (producto > 0) | H6 |
| K4 | Fórmula independiente, Z(t) = Re(e^{iθ(t)} ζ(½ + it)) con θ(t) = Im log Γ(¼ + it/2) − (t/2) log π (la de la prueba C), en 14 y 15 | Sus bolas se solapan con las de la expresión de Mathlib | H6 (transcripción) |
| K5 | \|Z(t)\| contra \|ζ(½ + it)\| (`abs_hardyZ` de Mathlib), en 14 y 15 | Las bolas se solapan | H6 (transcripción) |
| K6 | Ubicación de los ceros: γ₁ de FLINT y de `zeros1` | Los dos caen en (14, 15), y ningún otro cero de `zeros1` cae en [14, 16] | H6 (elección de a, b) y K3 |

## Mutantes del enunciado (predicción)

| Mutante | Qué cambia | Predicción | Qué lo atrapa |
|---|---|---|---|
| E1 | Quitar «no trivial» | KILLED: su negación se demuestra (H3) | Lean |
| E2 | Recta en c ≠ ½ | KILLED condicional: Lean demuestra ¬`RHRecta c` dado un cambio de signo de Z (H4), y FLINT certifica el cambio (H6) | Lean + FLINT (frontera de confianza) |
| E3 | Quitar `s ≠ 1` (la frase de Clay) | SURVIVED, mutante equivalente: no cambia el enunciado porque el valor basura ζ(1) no es 0 (H2) | — |
| E4 | ½ → ⅓ en `RHPlan` | KILLED: `rhPlan_iff` deja de compilar. Es el mutante M4 de TC011-lean. Rechazo = cambió, no es falso | compilador |

## Qué se hace con el resultado

- Se publica tal cual. Si una prueba en Lean no sale en el tiempo de la sesión (~3 h), se marca BLOQUEADO con lo que faltó; nunca se tapa con `sorry` ni con un axioma.
- Si H6 queda INDETERMINADO o un control de FLINT no responde, H4 (ii) se publica solo como condicional, sin cierre numérico.
- Las tolerancias, los puntos a y b y la precisión no se cambian después de ver datos.
- Nada de esto dice algo sobre la verdad de la hipótesis de Riemann: H1, H2 y K1 son equivalencias entre enunciados; H3 y H4 refutan enunciados mutados.

## Evidencia que se guarda

`evidence/TC001/`: recibos de `tools/evidencia.py` (prereg, commit, entradas con hash, entorno, código de salida, duración) de: `lake build RH.Defs.ZetaCriticalLine` (salida completa, con los `#print axioms` del archivo); el guardián de TC011-lean sobre el archivo (JSON); el certificado de FLINT (JSON con las bolas en texto).

## Ya visto antes de registrar

- Leí las fuentes de Mathlib de la tabla. `hardyZ t = (completedRiemannZeta (1/2 + t*I)).re / ‖Gammaℝ (1/2 + t*I)‖`; `Gammaℝ s = π ^ (-s / 2) * Gamma (s / 2)`; `riemannZeta_one_ne_zero` está en `Harmonic/ZetaAsymp.lean` (no en `Nonvanishing.lean`, como dice el inventario).
- Leí en el toolchain `Lean/Util/CollectAxioms.lean`, `Lean/Elab/Print.lean` y `LeanChecker.lean` (ver el registro de TC011-lean).
- No compilé ningún archivo de esta prueba ni evalué Z con FLINT. Sé por `docs/INVENTARIO.md` que el primer cero de `zeros1` es 14.134725142. Que el segundo está cerca de 21,02 es de memoria: K6 lo comprueba contra la tabla.
