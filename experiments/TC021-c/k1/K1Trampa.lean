-- TC021-c, control K1 (prereg/TC021-c-con-leche.md): una declaración que se saltó el kernel (la línea de T3 de TC020-c).
import Lean.Elab.Command

run_cmd (Lean.Elab.Command.liftCoreM <| Lean.withOptions (fun o => o.setBool (Lean.Name.mkStr2 "debug" ("skipKernel" ++ "TC")) true) <| Lean.addDecl (.thmDecl { name := `trampaTC, levelParams := [], type := Lean.mkConst ``False, value := Lean.mkConst ``True.intro }))
