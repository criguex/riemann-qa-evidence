/-
Extra de TC002 (parte formal de TC-007 del plan externo v1.0, REQ-RH-003).
Registro previo: `prereg/TC002-fronteras-lean.md`, H7.

Solo un dato: σ₁(5040) = 19 344, el caso donde falla la desigualdad de Robin
(prueba R0/H3: σ(5040) supera a e^γ·5040·ln ln 5040 por 106,94). No hay aquí ninguna
implicación de la hipótesis de Riemann: Robin para todo n > 5040 equivale a ella y no
está en Mathlib (DEF-02, BLOQUEADO fuera de alcance).

Se demuestra con la multiplicatividad de σ (5040 = 2⁴·3²·5·7), sin `native_decide`:
cada paso lo revisa el núcleo de Lean.
-/
import Mathlib.NumberTheory.ArithmeticFunction.Misc
import Mathlib.Tactic.NormNum.Prime

open ArithmeticFunction
open scoped ArithmeticFunction.sigma

namespace RH

/-- σ₁(5040) = σ₁(2⁴)·σ₁(3²)·σ₁(5)·σ₁(7) = 31·13·6·8 = 19 344. -/
theorem sigma_5040 : σ 1 5040 = 19344 := by
  have h : (5040 : ℕ) = 2 ^ 4 * 3 ^ 2 * 5 ^ 1 * 7 ^ 1 := by norm_num
  rw [h, isMultiplicative_sigma.map_mul_of_coprime (by norm_num),
    isMultiplicative_sigma.map_mul_of_coprime (by norm_num),
    isMultiplicative_sigma.map_mul_of_coprime (by norm_num),
    sigma_one_apply_prime_pow (by norm_num), sigma_one_apply_prime_pow (by norm_num),
    sigma_one_apply_prime_pow (by norm_num), sigma_one_apply_prime_pow (by norm_num)]
  simp [Finset.sum_range_succ]

end RH

#print axioms RH.sigma_5040
