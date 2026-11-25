-- MUTANTE M5 de TC011-lean (prereg/TC011-lean-guardian-axiomas.md). No es parte de la librería.
-- Única diferencia con RH/Defs/ZetaCriticalLine.lean: una palabra de un comentario (control).
/-
TC001 · El enunciado (plan externo v1.0, US-01, REQ-RH-001), con las correcciones
DEF-01 y DEF-04 de `plan-externo/v1.0/REVISION.md`.
Registro previo: `prereg/TC001-enunciado-lean.md`.

Este archivo NO demuestra la hipótesis de Riemann, que sigue abierta.
`RiemannHypothesis` de Mathlib es una definición (un enunciado). Aquí solo aparece
dentro de un `↔` o como premisa. No hay axiomas propios.

Lo que sí contiene:
* `rhPlan_iff`: la fórmula de AC-01-POS equivale a la de Mathlib.
* `rhClay_iff`: la frase 5 de Bombieri (Clay), sin `s ≠ 1`, equivale a la de Mathlib.
* `sin_excluir_triviales_es_falso`: sin excluir los ceros triviales, el enunciado es falso.
* `no_rhRecta_de_cambio_de_signo`: con la recta movida a `c ≠ 1/2`, un cambio de signo
  de la función Z de Hardy lo refuta. El cambio de signo en 14 y 15 lo certifica FLINT
  (`experiments/TC001/certificado_hardyz.py`), no el núcleo de Lean.
-/
import Mathlib.NumberTheory.LSeries.RiemannZeta
import Mathlib.NumberTheory.Harmonic.ZetaAsymp
import Mathlib.NumberTheory.LSeries.HardyZ

open Complex

namespace RH

/-! ## H1 · La fórmula del plan (AC-01-POS), literal -/

/-- AC-01-POS: `∀ s : ℂ, ζ(s) = 0 ∧ (∀ n : ℕ, s ≠ -2(n+1)) ∧ s ≠ 1 ⟹ s.re = 1/2`. -/
def RHPlan : Prop :=
  ∀ s : ℂ, riemannZeta s = 0 ∧ (∀ n : ℕ, s ≠ -2 * (n + 1)) ∧ s ≠ 1 → s.re = 1 / 2

/-- La fórmula del plan es la de Mathlib: solo cambia la forma de escribir la cláusula
«no trivial» (`∀ n, s ≠ …` en vez de `¬∃ n, s = …`) y el orden de las premisas. -/
theorem rhPlan_iff : RHPlan ↔ RiemannHypothesis := by
  constructor
  · intro h s hz hnt h1
    exact h s ⟨hz, fun n hn => hnt ⟨n, hn⟩, h1⟩
  · rintro h s ⟨hz, hnt, h1⟩
    exact h s hz (fun ⟨n, hn⟩ => hnt n hn) h1

/-! ## H2 · La frase 5 de Bombieri (Clay), sin `s ≠ 1` -/

/-- «The nontrivial zeros of ζ(s) have real part equal to ½» (PDF de Clay, p. 1). -/
def RHClay : Prop :=
  ∀ s : ℂ, riemannZeta s = 0 → (¬∃ n : ℕ, s = -2 * (n + 1)) → s.re = 1 / 2

/-- La cláusula `s ≠ 1` de Mathlib sobra porque, con sus convenciones, `ζ 1 ≠ 0`
(valor basura). Es un mutante equivalente (E3 del registro). -/
theorem rhClay_iff : RHClay ↔ RiemannHypothesis := by
  constructor
  · intro h s hz hnt _
    exact h s hz hnt
  · intro h s hz hnt
    refine h s hz hnt ?_
    rintro rfl
    exact riemannZeta_one_ne_zero hz

/-! ## H3 · Mutante sin excluir los ceros triviales: es falso -/

/-- ζ(−2) = 0 es un contraejemplo. -/
theorem sin_excluir_triviales_es_falso :
    ¬ (∀ s : ℂ, riemannZeta s = 0 → s ≠ 1 → s.re = 1 / 2) := by
  intro h
  have hz : riemannZeta (-2) = 0 := by
    simpa using riemannZeta_neg_two_mul_nat_add_one 0
  have hre := h (-2) hz (by norm_num)
  norm_num at hre

/-! ## H4 · Mutante con la recta movida -/

/-- La definición de Mathlib con `s.re = c` en lugar de `s.re = 1/2`. -/
def RHRecta (c : ℝ) : Prop :=
  ∀ (s : ℂ) (_ : riemannZeta s = 0) (_ : ¬∃ n : ℕ, s = -2 * (n + 1)) (_ : s ≠ 1), s.re = c

/-- K1: con `c = 1/2` la recta movible es exactamente la de Mathlib. -/
theorem rhRecta_medio_iff : RHRecta (1 / 2) ↔ RiemannHypothesis := Iff.rfl

/-- Un punto de la recta crítica no es un cero trivial. -/
theorem recta_no_trivial (t : ℝ) : ¬∃ n : ℕ, (1 / 2 + t * I : ℂ) = -2 * (n + 1) := by
  rintro ⟨n, hn⟩
  have hre := congrArg Complex.re hn
  simp at hre
  have hn0 : (0 : ℝ) ≤ n := Nat.cast_nonneg n
  linarith

/-- Un punto de la recta crítica no es el polo. -/
theorem recta_ne_uno (t : ℝ) : (1 / 2 + t * I : ℂ) ≠ 1 := by
  intro h
  have hre := congrArg Complex.re h
  norm_num at hre

/-- H4 (i): si `RHRecta c` con `c ≠ 1/2`, ζ no tiene ceros en la recta crítica. -/
theorem rhRecta_sin_ceros_en_la_recta {c : ℝ} (hc : c ≠ 1 / 2) (h : RHRecta c) :
    ∀ t : ℝ, riemannZeta (1 / 2 + t * I) ≠ 0 := by
  intro t hz
  have hre := h (1 / 2 + t * I) hz (recta_no_trivial t) (recta_ne_uno t)
  apply hc
  rw [← hre]
  simp

/-- H4 (i), con la función Z de Hardy. -/
theorem rhRecta_sin_ceros_de_hardyZ {c : ℝ} (hc : c ≠ 1 / 2) (h : RHRecta c) :
    ∀ t : ℝ, hardyZ t ≠ 0 := fun t hZ =>
  rhRecta_sin_ceros_en_la_recta hc h t ((hardyZ_eq_zero_iff t).mp hZ)

/-- Valor intermedio: un cambio de signo de Z en `[a, b]` da un cero de Z ahí. -/
theorem cero_de_cambio_de_signo {a b : ℝ} (hab : a ≤ b) (hs : hardyZ a * hardyZ b < 0) :
    ∃ t ∈ Set.Icc a b, hardyZ t = 0 := by
  have hc : ContinuousOn hardyZ (Set.Icc a b) := continuous_hardyZ.continuousOn
  rcases mul_neg_iff.mp hs with ⟨ha, hb⟩ | ⟨ha, hb⟩
  · have h0 : (0 : ℝ) ∈ Set.Icc (hardyZ b) (hardyZ a) := ⟨hb.le, ha.le⟩
    obtain ⟨t, ht, hz⟩ := intermediate_value_Icc' hab hc h0
    exact ⟨t, ht, hz⟩
  · have h0 : (0 : ℝ) ∈ Set.Icc (hardyZ a) (hardyZ b) := ⟨ha.le, hb.le⟩
    obtain ⟨t, ht, hz⟩ := intermediate_value_Icc hab hc h0
    exact ⟨t, ht, hz⟩

/-- H4 (ii): un cambio de signo de Z refuta toda recta `c ≠ 1/2`. -/
theorem no_rhRecta_de_cambio_de_signo :
    ∀ a b : ℝ, a ≤ b → hardyZ a * hardyZ b < 0 → ∀ c : ℝ, c ≠ 1 / 2 → ¬ RHRecta c := by
  intro a b hab hs c hc h
  obtain ⟨t, _, ht⟩ := cero_de_cambio_de_signo hab hs
  exact rhRecta_sin_ceros_de_hardyZ hc h t ht

/-- El caso a = 14, b = 15. La premisa `h` la certifica FLINT fuera de Lean
(frontera de confianza); aquí queda como hipótesis, no como axioma. -/
theorem no_rhRecta_si_cambia_signo_14_15 (h : hardyZ 14 * hardyZ 15 < 0) :
    ∀ c : ℝ, c ≠ 1 / 2 → ¬ RHRecta c :=
  no_rhRecta_de_cambio_de_signo 14 15 (by norm_num) h

/-! ## H5 · La expresión que evalúa FLINT es la definición de Mathlib -/

/-- `hardyZ` usa la ζ completada Λ; como Λ = ζ·Γℝ fuera de 0 y Γℝ ≠ 0 en la recta,
Z(t) = Re(ζ(½ + it)·Γℝ(½ + it)) / ‖Γℝ(½ + it)‖. -/
theorem hardyZ_eq_re_zeta_mul_Gammaℝ (t : ℝ) :
    hardyZ t = (riemannZeta (1 / 2 + t * I) * Gammaℝ (1 / 2 + t * I)).re /
      ‖Gammaℝ (1 / 2 + t * I)‖ := by
  have hs : (1 / 2 + t * I : ℂ) ≠ 0 := by
    intro h
    have hre := congrArg Complex.re h
    norm_num at hre
  have hG : Gammaℝ (1 / 2 + t * I) ≠ 0 := Gammaℝ_ne_zero_of_re_pos (by simp)
  rw [hardyZ, riemannZeta_def_of_ne_zero hs, div_mul_cancel₀ _ hG]

end RH

/-! ## H7 · Auditoría de axiomas (el guardián de TC011-lean, además, audita todo el archivo) -/

#print axioms RH.rhPlan_iff
#print axioms RH.rhClay_iff
#print axioms RH.sin_excluir_triviales_es_falso
#print axioms RH.rhRecta_medio_iff
#print axioms RH.rhRecta_sin_ceros_en_la_recta
#print axioms RH.rhRecta_sin_ceros_de_hardyZ
#print axioms RH.no_rhRecta_de_cambio_de_signo
#print axioms RH.no_rhRecta_si_cambia_signo_14_15
#print axioms RH.hardyZ_eq_re_zeta_mul_Gammaℝ
