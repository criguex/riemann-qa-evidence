-- TC021: copia de scientific-qa-evidence/evidence/codex-2026-10-20/formal-controls/kernel_validation/ReplayExport.lean
-- (SHA-256 1e8427a0886471e4d55974acd8d567258480f66a57e233d2d46526f6c637b16b), adaptada a Lean v4.33.1.
-- Registro previo: prereg/TC021-alpoge-kernel-independiente.md
import Lean
import Export.Parse

def streamFromString (value : String) : BaseIO IO.FS.Stream := do
  let buffer ← IO.mkRef { data := value.toUTF8 }
  return IO.FS.Stream.ofBuffer buffer

def main (args : List String) : IO UInt32 := do
  if args.length != 1 then
    IO.eprintln "usage: ReplayExport <export.ndjson>"
    return 64
  -- Se lee el archivo en flujo (como lean4lean --import), no entero en memoria: el export real pesa GB.
  let handle ← IO.FS.Handle.mk args.head! .read
  let stream := IO.FS.Stream.ofHandle handle
  let exported ← try
    Export.parseStream stream
  catch error =>
    IO.eprintln s!"EXPORT_PARSE_REJECT: {error}"
    return 3
  let environment ← Lean.mkEmptyEnvironment
  try
    -- v4.33.1: la API es `Lean.Environment.replay` (no `Kernel.Environment.replay`, que es de v4.34).
    -- Como Comparator v4.33.0, se quitan Quot.mk, Quot.lift y Quot.ind: el kernel los agrega con `Quot`.
    let constMap := exported.constMap.erase `Quot.mk |>.erase `Quot.lift |>.erase `Quot.ind
    let _ ← environment.replay constMap
    IO.println "LEAN_KERNEL_ACCEPT"
    return 0
  catch error =>
    IO.eprintln s!"LEAN_KERNEL_REJECT: {error}"
    return 2
