# language: es
# Requisito: REQ-RH-001 · Enunciado de la hipótesis de Riemann en Lean 4 / Mathlib (TRAZABILIDAD.md)
# Registro previo: prereg/TC001-enunciado-lean.md (commit 936cac3); prereg/TC002-fronteras-lean.md (commit fded506)
# Resultados: experiments/TC001/RESULTADOS.md, experiments/TC002/RESULTADOS.md
# Evidencia: evidence/TC001/, evidence/TC002/

@HU-01 @REQ-RH-001
Característica: El enunciado en Lean es el de Mathlib y las versiones cambiadas no pasan
  Como revisor del enunciado
  Quiero probar en Lean que la fórmula del plan y la frase de Clay dicen lo mismo que RiemannHypothesis de Mathlib, y que sus fronteras son las correctas
  Para saber que se está hablando de la hipótesis de verdad y no de una versión más fácil o mal escrita

  Antecedentes:
    Dado Lean 4.36.0 en el commit "611c117" y Mathlib "v4.36.0" en el commit "fc4f59e"
    Y python-flint 0.9.0 (FLINT 3.6.0) con 128 bits para el cierre numérico
    Y el guardián de axiomas de TC011-lean, con lista blanca propext, Classical.choice y Quot.sound

  @CA-01.1 @TC001 @AC-01-POS @cumple
  Esquema del escenario: Las formulaciones equivalen a RiemannHypothesis con solo axiomas estándar
    Cuando compilo "<teorema>"
    Entonces compila con código 0
    Y "#print axioms" da exactamente propext, Classical.choice y Quot.sound
    Y la evidencia queda en "evidence/TC001/TC001-lake2.out"
    Pero RiemannHypothesis solo aparece dentro de un ↔: no se demuestra ni se refuta

    Ejemplos:
      | teorema                                                       |
      | H1 · rhPlan_iff : RHPlan ↔ RiemannHypothesis (fórmula del plan) |
      | H2 · rhClay_iff : RHClay ↔ RiemannHypothesis (frase 5 de Clay)  |
      | K1 · rhRecta_medio_iff : RHRecta (1/2) ↔ RiemannHypothesis      |
      | H5 · hardyZ_eq_re_zeta_mul_Gammaℝ (el puente hacia FLINT)        |

  @CA-01.2 @TC001 @AC-01-NEG @cumple
  Escenario: Quitar «no trivial» da un enunciado falso
    Dado el mutante E1, que no excluye los ceros triviales
    Cuando compilo "sin_excluir_triviales_es_falso"
    Entonces Lean demuestra su negación, porque ζ(−2) = 0
    Y el mutante queda KILLED, como se predijo
    Y la evidencia queda en "evidence/TC001/TC001-lake2.out"
    Pero esto solo refuta el enunciado cambiado

  @CA-01.3 @TC001 @AC-01-NEG @cumple
  Escenario: Mover la recta a c ≠ ½ queda refutado, de forma condicional
    Dado el mutante E2, con la recta en c ≠ ½
    Cuando compilo "no_rhRecta_de_cambio_de_signo" y FLINT evalúa Z en 14 y en 15
    Entonces Z(14) = −0,10562626777988261013891075576194791 con radio 2,6·10⁻³⁸
    Y Z(15) = 0,71994239134213713351661016594703005 con radio 3,4·10⁻³⁷
    Y el producto es −0,0760448278139936165249951666744880565 ± 6,8·10⁻³⁸, entero bajo 0
    Y el mutante queda KILLED condicional, como se predijo
    Y la evidencia queda en "evidence/TC001/TC001-flint.json"
    Pero el signo de Z(14) y Z(15) lo decide FLINT, no el núcleo de Lean: en Lean es una hipótesis del teorema

  @CA-01.4 @TC001 @cumple
  Esquema del escenario: Los controles del certificador de FLINT responden
    Dado el control "<control>"
    Cuando lo corro
    Entonces observo "<observado>"
    Y la evidencia queda en "evidence/TC001/TC001-flint.json"
    Pero K4 y K5 revisan que FLINT y Mathlib hablen de la misma función con dos fórmulas; no lo demuestran

    Ejemplos:
      | control                                      | observado                                                       |
      | K2 · certificador en (γ₁, 15)                 | Z(γ₁) = [± 7,1·10⁻³⁷] contiene el 0: INDETERMINADO              |
      | K3 · certificador en (15, 16)                 | Z(16) = 1,5365394228114621552…; producto > 0: sin cambio de signo |
      | K4 · fórmula de Riemann–Siegel en 14 y 15     | las bolas se solapan en los dos puntos                          |
      | K5 · \|Z(t)\| contra \|ζ(½ + it)\| en 14 y 15   | las bolas se solapan en los dos puntos                          |
      | K6 · ceros cerca de 14 y 16                   | γ₁ en (14, 15); en zeros1 solo 14.134725142 en [14, 16]         |

  @CA-01.5 @TC001 @sobrevive
  Escenario: Quitar «s ≠ 1» no cambia nada, como se predijo
    Dado el mutante E3, la frase de Clay sin la cláusula s ≠ 1
    Cuando compilo "rhClay_iff"
    Entonces compila
    Y el mutante queda SURVIVED, como se predijo: es equivalente gracias al valor basura ζ(1) ≠ 0
    Y la evidencia queda en "evidence/TC001/TC001-lake2.out"
    Pero la transcripción de Clay es nuestra lectura de la frase 5 y falta la revisión humana punto por punto; la forma ξ(t) no está cubierta

  @CA-01.6 @TC001 @cumple
  Escenario: Cambiar ½ por ⅓ hace que la equivalencia deje de compilar
    Dado el mutante E4, que es el M4 de TC011-lean
    Cuando compilo "rhPlan_iff" con s.re = 1 / 3
    Entonces el compilador da código 1 con dos errores «Type mismatch»
    Y el mutante queda KILLED, como se predijo
    Y la evidencia queda en "evidence/TC011-lean/TC011-lean.json"
    Pero un rechazo significa «el enunciado cambió», no «el enunciado es falso»

  @CA-01.7 @TC001 @cumple
  Escenario: Ninguna declaración del archivo usa axiomas de más ni tiene el tipo de la hipótesis
    Dado el archivo "lean/RH/Defs/ZetaCriticalLine.lean"
    Cuando el guardián audita sus 17 declaraciones (las 15 del archivo y dos auxiliares)
    Entonces todas usan solo propext, Classical.choice y Quot.sound
    Y ninguna tiene por tipo RiemannHypothesis, RHPlan o RHClay
    Y el guardián de axiomas (GA) y leanchecker (GB) dan PASS
    Y la evidencia queda en "evidence/TC001/TC001-axiomas.json"
    Pero los axiomas de Mathlib se leen de su .olean (caché oficial): no los recalculamos

  @CA-01.8 @TC001 @falla
  Escenario: El primer intento de compilar falló por el entorno, antes de compilar
    Cuando corro "lake -d lean build RH.Defs.ZetaCriticalLine" con el lake de elan desde la raíz del repo
    Entonces termina con código 1 en 0,01 s: «no default toolchain configured»
    Y se publica tal cual y se repite como TC001-lake2, que termina con código 0 en 5,54 s
    Y la evidencia queda en "evidence/TC001/TC001-lake.run.json"
    Pero es una falla del entorno, no del archivo Lean

  @CA-01.9 @TC002 @cumple
  Esquema del escenario: Los valores frontera de ζ están demostrados en Lean
    Cuando compilo "<teorema>"
    Entonces compila con código 0 y usa solo propext, Classical.choice y Quot.sound
    Y la evidencia queda en "evidence/TC002/TC002-lake.out"
    Pero H1 a H5 ya estaban en Mathlib: aquí se comprueba que existen y dicen lo que el plan afirma

    Ejemplos:
      | teorema                                                                   |
      | H1 · zeta_neg_dos, zeta_neg_cuatro, zeta_neg_seis: ζ(−2) = ζ(−4) = ζ(−6) = 0 |
      | H2 · zeta_cero: ζ(0) = −1/2                                                 |
      | H3 · zeta_residuo_uno: polo en 1 con residuo 1                              |
      | H4 · zeta_uno_valor_basura y zeta_uno_ne_cero: ζ(1) = (γ − log 4π)/2 y ζ(1) ≠ 0 |
      | H5 · zeta_ne_cero_re_ge_uno: ζ(s) ≠ 0 si Re s ≥ 1                           |
      | H6 · zeta_borde_cero y zeta_recta_cero: ζ(t·I) ≠ 0 para todo t real         |
      | H7 · sigma_5040: σ₁(5040) = 19 344, sin native_decide                       |

  @CA-01.10 @TC002 @cumple
  Esquema del escenario: Las fronteras mal escritas quedan refutadas en Lean
    Dado el mutante "<mutante>"
    Cuando compilo "<refutación>"
    Entonces compila y el mutante queda KILLED, como se predijo
    Y la evidencia queda en "evidence/TC002/TC002-lake.out"
    Pero MT1 muestra un defecto del plan: «ζ(−2n) = 0» es falso con n = 0

    Ejemplos:
      | mutante                                  | refutación                                     |
      | MT1 · ∀ n : ℕ, ζ(−2n) = 0                 | mutante_MT1_refutado: en n = 0 da ζ(0) = −1/2  |
      | MT2 · ζ(−1) = 0                           | zeta_neg_uno: ζ(−1) = −1/12, y mutante_MT2_refutado |
      | MT3 · ζ(1) = 0                            | mutante_MT3_refutado                           |

  @CA-01.11 @TC002 @cumple
  Escenario: Los dos archivos de fronteras pasan la auditoría de axiomas
    Dado los archivos "lean/RH/Defs/Fronteras.lean" y "lean/RH/Equiv/VonKoch_Robin.lean"
    Cuando el guardián audita sus 14 + 1 declaraciones
    Entonces GA y leanchecker (GB) dan PASS en los dos archivos
    Y la evidencia queda en "evidence/TC002/TC002-axiomas.json"
    Pero σ(5040) no dice nada de la desigualdad de Robin para n > 5040, que no está en Mathlib (DEF-02)
