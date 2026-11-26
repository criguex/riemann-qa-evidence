/-
TC018-m3 · M3d en Lean: el valor basura `LFunction (1 : DirichletCharacter ℂ N) 1` no es 0.
Registro previo: `prereg/TC018-m3-caso-N-mayor-que-1.md`.

TC018 dejó demostrado `m3_iff : M3 ↔ (original ∧ ∀ N, LFunction 1 1 ≠ 0)` y el caso N = 1.
Aquí se calcula el valor basura para todo N y se muestra que no es 0, con lo que el mutante M3
(quitar `(χ ≠ 1 ∨ s ≠ 1)` de `DirichletLNonvanishingRightOfHalf`) es EQUIVALENTE al original.

Importa solo Mathlib (0df444a), el `Statements.lean` original de Alpöge, el mutante M3 y los
puentes de TC018. No importa `Main` ni nada de la prueba. Sin axiomas propios.

Idea. El carácter trivial es par, así que para s ≠ 0
  L_M(s) = (Λ₀(s) − M^(−s)·χ(0)/s − M^(−s)·c_M/(1 − s)) / Γℝ(s),   c_M = Σ_j χ(j),
y en s = 1 el último término es x/0 = 0 (convención de Mathlib). La parte `regular M` (sin ese
término) es continua en 1 y vale L_M(1) ahí. Con L_N = P·ζ fuera de 1 (P(s) = ∏_{p|N}(1 − p^(−s)))
y ζ = L_1, la parte regular de L_N es P·(parte regular de ζ) + Q(s)/((s − 1)·Γℝ(s)), con
Q = P − N^(−s)·c_N y Q(1) = 0 (los dos residuos coinciden). El límite en 1 da
  L_N(1) = P(1)·ζ(1) + Q′(1) = P(1)·(γ − log 4π)/2 + Σ_{p|N} (∏_{q≠p}(1 − 1/q))·(log p)/p + P(1)·log N,
que es positivo para N ≥ 2.
-/
import Statements
import TC018.Mutantes.M3
import TC018.Puentes
import QAGuard.Alpoge

open Complex Filter Topology

namespace TC018.M3N

/-- Parte regular en s = 1 de la L-función del carácter trivial módulo M: la fórmula completada
sin el término con `1 / (1 - s)`. -/
noncomputable def regular (M : ℕ) [NeZero M] (s : ℂ) : ℂ :=
  (ZMod.completedLFunction₀ (⇑(1 : DirichletCharacter ℂ M)) s
    - (M : ℂ) ^ (-s) * (1 : DirichletCharacter ℂ M) 0 / s) / Gammaℝ s

lemma uno_par (M : ℕ) : (1 : DirichletCharacter ℂ M).Even :=
  MulChar.one_apply isUnit_one.neg

lemma L_eq_completada (M : ℕ) [NeZero M] {s : ℂ} (hs : s ≠ 0) :
    DirichletCharacter.LFunction (1 : DirichletCharacter ℂ M) s =
      (ZMod.completedLFunction₀ (⇑(1 : DirichletCharacter ℂ M)) s
        - (M : ℂ) ^ (-s) * (1 : DirichletCharacter ℂ M) 0 / s
        - (M : ℂ) ^ (-s) * (∑ j, (1 : DirichletCharacter ℂ M) j) / (1 - s)) / Gammaℝ s := by
  rw [DirichletCharacter.LFunction_eq_completed_div_gammaFactor _ _ (Or.inl hs),
    (uno_par M).gammaFactor_def, DirichletCharacter.completedLFunction,
    ZMod.completedLFunction_eq]

/-- En s = 1 la parte regular es el valor basura de Mathlib. -/
lemma regular_uno (M : ℕ) [NeZero M] :
    regular M 1 = DirichletCharacter.LFunction (1 : DirichletCharacter ℂ M) 1 := by
  rw [L_eq_completada M one_ne_zero, regular, sub_self, div_zero, sub_zero]

/-- Fuera de 0 y 1, la L-función es la parte regular más el término polar. -/
lemma L_eq_regular_add (M : ℕ) [NeZero M] {s : ℂ} (hs0 : s ≠ 0) :
    DirichletCharacter.LFunction (1 : DirichletCharacter ℂ M) s =
      regular M s + (M : ℂ) ^ (-s) * (∑ j, (1 : DirichletCharacter ℂ M) j)
        / ((s - 1) * Gammaℝ s) := by
  rw [L_eq_completada M hs0, regular, sub_div, sub_eq_add_neg, div_div, ← div_neg,
    show -((1 - s) * Gammaℝ s) = (s - 1) * Gammaℝ s by ring]

lemma continuousAt_regular (M : ℕ) [NeZero M] : ContinuousAt (regular M) 1 := by
  have hM : (M : ℂ) ≠ 0 := Nat.cast_ne_zero.mpr (NeZero.ne M)
  have hΓ : ContinuousAt Gammaℝ 1 := hasDerivAt_Gammaℝ_one.continuousAt
  refine ContinuousAt.div ?_ hΓ (by rw [Gammaℝ_one]; exact one_ne_zero)
  refine (ZMod.differentiable_completedLFunction₀ _).continuous.continuousAt.sub ?_
  refine ContinuousAt.div ?_ continuousAt_id one_ne_zero
  exact ((continuous_neg.const_cpow (Or.inl hM)).continuousAt).mul continuousAt_const

/-- Los dos residuos en s = 1 coinciden: c_N / N = ∏_{p|N} (1 − 1/p). -/
lemma residuo (N : ℕ) [NeZero N] :
    (∑ j, (1 : DirichletCharacter ℂ N) j) / N = ∏ p ∈ N.primeFactors, (1 - (p : ℂ)⁻¹) := by
  have h1 := ZMod.LFunction_residue_one (N := N) (⇑(1 : DirichletCharacter ℂ N))
  have h2 := DirichletCharacter.LFunctionTrivChar_residue_one (N := N)
  rw [Finset.sum_div]
  exact tendsto_nhds_unique h1 h2

lemma suma_modulo_uno : ∑ j, (1 : DirichletCharacter ℂ 1) j = 1 := by
  rw [Fintype.sum_subsingleton _ 1, map_one]

/-- El factor de Euler y su derivada en 1. -/
noncomputable def P (N : ℕ) (s : ℂ) : ℂ := ∏ p ∈ N.primeFactors, (1 - (p : ℂ) ^ (-s))

noncomputable def P' (N : ℕ) : ℂ :=
  ∑ p ∈ N.primeFactors,
    (∏ q ∈ N.primeFactors.erase p, (1 - (q : ℂ) ^ (-(1 : ℂ)))) • (-((p : ℂ) ^ (-(1 : ℂ)) * Complex.log p * (-1)))

lemma hasDerivAt_P (N : ℕ) : HasDerivAt (P N) (P' N) 1 := by
  unfold P P'
  refine HasDerivAt.fun_finsetProd (f := fun (p : ℕ) (s : ℂ) => 1 - (p : ℂ) ^ (-s)) fun p hp => ?_
  have hp0 : (p : ℂ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.prime_of_mem_primeFactors hp).ne_zero
  exact ((hasDerivAt_neg (1 : ℂ)).const_cpow (Or.inl hp0)).const_sub 1

/-- Fórmula del valor basura, en ℂ. -/
theorem valor_basura_complejo (N : ℕ) [NeZero N] :
    DirichletCharacter.LFunction (1 : DirichletCharacter ℂ N) 1 =
      P N 1 * riemannZeta 1 +
        (P' N - (N : ℂ) ^ (-(1 : ℂ)) * Complex.log N * (-1) * ∑ j, (1 : DirichletCharacter ℂ N) j) := by
  set c := ∑ j, (1 : DirichletCharacter ℂ N) j with hc
  have hN : (N : ℂ) ≠ 0 := Nat.cast_ne_zero.mpr (NeZero.ne N)
  -- Q = P − N^(−s)·c, con Q(1) = 0
  set Q : ℂ → ℂ := fun s => P N s - (N : ℂ) ^ (-s) * c with hQdef
  set Q' := P' N - (N : ℂ) ^ (-(1 : ℂ)) * Complex.log N * (-1) * c with hQ'def
  have hQ : HasDerivAt Q Q' 1 :=
    (hasDerivAt_P N).sub (((hasDerivAt_neg (1 : ℂ)).const_cpow (Or.inl hN)).mul_const c)
  have hQ1 : Q 1 = 0 := by
    have hr := residuo N
    simp only [hQdef, P, cpow_neg_one]
    rw [← hr, sub_eq_zero, ← hc]
    field_simp
  -- Q(s)/((s − 1)·Γℝ(s)) → Q′(1)
  have hlimQ : Tendsto (fun s => Q s / ((s - 1) * Gammaℝ s)) (𝓝[≠] 1) (𝓝 Q') := by
    have h := (hasDerivAt_iff_tendsto_slope.mp hQ).mul
      ((hasDerivAt_Gammaℝ_one.continuousAt.inv₀ (by rw [Gammaℝ_one]; exact one_ne_zero)).tendsto.mono_left
        nhdsWithin_le_nhds)
    simp only [Pi.inv_apply, Gammaℝ_one, inv_one, mul_one] at h
    refine h.congr fun s => ?_
    simp only [slope_def_field, hQ1, sub_zero]
    rw [← div_eq_mul_inv, div_div]
  -- la parte regular de L_N, en función de la de ζ
  have heq : (fun s => P N s * regular 1 s + Q s / ((s - 1) * Gammaℝ s)) =ᶠ[𝓝[≠] 1] regular N := by
    have h0 : ∀ᶠ s in 𝓝[≠] (1 : ℂ), s ≠ 0 :=
      (eventually_ne_nhds (one_ne_zero : (1 : ℂ) ≠ 0)).filter_mono nhdsWithin_le_nhds
    filter_upwards [h0, self_mem_nhdsWithin] with s hs0 hs1
    have h1 := L_eq_regular_add N hs0
    have h2 : DirichletCharacter.LFunction (1 : DirichletCharacter ℂ N) s = P N s * riemannZeta s :=
      DirichletCharacter.LFunctionTrivChar_eq_mul_riemannZeta hs1
    have h3 := L_eq_regular_add 1 hs0
    rw [DirichletCharacter.LFunction_modOne_eq, suma_modulo_uno, Nat.cast_one, one_cpow,
      one_mul] at h3
    simp only [hQdef]
    linear_combination h1 - h2 - P N s * h3
  have hlim : Tendsto (regular N) (𝓝[≠] 1) (𝓝 (P N 1 * regular 1 1 + Q')) := by
    refine Tendsto.congr' heq (Tendsto.add (Tendsto.mul ?_ ?_) hlimQ)
    · exact (hasDerivAt_P N).continuousAt.tendsto.mono_left nhdsWithin_le_nhds
    · exact (continuousAt_regular 1).tendsto.mono_left nhdsWithin_le_nhds
  have hcont := (continuousAt_regular N).tendsto.mono_left (nhdsWithin_le_nhds (s := {(1 : ℂ)}ᶜ))
  have := tendsto_nhds_unique hcont hlim
  rw [regular_uno, regular_uno, DirichletCharacter.LFunction_modOne_eq] at this
  exact this

/-! ## El valor en números reales -/

/-- ∏_{p|N} (1 − 1/p) = φ(N)/N. -/
noncomputable def p1 (N : ℕ) : ℝ := ∏ p ∈ N.primeFactors, (1 - (p : ℝ)⁻¹)

/-- Σ_{p|N} (∏_{q|N, q≠p} (1 − 1/q))·(log p)/p: la derivada de P en 1. -/
noncomputable def d (N : ℕ) : ℝ :=
  ∑ p ∈ N.primeFactors, (∏ q ∈ N.primeFactors.erase p, (1 - (q : ℝ)⁻¹)) * ((p : ℝ)⁻¹ * Real.log p)

/-- El valor basura de ζ en 1 según Mathlib: (γ − log 4π)/2. -/
noncomputable def z : ℝ := (Real.eulerMascheroniConstant - Real.log (4 * Real.pi)) / 2

/-- El valor basura de `LFunction 1 1`, como número real. -/
noncomputable def valor (N : ℕ) : ℝ := p1 N * z + d N + p1 N * Real.log N

theorem valor_basura (N : ℕ) [NeZero N] :
    DirichletCharacter.LFunction (1 : DirichletCharacter ℂ N) 1 = (valor N : ℂ) := by
  have hN : (N : ℂ) ≠ 0 := Nat.cast_ne_zero.mpr (NeZero.ne N)
  have hc : ∑ j, (1 : DirichletCharacter ℂ N) j = N * (p1 N : ℂ) := by
    have hr := residuo N
    rw [div_eq_iff hN] at hr
    rw [hr, p1]
    push_cast
    ring
  have hP : P N 1 = (p1 N : ℂ) := by
    simp only [P, p1, cpow_neg_one]
    push_cast
    rfl
  have hP' : P' N = (d N : ℂ) := by
    simp only [P', d, cpow_neg_one, smul_eq_mul]
    push_cast
    refine Finset.sum_congr rfl fun p _ => ?_
    rw [← Complex.natCast_log]
    ring
  have hz : riemannZeta 1 = (z : ℂ) := by
    rw [riemannZeta_one, z, ofReal_div, ofReal_sub, ofReal_log (by positivity : (0 : ℝ) ≤ 4 * Real.pi)]
    norm_cast
  rw [valor_basura_complejo, hP, hP', hz, hc, cpow_neg_one, ← Complex.natCast_log, valor]
  push_cast
  field_simp
  ring

/-! ## Positividad para N ≥ 2 -/

lemma z_neg : z < 0 := by
  unfold z
  have hγ := Real.eulerMascheroniConstant_lt_two_thirds
  have h1 : 1 < Real.log (4 * Real.pi) := by
    rw [Real.lt_log_iff_exp_lt (by positivity)]
    have := Real.exp_one_lt_d9
    have := Real.pi_gt_three
    linarith
  linarith

lemma clave (p : ℕ) (hp : p.Prime) : 0 < (1 - (p : ℝ)⁻¹) * z + Real.log p := by
  have hγ := Real.one_half_lt_eulerMascheroniConstant
  have hπ := Real.pi_lt_d2
  have hπ0 := Real.pi_pos
  rcases hp.eq_two_or_odd with rfl | hodd
  · -- p = 2: basta γ > 0 y 4π < 16
    have h16 : Real.log (4 * Real.pi) < Real.log 16 :=
      Real.log_lt_log (by positivity) (by linarith)
    have h2 : Real.log 16 = 4 * Real.log 2 := by
      rw [show (16 : ℝ) = 2 ^ 4 by norm_num, Real.log_pow]; norm_num
    unfold z
    push_cast
    linarith
  · -- p ≥ 3: basta γ > 1/2, log x ≤ x − 1 y π < 3,15
    have hp3 : (3 : ℝ) ≤ p := by
      have := hp.two_le
      exact_mod_cast (show 3 ≤ p by omega)
    have hlog3 : Real.log 3 ≤ Real.log p := Real.log_le_log (by norm_num) hp3
    have hsplit : Real.log (4 * Real.pi) = Real.log 9 + Real.log (4 * Real.pi / 9) := by
      rw [← Real.log_mul (by norm_num) (by positivity)]; congr 1; ring
    have h9 : Real.log 9 = 2 * Real.log 3 := by
      rw [show (9 : ℝ) = 3 ^ 2 by norm_num, Real.log_pow]; norm_num
    have hle := Real.log_le_sub_one_of_pos (show 0 < 4 * Real.pi / 9 by positivity)
    have hzn := z_neg
    have hinv : 0 ≤ (p : ℝ)⁻¹ := by positivity
    have hzp : z ≤ (1 - (p : ℝ)⁻¹) * z := by nlinarith
    have : 0 < z + Real.log 3 := by unfold z; linarith
    linarith

theorem valor_pos (N : ℕ) (hN : 2 ≤ N) : 0 < valor N := by
  set p := N.minFac
  have hp : p.Prime := Nat.minFac_prime (by omega)
  have hpS : p ∈ N.primeFactors := Nat.mem_primeFactors.mpr ⟨hp, Nat.minFac_dvd N, by omega⟩
  have hfac : ∀ q ∈ N.primeFactors, 0 < 1 - (q : ℝ)⁻¹ := by
    intro q hq
    have h2 : (2 : ℝ) ≤ q := by exact_mod_cast (Nat.prime_of_mem_primeFactors hq).two_le
    have : (q : ℝ)⁻¹ ≤ 2⁻¹ := inv_anti₀ (by norm_num) h2
    linarith
  set E := ∏ q ∈ N.primeFactors.erase p, (1 - (q : ℝ)⁻¹) with hEdef
  have hE : 0 < E := Finset.prod_pos fun q hq => hfac q (Finset.mem_of_mem_erase hq)
  have hp1 : p1 N = (1 - (p : ℝ)⁻¹) * E := (Finset.mul_prod_erase _ _ hpS).symm
  have hd : E * ((p : ℝ)⁻¹ * Real.log p) ≤ d N := by
    refine Finset.single_le_sum
      (f := fun r => (∏ q ∈ N.primeFactors.erase r, (1 - (q : ℝ)⁻¹)) * ((r : ℝ)⁻¹ * Real.log r))
      (fun r hr => mul_nonneg
        (Finset.prod_nonneg fun q hq => (hfac q (Finset.mem_of_mem_erase hq)).le)
        (mul_nonneg (by positivity) (Real.log_natCast_nonneg r))) hpS
  have hlog : Real.log p ≤ Real.log N :=
    Real.log_le_log (by exact_mod_cast hp.pos) (by exact_mod_cast Nat.minFac_le (by omega))
  have hk := mul_pos hE (clave p hp)
  have h3 : 0 ≤ (1 - (p : ℝ)⁻¹) * E * (Real.log N - Real.log p) :=
    mul_nonneg (mul_nonneg (hfac p hpS).le hE.le) (sub_nonneg.mpr hlog)
  have hval : valor N = E * ((1 - (p : ℝ)⁻¹) * z + Real.log p)
      + (d N - E * ((p : ℝ)⁻¹ * Real.log p))
      + (1 - (p : ℝ)⁻¹) * E * (Real.log N - Real.log p) := by
    rw [valor, hp1]; ring
  rw [hval]
  linarith

/-! ## M3d y M3 -/

/-- M3d: para todo N, el valor basura `LFunction (1 : DirichletCharacter ℂ N) 1` no es 0. -/
theorem m3d_valor_basura_ne_cero :
    ∀ (N : ℕ) [NeZero N], DirichletCharacter.LFunction (1 : DirichletCharacter ℂ N) 1 ≠ 0 := by
  intro N _
  rcases (show N = 1 ∨ 2 ≤ N by have := NeZero.ne N; omega) with rfl | hN
  · exact TC018.m3c_modulo_uno
  · rw [valor_basura]
    exact_mod_cast (valor_pos N hN).ne'

/-- M3: quitar `(χ ≠ 1 ∨ s ≠ 1)` da un enunciado equivalente al original. -/
theorem m3_equivalente :
    TC018.M3.DirichletLNonvanishingRightOfHalf ↔ DirichletLNonvanishingRightOfHalf :=
  ⟨TC018.m3a_implica_original,
   fun h => TC018.m3b_original_y_basura h m3d_valor_basura_ne_cero⟩

end TC018.M3N

/-! ## Guarda de independencia -/

#guard_alpoge TC018.M3N.valor_basura_complejo
#guard_alpoge TC018.M3N.valor_basura
#guard_alpoge TC018.M3N.valor_pos
#guard_alpoge TC018.M3N.m3d_valor_basura_ne_cero
#guard_alpoge TC018.M3N.m3_equivalente

/-! ## Axiomas -/

#print axioms TC018.M3N.valor_basura_complejo
#print axioms TC018.M3N.valor_basura
#print axioms TC018.M3N.valor_pos
#print axioms TC018.M3N.m3d_valor_basura_ne_cero
#print axioms TC018.M3N.m3_equivalente
