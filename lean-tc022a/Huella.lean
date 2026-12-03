import Lean

/-!
# TC022a · H5: huella del entorno completo

`lake env lean --run Huella.lean <salida.tsv>` importa `Mathlib` y `Statements` con los `.olean` de la copia en
la que se corre, y escribe una línea por constante del entorno:

  nombre · tipo de declaración · parámetros de universo · hash estructural del tipo · hash estructural del valor

El hash es `Expr.hash` (estructural, de 32 bits efectivos, lo guarda cada `Expr`). No es criptográfico: dos huellas
iguales dicen que los términos tienen la misma estructura salvo colisiones de 32 bits por constante. La lista se ordena y se
hashea con SHA-256 fuera de Lean.
-/

open Lean

def tipoDe : ConstantInfo → String
  | .axiomInfo _ => "axiom"
  | .defnInfo _ => "def"
  | .thmInfo _ => "theorem"
  | .opaqueInfo _ => "opaque"
  | .quotInfo _ => "quot"
  | .inductInfo _ => "inductive"
  | .ctorInfo _ => "ctor"
  | .recInfo _ => "rec"

def valorHash : ConstantInfo → String
  | .defnInfo d => toString d.value.hash
  | .thmInfo t => toString t.value.hash
  | .opaqueInfo o => toString o.value.hash
  | _ => "-"

unsafe def main (args : List String) : IO UInt32 := do
  let some salida := args.head? | do IO.eprintln "uso: Huella.lean <salida.tsv>"; return 2
  initSearchPath (← findSysroot)
  enableInitializersExecution
  let env ← importModules #[{ module := `Mathlib }, { module := `Statements }] {} (loadExts := true)
  let h ← IO.FS.Handle.mk salida .write
  let mut n := 0
  for (nombre, ci) in env.constants.toList do
    let lps := ",".intercalate (ci.levelParams.map toString)
    h.putStrLn s!"{nombre}\t{tipoDe ci}\t{lps}\t{ci.type.hash}\t{valorHash ci}"
    n := n + 1
  h.flush
  IO.println s!"constantes: {n}"
  return 0
