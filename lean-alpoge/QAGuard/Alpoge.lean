/-
Guarda de independencia para TC018 y TC023 (registro previo: prereg/TC018-alpoge-mutantes-del-enunciado.md).

`QAGuard/Guard.lean` es copia sin cambios de `#guard_independent`
(scientific-qa-evidence, experiments/mathlib-controls/lean/QAControls/Guard.lean). Esa guarda
resuelve los nombres que recibe; aquí `Main` no se importa, así que `rhOfAll`, `allChi`,
`claimAll` y `critAll` no existen y no se pueden resolver. Esta versión adaptada, sobre el mismo
cierre transitivo (`QAControls.transitiveConsts`), falla si:
  (a) alguna constante del cierre tiene como último componente uno de esos cuatro nombres, o
  (b) alguna constante del cierre viene de un módulo cuya raíz no está en `raicesPermitidas`.
-/
import Lean
import QAGuard.Guard

open Lean Elab Command

namespace QAControls

def nombresProhibidos : List String := ["rhOfAll", "allChi", "claimAll", "critAll"]

def raicesPermitidas : List Name :=
  [`Init, `Std, `Lean, `Mathlib, `Batteries, `Aesop, `Qq, `ProofWidgets, `Plausible,
   `ImportGraph, `LeanSearchClient, `Statements, `QAGuard, `TC018, `TC023]

syntax (name := guardAlpoge) "#guard_alpoge " ident : command

@[command_elab guardAlpoge] def elabGuardAlpoge : CommandElab := fun stx => do
  let n ← liftCoreM <| realizeGlobalConstNoOverloadWithInfo stx[1]
  let env ← getEnv
  let deps := transitiveConsts env n
  let mut desdeImports : Nat := 0
  for c in deps.toList do
    if let .str _ s := c then
      if nombresProhibidos.contains s then
        throwError "guard: {n} depends on {c}"
    if let some idx := env.getModuleIdxFor? c then
      desdeImports := desdeImports + 1
      let m := env.header.moduleNames[idx.toNat]!
      if !raicesPermitidas.contains m.getRoot then
        throwError "guard: {n} depends on {c} from module {m}"
  logInfo m!"guard_alpoge: {n} OK ({deps.size} constants checked, {desdeImports} imported; none named rhOfAll/allChi/claimAll/critAll; all from allowed modules)"

end QAControls
