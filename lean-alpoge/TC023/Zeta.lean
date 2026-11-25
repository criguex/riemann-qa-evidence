/-
TC023 · ¿El `riemannZeta` de Mathlib 0df444a (la de la prueba de Alpöge) es la zeta clásica?
Registro previo: `prereg/TC023-alpoge-es-la-zeta.md`.

Solo importa Mathlib 0df444a. No importa nada de la prueba de Alpöge. No hay axiomas propios.
Nada de esto dice algo sobre la verdad de RH: fija qué función es `riemannZeta`.
-/
import Mathlib.NumberTheory.LSeries.Nonvanishing
import Mathlib.NumberTheory.LSeries.DirichletContinuation
import Mathlib.NumberTheory.LSeries.HurwitzZetaValues
import Mathlib.NumberTheory.Harmonic.ZetaAsymp
import Mathlib.NumberTheory.EulerProduct.DirichletLSeries
import QAGuard.Alpoge

open Complex Filter Topology
open scoped Real

namespace TC023

/-! ## L1 · Módulo 1 es ζ -/

theorem l1_modulo_uno (χ : DirichletCharacter ℂ 1) (s : ℂ) :
    DirichletCharacter.LFunction χ s = riemannZeta s := by
  rw [DirichletCharacter.LFunction_modOne_eq]

/-! ## L2 · L(χ, 1) ≠ 0 si χ ≠ 1 -/

theorem l2_no_se_anula_en_uno {N : ℕ} [NeZero N] (χ : DirichletCharacter ℂ N) (hχ : χ ≠ 1) :
    DirichletCharacter.LFunction χ 1 ≠ 0 :=
  DirichletCharacter.LFunction_apply_one_ne_zero hχ

/-! ## L3 · La serie de Dirichlet en Re s > 1 -/

theorem l3_serie {s : ℂ} (hs : 1 < s.re) :
    riemannZeta s = ∑' n : ℕ, 1 / ((n : ℂ) + 1) ^ s :=
  zeta_eq_tsum_one_div_nat_add_one_cpow hs

theorem l3_serie_L {N : ℕ} [NeZero N] (χ : DirichletCharacter ℂ N) {s : ℂ} (hs : 1 < s.re) :
    DirichletCharacter.LFunction χ s = LSeries (fun n => χ n) s :=
  DirichletCharacter.LFunction_eq_LSeries χ hs

/-! ## L4 · Producto de Euler -/

theorem l4_euler {s : ℂ} (hs : 1 < s.re) :
    Tendsto (fun n : ℕ ↦ ∏ p ∈ Nat.primesBelow n, (1 - (p : ℂ) ^ (-s))⁻¹) atTop
      (𝓝 (riemannZeta s)) :=
  riemannZeta_eulerProduct hs

/-! ## L5 · Unicidad: hay una sola continuación de la serie -/

/-- Toda f derivable en ℂ ∖ {1} que coincide con Σ 1/(n+1)^s en Re s > 1 es `riemannZeta`
en ℂ ∖ {1} (principio de identidad; mismo método que `riemannZeta_conj` de Mathlib). -/
theorem l5_unicidad (f : ℂ → ℂ) (hf : DifferentiableOn ℂ f {1}ᶜ)
    (hser : ∀ s : ℂ, 1 < s.re → f s = ∑' n : ℕ, 1 / ((n : ℂ) + 1) ^ s) :
    ∀ s : ℂ, s ≠ 1 → f s = riemannZeta s := by
  have hf_an : AnalyticOnNhd ℂ f {1}ᶜ := hf.analyticOnNhd isOpen_compl_singleton
  have heq : Set.EqOn f riemannZeta {1}ᶜ :=
    hf_an.eqOn_of_preconnected_of_eventuallyEq analyticOn_riemannZeta
      (isConnected_compl_singleton_of_one_lt_rank (by simp) 1).isPreconnected
      (by norm_num : (2 : ℂ) ∈ _)
      (eventuallyEq_of_mem
        ((isOpen_lt continuous_const continuous_re : IsOpen {z : ℂ | (1 : ℝ) < z.re}).mem_nhds
          (by norm_num))
        (fun z hz => by rw [hser z hz, zeta_eq_tsum_one_div_nat_add_one_cpow hz]))
  exact fun s hs => heq hs

/-- Y `riemannZeta` cumple las dos hipótesis de L5 (no es una unicidad vacía). -/
theorem l5_zeta_cumple :
    DifferentiableOn ℂ riemannZeta {1}ᶜ ∧
      ∀ s : ℂ, 1 < s.re → riemannZeta s = ∑' n : ℕ, 1 / ((n : ℂ) + 1) ^ s :=
  ⟨fun _ hs => (differentiableAt_riemannZeta hs).differentiableWithinAt,
   fun _ hs => zeta_eq_tsum_one_div_nat_add_one_cpow hs⟩

/-! ## L6 · Valores cerrados, residuo y valor basura -/

theorem l6_zeta_dos : riemannZeta 2 = (π : ℂ) ^ 2 / 6 := riemannZeta_two

theorem l6_zeta_cuatro : riemannZeta 4 = (π : ℂ) ^ 4 / 90 := riemannZeta_four

theorem l6_zeta_cero : riemannZeta 0 = -1 / 2 := riemannZeta_zero

theorem l6_zeta_neg_uno : riemannZeta (-1) = -1 / 12 := by
  have h := riemannZeta_neg_nat_eq_bernoulli 1
  rw [Nat.cast_one] at h
  rw [h, bernoulli_two]
  norm_num

theorem l6_zeta_neg_dos : riemannZeta (-2) = 0 := by
  simpa using riemannZeta_neg_two_mul_nat_add_one 0

theorem l6_residuo : Tendsto (fun s ↦ (s - 1) * riemannZeta s) (𝓝[≠] 1) (𝓝 1) :=
  riemannZeta_residue_one

theorem l6_basura :
    riemannZeta 1 = (Real.eulerMascheroniConstant - Complex.log (4 * π)) / 2 :=
  riemannZeta_one

/-! ## L7 · Carácter trivial módulo N -/

theorem l7_trivial {N : ℕ} [NeZero N] {s : ℂ} (hs : s ≠ 1) :
    DirichletCharacter.LFunction (1 : DirichletCharacter ℂ N) s =
      (∏ p ∈ N.primeFactors, (1 - (p : ℂ) ^ (-s))) * riemannZeta s :=
  DirichletCharacter.LFunctionTrivChar_eq_mul_riemannZeta (N := N) hs

/-! ## Mutantes -/

/-- MZ1: ζ(2) = π²/8 es falso. -/
theorem mz1_refutado : riemannZeta 2 ≠ (π : ℂ) ^ 2 / 8 := by
  rw [riemannZeta_two]
  intro h
  have hpi : (π : ℂ) ≠ 0 := by exact_mod_cast Real.pi_ne_zero
  have h2 : (π : ℂ) ^ 2 * (1 / 24) = 0 := by linear_combination h
  rcases mul_eq_zero.mp h2 with h3 | h3
  · exact pow_ne_zero 2 hpi h3
  · norm_num at h3

/-- MZ2: sin la hipótesis de derivabilidad, la unicidad es falsa. -/
theorem mz2_sin_derivabilidad_es_falso :
    ¬ ∀ f : ℂ → ℂ, (∀ s : ℂ, 1 < s.re → f s = ∑' n : ℕ, 1 / ((n : ℂ) + 1) ^ s) →
        ∀ s : ℂ, s ≠ 1 → f s = riemannZeta s := by
  intro h
  have h0 := h (Function.update riemannZeta 0 5) (fun s hs => by
      have hs0 : s ≠ 0 := by
        rintro rfl
        simp at hs
        linarith
      rw [Function.update_of_ne hs0, zeta_eq_tsum_one_div_nat_add_one_cpow hs]) 0 zero_ne_one
  rw [Function.update_self, riemannZeta_zero] at h0
  norm_num at h0

end TC023

/-! ## Guarda de independencia y axiomas -/

#guard_alpoge TC023.l1_modulo_uno
#guard_alpoge TC023.l2_no_se_anula_en_uno
#guard_alpoge TC023.l3_serie
#guard_alpoge TC023.l3_serie_L
#guard_alpoge TC023.l4_euler
#guard_alpoge TC023.l5_unicidad
#guard_alpoge TC023.l5_zeta_cumple
#guard_alpoge TC023.l6_zeta_dos
#guard_alpoge TC023.l6_zeta_cuatro
#guard_alpoge TC023.l6_zeta_cero
#guard_alpoge TC023.l6_zeta_neg_uno
#guard_alpoge TC023.l6_zeta_neg_dos
#guard_alpoge TC023.l6_residuo
#guard_alpoge TC023.l6_basura
#guard_alpoge TC023.l7_trivial
#guard_alpoge TC023.mz1_refutado
#guard_alpoge TC023.mz2_sin_derivabilidad_es_falso

#print axioms TC023.l1_modulo_uno
#print axioms TC023.l2_no_se_anula_en_uno
#print axioms TC023.l3_serie
#print axioms TC023.l3_serie_L
#print axioms TC023.l4_euler
#print axioms TC023.l5_unicidad
#print axioms TC023.l5_zeta_cumple
#print axioms TC023.l6_zeta_dos
#print axioms TC023.l6_zeta_cuatro
#print axioms TC023.l6_zeta_cero
#print axioms TC023.l6_zeta_neg_uno
#print axioms TC023.l6_zeta_neg_dos
#print axioms TC023.l6_residuo
#print axioms TC023.l6_basura
#print axioms TC023.l7_trivial
#print axioms TC023.mz1_refutado
#print axioms TC023.mz2_sin_derivabilidad_es_falso
