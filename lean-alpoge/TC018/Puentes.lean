/-
TC018 · Mutantes del enunciado de la prueba de Alpöge: los teoremas puente.
Registro previo: `prereg/TC018-alpoge-mutantes-del-enunciado.md`.

Importa solo Mathlib (0df444a), el `Statements.lean` original de Alpöge (copia byte a byte) y los
mutantes generados por `experiments/TC018/mutar.py`. No importa `Main` ni nada de la prueba.

Nada de esto dice algo sobre la verdad de RH ni de GRH, ni sobre la prueba de Alpöge: los teoremas
hablan de los ENUNCIADOS. No hay axiomas propios. Las premisas numéricas (signo de Z) quedan como
hipótesis; las certifica FLINT fuera de Lean (`experiments/TC018/premisa_flint.py`).
-/
import Statements
import TC018.Mutantes.M1
import TC018.Mutantes.M2
import TC018.Mutantes.M3
import TC018.Mutantes.M4
import TC018.Mutantes.M5
import TC018.Mutantes.KEQ
import TC018.HardyZ
import QAGuard.Alpoge

open Complex

namespace TC018

/-! ## Controles -/

/-- C1 (el control del brief): el enunciado de Alpöge es, por definición, el de Mathlib. -/
theorem c1_rfl : RiemannZetaZerosOnLine = RiemannHypothesis := rfl

/-- K-EQ: el mutante neutro `1 / 2 → 2⁻¹` es equivalente. -/
theorem keq_equivalente : KEQ.RiemannZetaZerosOnLine ↔ RiemannZetaZerosOnLine := by
  unfold KEQ.RiemannZetaZerosOnLine RiemannZetaZerosOnLine
  simp only [one_div]

/-! ## Puntos de la recta crítica -/

theorem recta_no_trivial (t : ℝ) : ¬∃ n : ℕ, (1 / 2 + t * I : ℂ) = -2 * ((n : ℂ) + 1) := by
  rintro ⟨n, hn⟩
  have hre := congrArg Complex.re hn
  have hn0 : (0 : ℝ) ≤ n := Nat.cast_nonneg n
  simp at hre
  linarith

theorem recta_ne_uno (t : ℝ) : (1 / 2 + t * I : ℂ) ≠ 1 := by
  intro h
  have hre := congrArg Complex.re h
  norm_num at hre

/-! ## M2 · sin «no trivial»: KILLED -/

theorem m2_refutado : ¬ M2.RiemannZetaZerosOnLine := by
  intro h
  have hz : riemannZeta (-2) = 0 := by
    simpa using riemannZeta_neg_two_mul_nat_add_one 0
  have hre := h (-2) hz (by norm_num)
  norm_num at hre

/-! ## M1 · recta en ⅓: KILLED condicional -/

/-- Sin premisa: M1 junto con el original dicen que ζ no tiene ceros no triviales. -/
theorem m1_y_original_sin_ceros (h1 : M1.RiemannZetaZerosOnLine) (h : RiemannZetaZerosOnLine) :
    ∀ s : ℂ, riemannZeta s = 0 → (¬∃ n : ℕ, s = -2 * ((n : ℂ) + 1)) → s ≠ 1 → False := by
  intro s hz hnt hs1
  have a := h1 s hz hnt hs1
  have b := h s hz hnt hs1
  rw [a] at b
  norm_num at b

theorem m1_refutado_si_cambia_signo {a b : ℝ} (hab : a ≤ b) (hs : hardyZ a * hardyZ b < 0) :
    ¬ M1.RiemannZetaZerosOnLine := by
  intro h
  obtain ⟨t, _, hz⟩ := cero_en_la_recta_de_cambio_de_signo hab hs
  have hre := h _ hz (recta_no_trivial t) (recta_ne_uno t)
  norm_num at hre

/-- El caso a = 14, b = 15: la premisa la certifica FLINT (frontera de confianza). -/
theorem m1_refutado_14_15 (h : hardyZ 14 * hardyZ 15 < 0) : ¬ M1.RiemannZetaZerosOnLine :=
  m1_refutado_si_cambia_signo (by norm_num) h

/-! ## M5 · `1 / 2 ≤ s.re` en la no anulación: KILLED condicional -/

theorem m5_refutado_si_cambia_signo {a b : ℝ} (hab : a ≤ b) (hs : hardyZ a * hardyZ b < 0) :
    ¬ M5.DirichletLNonvanishingRightOfHalf := by
  intro h
  obtain ⟨t, _, hz⟩ := cero_en_la_recta_de_cambio_de_signo hab hs
  have hL := h 1 (1 : DirichletCharacter ℂ 1) (1 / 2 + t * I) (by simp)
    (Or.inr (recta_ne_uno t))
  rw [DirichletCharacter.LFunction_modOne_eq] at hL
  exact hL hz

theorem m5_refutado_14_15 (h : hardyZ 14 * hardyZ 15 < 0) :
    ¬ M5.DirichletLNonvanishingRightOfHalf :=
  m5_refutado_si_cambia_signo (by norm_num) h

/-! ## M4 · `0 ≤ s.re` en los ceros de Dirichlet: KILLED -/

/-- El carácter trivial módulo 2 se anula en s = 0 por su factor de Euler (1 − 2^(−s)). -/
theorem LFunction_trivial_dos_cero : DirichletCharacter.LFunction (1 : DirichletCharacter ℂ 2) 0 = 0 := by
  have h := DirichletCharacter.LFunctionTrivChar_eq_mul_riemannZeta (N := 2) (s := 0) zero_ne_one
  rw [DirichletCharacter.LFunctionTrivChar] at h
  rw [h]
  apply mul_eq_zero_of_left
  apply Finset.prod_eq_zero (i := 2)
  · simp [Nat.prime_two]
  · simp

theorem m4_refutado : ¬ M4.DirichletLZerosOnLine := by
  intro h
  have hre := h 2 1 0 (le_refl _) (by simp) LFunction_trivial_dos_cero
  norm_num at hre

/-! ## M3 · sin `(χ ≠ 1 ∨ s ≠ 1)`: todo depende del valor basura `LFunction 1 1` -/

/-- M3a: M3 implica el original (tiene una hipótesis menos). -/
theorem m3a_implica_original (h : M3.DirichletLNonvanishingRightOfHalf) :
    DirichletLNonvanishingRightOfHalf :=
  fun N _ χ s hs _ => h N χ s hs

/-- M3 dice, en particular, que el valor basura no es 0 para ningún N. -/
theorem m3_da_valor_basura (h : M3.DirichletLNonvanishingRightOfHalf) :
    ∀ (N : ℕ) [NeZero N], DirichletCharacter.LFunction (1 : DirichletCharacter ℂ N) 1 ≠ 0 :=
  fun N _ => h N 1 1 (by norm_num)

/-- M3b: el original más «el valor basura no es 0» dan M3. -/
theorem m3b_original_y_basura (h : DirichletLNonvanishingRightOfHalf)
    (hb : ∀ (N : ℕ) [NeZero N], DirichletCharacter.LFunction (1 : DirichletCharacter ℂ N) 1 ≠ 0) :
    M3.DirichletLNonvanishingRightOfHalf := by
  intro N _ χ s hs
  by_cases hχ : χ = 1
  · by_cases hs1 : s = 1
    · subst hχ
      subst hs1
      exact hb N
    · exact h N χ s hs (Or.inr hs1)
  · exact h N χ s hs (Or.inl hχ)

/-- M3 ↔ (original ∧ el valor basura nunca es 0). -/
theorem m3_iff : M3.DirichletLNonvanishingRightOfHalf ↔
    (DirichletLNonvanishingRightOfHalf ∧
      ∀ (N : ℕ) [NeZero N], DirichletCharacter.LFunction (1 : DirichletCharacter ℂ N) 1 ≠ 0) :=
  ⟨fun h => ⟨m3a_implica_original h, m3_da_valor_basura h⟩,
   fun h => m3b_original_y_basura h.1 h.2⟩

/-- M3c: el caso N = 1 es ζ(1) ≠ 0 (valor basura de Mathlib). -/
theorem m3c_modulo_uno : DirichletCharacter.LFunction (1 : DirichletCharacter ℂ 1) 1 ≠ 0 := by
  rw [DirichletCharacter.LFunction_modOne_eq]
  exact riemannZeta_one_ne_zero

end TC018

/-! ## Guarda de independencia (C2 y cada teorema puente) -/

-- C2 (la guarda despierta) va aparte, en senuelos/C2*.lean: cada uno tiene que NO compilar.

#guard_alpoge TC018.c1_rfl
#guard_alpoge TC018.keq_equivalente
#guard_alpoge TC018.m2_refutado
#guard_alpoge TC018.m1_y_original_sin_ceros
#guard_alpoge TC018.m1_refutado_14_15
#guard_alpoge TC018.m5_refutado_14_15
#guard_alpoge TC018.m4_refutado
#guard_alpoge TC018.m3_iff
#guard_alpoge TC018.m3c_modulo_uno
#guard_alpoge TC018.hardyZ_eq_re_zeta_mul_Gammaℝ
#guard_alpoge TC018.m1_refutado_si_cambia_signo
#guard_alpoge TC018.m5_refutado_si_cambia_signo
#guard_alpoge TC018.LFunction_trivial_dos_cero
#guard_alpoge TC018.m3a_implica_original
#guard_alpoge TC018.m3_da_valor_basura
#guard_alpoge TC018.m3b_original_y_basura
#guard_alpoge TC018.cero_en_la_recta_de_cambio_de_signo

/-! ## Axiomas -/

#print axioms TC018.c1_rfl
#print axioms TC018.keq_equivalente
#print axioms TC018.m2_refutado
#print axioms TC018.m1_y_original_sin_ceros
#print axioms TC018.m1_refutado_si_cambia_signo
#print axioms TC018.m1_refutado_14_15
#print axioms TC018.m5_refutado_si_cambia_signo
#print axioms TC018.m5_refutado_14_15
#print axioms TC018.LFunction_trivial_dos_cero
#print axioms TC018.m4_refutado
#print axioms TC018.m3a_implica_original
#print axioms TC018.m3_da_valor_basura
#print axioms TC018.m3b_original_y_basura
#print axioms TC018.m3_iff
#print axioms TC018.m3c_modulo_uno
#print axioms TC018.hardyZ_eq_re_zeta_mul_Gammaℝ
#print axioms TC018.cero_en_la_recta_de_cambio_de_signo
