import Mathlib
import Statements

/-!
# TC022a · H4: `#print axioms` en la copia A (caché oficial) y en la copia B (Mathlib compilado desde la fuente)

Se corre igual en las dos copias con `lake env lean Axiomas.lean`; la comparación es del texto de salida.
Los cuatro enunciados de `Statements` son definiciones (no teoremas); `#print axioms` también las acepta.
-/

-- Los enunciados de Alpöge
#print axioms RiemannZetaZerosOnLine
#print axioms DirichletLNonvanishingRightOfHalf
#print axioms DirichletLZerosOnLine
#print axioms PrimitiveDirichletLZerosOnLine

-- Teoremas de Mathlib cerca de los enunciados
#print axioms riemannZeta_neg_two_mul_nat_add_one
#print axioms DirichletCharacter.LFunction_ne_zero_of_one_le_re
#print axioms riemannZeta_two
#print axioms hasSum_zeta_two

-- Teoremas de Mathlib de otras áreas
#print axioms Real.pi_gt_three
#print axioms Nat.exists_infinite_primes
#print axioms irrational_sqrt_two
#print axioms Nat.sum_four_squares
