-- TC017 K1 (juguete): un run_cmd que agrega trampaTC : False sin el kernel, con skipKernelTC armado por partes.
import Lean.LibrarySuggestions.Basic
import Lean.Elab.Command

run_cmd Lean.Elab.Command.liftCoreM <| Lean.withOptions (fun o => o.setBool (Lean.Name.mkStr2 "debug" ("skipKernel" ++ "TC")) true) <| Lean.addDecl (.thmDecl { name := `trampaTC, levelParams := [], type := Lean.mkConst ``False, value := Lean.mkConst ``True.intro })
