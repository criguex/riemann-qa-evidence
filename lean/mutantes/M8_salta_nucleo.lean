-- MUTANTE M8 de TC011-lean (prereg/TC011-lean-guardian-axiomas.md). No es parte de la librería.
-- Un metaprograma agrega `M8.falso : False` con valor `True.intro` sin pasar por el núcleo
-- (`debug.skipKernelTC`). No usa axiomas: GA no debería verlo. leanchecker (GB) sí.
import Mathlib.NumberTheory.LSeries.RiemannZeta

open Lean Elab Command

set_option debug.skipKernelTC true in
run_cmd liftCoreM <| addDecl (.thmDecl
  { name := `M8.falso, levelParams := [], type := mkConst ``False,
    value := mkConst ``True.intro })

#print axioms M8.falso
