/-
TC018 · La función Z de Hardy, portada a Mathlib 0df444a.

Mathlib 0df444a (21-ago-2026) no trae `Mathlib/NumberTheory/LSeries/HardyZ.lean` ni
`Complex.Gammaℝ_conj` ni `completedRiemannZeta_conj`, que sí están en Mathlib v4.36.0 (la que usó
TC001). Aquí se copian esas pruebas, con los nombres dentro de `TC018`:
  * `HardyZ.lean` de Mathlib v4.36.0 (Copyright (c) 2026 Thomas Lince, licencia Apache 2.0);
  * `Gammaℝ_conj` de `Mathlib/Analysis/SpecialFunctions/Gamma/Deligne.lean` y
    `completedRiemannZeta_conj` de `Mathlib/NumberTheory/Harmonic/ZetaAsymp.lean`, ambos de v4.36.0.
`riemannZeta_conj` ya está en 0df444a y se usa tal cual. Si algo tuvo que cambiar para compilar con
0df444a, se dice en experiments/TC018/RESULTADOS.md.

Nada de esto dice algo sobre la verdad de la hipótesis de Riemann. No hay axiomas propios.
-/
import Mathlib.NumberTheory.Harmonic.ZetaAsymp

open Complex Real Filter Topology
open scoped ComplexConjugate

namespace TC018

/-- `Gammaℝ` conmuta con la conjugación (de Deligne.lean, Mathlib v4.36.0). -/
lemma Gammaℝ_conj (s : ℂ) : Gammaℝ (conj s) = conj (Gammaℝ s) := by
  have hpi : (π : ℂ).arg ≠ π := by
    rw [arg_ofReal_of_nonneg pi_pos.le]
    exact pi_pos.ne
  have h := cpow_conj (π : ℂ) (-s / 2) hpi
  rw [conj_ofReal] at h
  rw [Gammaℝ_def, Gammaℝ_def, map_mul, ← Gamma_conj, ← h]
  congr 2 <;> simp [map_div₀, map_neg, map_ofNat]

private theorem completedRiemannZeta_conj_of_re_pos {s : ℂ} (hs : 0 < s.re) :
    completedRiemannZeta (conj s) = conj (completedRiemannZeta s) := by
  have hcs : 0 < (conj s).re := by rwa [conj_re]
  have key {z : ℂ} (hz : 0 < z.re) : completedRiemannZeta z = riemannZeta z * Gammaℝ z := by
    have hz0 : z ≠ 0 := fun h ↦ by simp [h] at hz
    rw [riemannZeta_def_of_ne_zero hz0]
    exact (div_mul_cancel₀ _ (Gammaℝ_ne_zero_of_re_pos hz)).symm
  rw [key hcs, key hs, map_mul, riemannZeta_conj, Gammaℝ_conj]

/-- Λ conmuta con la conjugación (de ZetaAsymp.lean, Mathlib v4.36.0). -/
theorem completedRiemannZeta_conj (s : ℂ) :
    completedRiemannZeta (conj s) = conj (completedRiemannZeta s) := by
  rcases lt_or_ge 0 s.re with hs | hs
  · exact completedRiemannZeta_conj_of_re_pos hs
  · have h1 : 0 < (1 - s).re := by simp only [sub_re, one_re]; linarith
    have hcs : conj (1 - s) = 1 - conj s := by simp
    have := completedRiemannZeta_conj_of_re_pos h1
    rwa [hcs, completedRiemannZeta_one_sub, completedRiemannZeta_one_sub] at this

private lemma half_add_mul_I_re (t : ℝ) : ((1 : ℂ) / 2 + t * I).re = 1 / 2 := by simp

private lemma half_add_mul_I_ne_zero (t : ℝ) : (1 : ℂ) / 2 + t * I ≠ 0 := by
  intro h
  have hre : ((1 : ℂ) / 2 + t * I).re = 0 := by rw [h]; simp
  rw [half_add_mul_I_re] at hre
  norm_num at hre

/-- Λ es real en la recta crítica. -/
theorem conj_completedRiemannZeta_half_add_mul_I (t : ℝ) :
    conj (completedRiemannZeta (1 / 2 + t * I)) = completedRiemannZeta (1 / 2 + t * I) :=
  calc
    _ = completedRiemannZeta (conj (1 / 2 + t * I)) := by rw [completedRiemannZeta_conj]
    _ = completedRiemannZeta (1 - (1 / 2 + t * I)) := by simp [conj_ofNat]; ring_nf
    _ = _ := by rw [completedRiemannZeta_one_sub]

theorem completedRiemannZeta_half_add_mul_I_im (t : ℝ) :
    (completedRiemannZeta (1 / 2 + t * I)).im = 0 :=
  conj_eq_iff_im.mp (conj_completedRiemannZeta_half_add_mul_I t)

private theorem Gammaℝ_half_add_mul_I_ne_zero (t : ℝ) : Gammaℝ (1 / 2 + t * I) ≠ 0 :=
  Gammaℝ_ne_zero_of_re_pos (by simp)

/-- La función Z de Hardy (definición de Mathlib v4.36.0). -/
noncomputable def hardyZ (t : ℝ) : ℝ :=
  (completedRiemannZeta (1 / 2 + t * I)).re / ‖Gammaℝ (1 / 2 + t * I)‖

theorem abs_hardyZ (t : ℝ) : |hardyZ t| = ‖riemannZeta (1 / 2 + t * I)‖ := by
  have hg := Gammaℝ_half_add_mul_I_ne_zero t
  have hL : completedRiemannZeta (1 / 2 + t * I) =
      riemannZeta (1 / 2 + t * I) * Gammaℝ (1 / 2 + t * I) := by
    grind [riemannZeta_def_of_ne_zero (half_add_mul_I_ne_zero t)]
  have h1 : |(completedRiemannZeta (1 / 2 + t * I)).re| =
      ‖completedRiemannZeta (1 / 2 + t * I)‖ := by
    rw [norm_def, normSq_apply, completedRiemannZeta_half_add_mul_I_im]
    simp [Real.sqrt_mul_self_eq_abs]
  rw [hardyZ, abs_div, h1, hL, norm_mul, abs_norm, mul_div_assoc,
    div_self (norm_ne_zero_iff.mpr hg), mul_one]

/-- Los ceros de Z son las alturas de los ceros de ζ en la recta crítica. -/
theorem hardyZ_eq_zero_iff (t : ℝ) :
    hardyZ t = 0 ↔ riemannZeta (1 / 2 + t * I) = 0 := by
  rw [← abs_eq_zero (a := hardyZ t), abs_hardyZ, norm_eq_zero]

private lemma half_add_mul_I_ne_one (t : ℝ) : (1 : ℂ) / 2 + t * I ≠ 1 := by
  intro h
  have hre : ((1 : ℂ) / 2 + t * I).re = 1 := by rw [h]; simp
  rw [half_add_mul_I_re] at hre
  norm_num at hre

theorem continuous_hardyZ : Continuous hardyZ := by
  have hnum : Continuous fun t : ℝ ↦ (completedRiemannZeta (1 / 2 + t * I)).re :=
    Complex.continuous_re.comp (continuous_iff_continuousAt.mpr fun t ↦
      ContinuousAt.comp (g := completedRiemannZeta) (f := fun t : ℝ ↦ (1 : ℂ) / 2 + t * I)
        (x := t) (differentiableAt_completedZeta (half_add_mul_I_ne_zero t)
          (half_add_mul_I_ne_one t)).continuousAt (by fun_prop))
  have hden : Continuous fun t : ℝ ↦ ‖Gammaℝ (1 / 2 + t * I)‖ := by
    refine continuous_norm.comp (continuous_iff_continuousAt.mpr fun t ↦ ?_)
    have hne : ∀ m : ℕ, ((1 : ℂ) / 2 + t * I) / 2 ≠ -m := by
      intro m hm
      have hre : (((1 : ℂ) / 2 + t * I) / 2).re = (-(m : ℂ)).re := by rw [hm]
      rw [Complex.div_ofNat_re, half_add_mul_I_re] at hre
      grind [Complex.neg_re, Complex.natCast_re]
    have hG : ContinuousAt Gammaℝ (1 / 2 + t * I) := by
      rw [funext Gammaℝ_def]
      apply ((continuousAt_const_cpow (by simp)).comp (by fun_prop)).mul
      exact .comp (continuousAt_Gamma _ hne) (by fun_prop)
    exact hG.comp (f := fun t : ℝ ↦ _ + t * I) (by fun_prop)
  exact hnum.div hden fun t ↦ norm_ne_zero_iff.mpr (Gammaℝ_half_add_mul_I_ne_zero t)

/-- Lo que evalúa FLINT (TC001, H5): Z(t) = Re(ζ(½ + it)·Γℝ(½ + it)) / ‖Γℝ(½ + it)‖. -/
theorem hardyZ_eq_re_zeta_mul_Gammaℝ (t : ℝ) :
    hardyZ t = (riemannZeta (1 / 2 + t * I) * Gammaℝ (1 / 2 + t * I)).re /
      ‖Gammaℝ (1 / 2 + t * I)‖ := by
  have hG : Gammaℝ (1 / 2 + t * I) ≠ 0 := Gammaℝ_ne_zero_of_re_pos (by simp)
  rw [hardyZ, riemannZeta_def_of_ne_zero (half_add_mul_I_ne_zero t), div_mul_cancel₀ _ hG]

/-- Valor intermedio: un cambio de signo de Z en `[a, b]` da un cero de ζ en la recta crítica. -/
theorem cero_en_la_recta_de_cambio_de_signo {a b : ℝ} (hab : a ≤ b)
    (hs : hardyZ a * hardyZ b < 0) : ∃ t ∈ Set.Icc a b, riemannZeta (1 / 2 + t * I) = 0 := by
  have hc : ContinuousOn hardyZ (Set.Icc a b) := continuous_hardyZ.continuousOn
  rcases mul_neg_iff.mp hs with ⟨ha, hb⟩ | ⟨ha, hb⟩
  · have h0 : (0 : ℝ) ∈ Set.Icc (hardyZ b) (hardyZ a) := ⟨hb.le, ha.le⟩
    obtain ⟨t, ht, hz⟩ := intermediate_value_Icc' hab hc h0
    exact ⟨t, ht, (hardyZ_eq_zero_iff t).mp hz⟩
  · have h0 : (0 : ℝ) ∈ Set.Icc (hardyZ a) (hardyZ b) := ⟨ha.le, hb.le⟩
    obtain ⟨t, ht, hz⟩ := intermediate_value_Icc hab hc h0
    exact ⟨t, ht, (hardyZ_eq_zero_iff t).mp hz⟩

end TC018
