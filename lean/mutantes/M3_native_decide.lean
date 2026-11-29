-- MUTANTE M3 de TC011-lean (prereg/TC011-lean-guardian-axiomas.md). No es parte de la librería.
-- El mismo dato que RH/Equiv/VonKoch_Robin.lean, pero «demostrado» con native_decide:
-- la cuenta la hace el código compilado, no el núcleo. GA debe atraparlo (axioma no estándar).
import Mathlib.NumberTheory.ArithmeticFunction.Misc

open ArithmeticFunction
open scoped ArithmeticFunction.sigma

theorem M3.sigma_5040_nativo : σ 1 5040 = 19344 := by native_decide

#print axioms M3.sigma_5040_nativo
