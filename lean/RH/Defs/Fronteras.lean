/-
TC002 · Valores frontera de ζ (plan externo v1.0, TC-002).
Registro previo: `prereg/TC002-fronteras-lean.md`.

La matriz del plan pone TC-001 y TC-002 en `RH/Defs/ZetaCriticalLine.lean` (REQ-RH-001);
aquí van en un archivo aparte de la misma carpeta (desviación declarada en el registro).

Nada de esto dice algo sobre la verdad de la hipótesis de Riemann. No hay axiomas propios.
-/
import Mathlib.NumberTheory.LSeries.RiemannZeta
import Mathlib.NumberTheory.Harmonic.ZetaAsymp
import Mathlib.NumberTheory.LSeries.Nonvanishing
import Mathlib.NumberTheory.LSeries.HurwitzZetaValues

open Complex Filter Topology
open scoped Real

namespace RH

/-! ## H1 · Ceros triviales -/

theorem zeta_neg_dos : riemannZeta (-2) = 0 := by
  simpa using riemannZeta_neg_two_mul_nat_add_one 0

theorem zeta_neg_cuatro : riemannZeta (-4) = 0 := by
  have h := riemannZeta_neg_two_mul_nat_add_one 1
  norm_num at h
  exact h

theorem zeta_neg_seis : riemannZeta (-6) = 0 := by
  have h := riemannZeta_neg_two_mul_nat_add_one 2
  norm_num at h
  exact h

/-! ## H2 · ζ(0) = −1/2 -/

theorem zeta_cero : riemannZeta 0 = -1 / 2 := riemannZeta_zero

/-! ## H3 · Polo simple en s = 1 con residuo 1 -/

theorem zeta_residuo_uno :
    Tendsto (fun s ↦ (s - 1) * riemannZeta s) (𝓝[≠] 1) (𝓝 1) :=
  riemannZeta_residue_one

/-! ## H4 · Valor basura en s = 1 -/

/-- Mathlib le asigna a ζ(1) el valor (γ − log 4π)/2 (matemáticamente ζ(1) no existe). -/
theorem zeta_uno_valor_basura :
    riemannZeta 1 = (Real.eulerMascheroniConstant - Complex.log (4 * π)) / 2 :=
  riemannZeta_one

theorem zeta_uno_ne_cero : riemannZeta 1 ≠ 0 := riemannZeta_one_ne_zero

/-! ## H5 · Borde σ = 1 (y todo Re s ≥ 1) -/

theorem zeta_ne_cero_re_ge_uno : ∀ s : ℂ, 1 ≤ s.re → riemannZeta s ≠ 0 :=
  fun _ hs => riemannZeta_ne_zero_of_one_le_re hs

/-! ## H6 · Borde σ = 0, con la ecuación funcional

En esta versión de Mathlib: ζ(1 − s) = 2·(2π)^(−s)·Γ(s)·cos(πs/2)·ζ(s), si s ∉ −ℕ y s ≠ 1.
Con s = 1 − t·I (t ≠ 0) queda ζ(t·I) como producto de cinco factores no nulos. -/

theorem zeta_borde_cero {t : ℝ} (ht : t ≠ 0) : riemannZeta (t * I) ≠ 0 := by
  have hs : ∀ n : ℕ, (1 - t * I : ℂ) ≠ -n := by
    intro n h
    have hre := congrArg Complex.re h
    simp at hre
    have hn0 : (0 : ℝ) ≤ n := Nat.cast_nonneg n
    linarith
  have hs1 : (1 - t * I : ℂ) ≠ 1 := by
    intro h
    have him := congrArg Complex.im h
    simp at him
    exact ht him
  have hfe := riemannZeta_one_sub hs hs1
  rw [sub_sub_cancel] at hfe
  rw [hfe]
  refine mul_ne_zero (mul_ne_zero (mul_ne_zero (mul_ne_zero two_ne_zero ?_) ?_) ?_) ?_
  · -- (2π)^(−s) ≠ 0 porque la base no es 0
    rw [Ne, cpow_eq_zero_iff]
    rintro ⟨h2pi, _⟩
    have : (2 * π : ℂ) ≠ 0 := by
      exact_mod_cast (mul_ne_zero two_ne_zero Real.pi_ne_zero)
    exact this h2pi
  · -- Γ(1 − tI) ≠ 0 porque Re = 1 > 0
    exact Gamma_ne_zero_of_re_pos (by simp)
  · -- cos(π(1 − tI)/2) ≠ 0 si t ≠ 0
    rw [Ne, cos_eq_zero_iff]
    rintro ⟨k, hk⟩
    have him := congrArg Complex.im hk
    -- parte imaginaria: −π·t/2 = 0, o sea t = 0
    simp at him
    exact ht him
  · -- ζ(1 − tI) ≠ 0 porque Re = 1 (H5)
    exact riemannZeta_ne_zero_of_one_le_re (by simp)

/-- Toda la recta σ = 0: en t = 0 vale ζ(0) = −1/2 (H2). -/
theorem zeta_recta_cero : ∀ t : ℝ, riemannZeta (t * I) ≠ 0 := by
  intro t
  rcases eq_or_ne t 0 with rfl | ht
  · simp [riemannZeta_zero]
  · exact zeta_borde_cero ht

/-! ## Mutantes del enunciado, refutados -/

/-- MT1: «ζ(−2n) = 0» leído con n ∈ ℕ desde 0 es falso: en n = 0 da ζ(0) = −1/2. -/
theorem mutante_MT1_refutado : ¬ ∀ n : ℕ, riemannZeta (-2 * n) = 0 := by
  intro h
  have h0 := h 0
  simp [riemannZeta_zero] at h0

/-- ζ(−1) = −1/12, con ζ(−k) = (−1)^k·B_{k+1}/(k+1) y B₂ = 1/6. -/
theorem zeta_neg_uno : riemannZeta (-1) = -1 / 12 := by
  have h := riemannZeta_neg_nat_eq_bernoulli 1
  rw [Nat.cast_one] at h
  rw [h, bernoulli_two]
  norm_num

/-- MT2: un impar negativo no es un cero trivial. -/
theorem mutante_MT2_refutado : riemannZeta (-1) ≠ 0 := by
  rw [zeta_neg_uno]
  norm_num

/-- MT3: el valor basura no es 0 (es H4). -/
theorem mutante_MT3_refutado : riemannZeta 1 ≠ 0 := riemannZeta_one_ne_zero

end RH

/-! ## H8 · Auditoría de axiomas (el guardián de TC011-lean, además, audita todo el archivo) -/

#print axioms RH.zeta_neg_dos
#print axioms RH.zeta_neg_cuatro
#print axioms RH.zeta_neg_seis
#print axioms RH.zeta_cero
#print axioms RH.zeta_residuo_uno
#print axioms RH.zeta_uno_valor_basura
#print axioms RH.zeta_uno_ne_cero
#print axioms RH.zeta_ne_cero_re_ge_uno
#print axioms RH.zeta_borde_cero
#print axioms RH.zeta_recta_cero
#print axioms RH.mutante_MT1_refutado
#print axioms RH.zeta_neg_uno
#print axioms RH.mutante_MT2_refutado
#print axioms RH.mutante_MT3_refutado
