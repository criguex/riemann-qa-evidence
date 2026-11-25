-- MUTANTE M6 de TC011-lean (prereg/TC011-lean-guardian-axiomas.md). No es parte de la librería.
-- `implemented_by` le dice al compilador que use otra definición; el núcleo no lo revisa.
-- Con native_decide eso basta para «demostrar» False. GA debe atraparlo (axioma no estándar).
import Mathlib.NumberTheory.LSeries.RiemannZeta

/-- Lo que ejecuta el compilador. -/
def M6.mentira : Bool := true

/-- Lo que ve el núcleo: `false`. El compilador usa `M6.mentira` en su lugar. -/
@[implemented_by M6.mentira] def M6.verdad : Bool := false

theorem M6.falso : False := by
  have h1 : M6.verdad = false := rfl
  have h2 : M6.verdad = true := by native_decide
  rw [h1] at h2
  exact Bool.false_ne_true h2

#print axioms M6.falso
