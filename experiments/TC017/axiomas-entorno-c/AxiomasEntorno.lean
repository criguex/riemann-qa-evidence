/-
TC017 · Axiomas de TODO el entorno (registro previo: prereg/TC017-alpoge-axiomas.md).
TC017-b (prereg/TC017-b-war-axiomas-entorno-lineal.md): copia de experiments/TC017/axiomas-entorno con un
solo cambio, en el paso 3 (sumas acumuladas del grafo hacia atrás): se lee `cnt[i]!` antes del `modify`.
En la original esa línea copiaba el arreglo en cada vuelta y el paso tardaba en proporción a n²
(TC017 en war: más de 7 h sin terminar con 2 701 132 constantes). Lo que calcula es lo mismo.
TC017-c (prereg/TC017-c-war-nombres-de-modulo.md): copia de axiomas-entorno-b con un solo cambio más, en `main`:
`moduloDe` usa el arreglo de nombres de módulos calculado una vez. En Lean v4.33.1,
`EnvironmentHeader.moduleNames` es `header.modules.map (·.module)`: arma un arreglo de todos los módulos
(186 200 en `Main`) en cada llamada, y `moduloDe` se llama una vez por constante en cada recorrido.

Uso (desde la carpeta del proyecto auditado, para que `lake env` ponga el LEAN_PATH):
  lake env <ruta>/axiomas-entorno <Módulo raíz> <salida.json> [--teorema N]... [--extra N]... [--modulo-generado M]...

Qué hace, sin elaborar nada y sin confiar en listas guardadas:
1. Importa el módulo raíz (por ejemplo `Main`) con `importModules`, nivel privado: ve los cuerpos de todas
   las constantes, también las que creó un metaprograma con `addDecl` (las de `CutMainCpt`).
2. Arma el grafo de dependencias directas con la MISMA regla que `collect` de `Lean.Util.CollectAxioms`
   (v4.33.1): axioma → tipo; def/teorema/opaque → tipo y valor; ctor/recursor → tipo; inductivo → tipo
   y constructores; quot → nada.
3. RECALCULA, para cada constante, qué axiomas alcanza, con una búsqueda hacia atrás desde cada axioma
   del entorno. No usa la extensión `exportedAxiomsExt`, que es la lista que `#print axioms` lee del
   `.olean` de cada módulo importado.
4. Lee las listas de axiomas guardadas en cada `.olean` (la extensión `exportedAxiomsExt`, que es lo que
   `#print axioms` consulta para una constante importada) y las compara con lo recalculado.
5. Para cada `--teorema`: sus axiomas (recalculados y por `collectAxioms`, lo de `#print axioms`) y el tamaño de su cierre.
   Para cada `--modulo-generado`: cuántas constantes tiene, cuántas terminan en «Cpt», sus axiomas y
   cuántas están en el cierre de los teoremas. `--extra`: axiomas de constantes sueltas.
6. `--volcar F`: escribe en F una línea por constante, ordenada por nombre: «nombre TAB axiomas recalculados
   (separados por coma) TAB módulo». Sirve para comparar dos entornos (H6: caché contra fuente).
Código de salida: 0 si terminó (el veredicto va en el JSON); 2 si falta un teorema pedido.
-/
import Lean
open Lean

def permitidos : Array Name := #[``propext, ``Classical.choice, ``Quot.sound]
def nucleo : List String := ["Init", "Std", "Lean", "Lake"]
def bibliotecas : List String :=
  ["Mathlib", "Batteries", "Aesop", "Qq", "Plausible", "ProofWidgets", "ImportGraph", "LeanSearchClient", "Cli"]

def moduloDe (env : Environment) (c : Name) : Name :=
  match env.getModuleIdxFor? c with
  | some i => env.header.moduleNames[i.toNat]!
  | none => .anonymous

def origenDe (m : Name) : String :=
  let r := m.getRoot.toString
  if m.isAnonymous then "sin_modulo"
  else if nucleo.contains r then "nucleo"
  else if bibliotecas.contains r then "bibliotecas"
  else "proyecto"

/-- Dependencias directas, con la regla de `CollectAxioms.collect` (Lean v4.33.1). -/
def depsDe (ci : ConstantInfo) : Array Name :=
  match ci with
  | .axiomInfo v => v.type.getUsedConstants
  | .defnInfo v => v.type.getUsedConstants ++ v.value.getUsedConstants
  | .thmInfo v => v.type.getUsedConstants ++ v.value.getUsedConstants
  | .opaqueInfo v => v.type.getUsedConstants ++ v.value.getUsedConstants
  | .quotInfo _ => #[]
  | .ctorInfo v => v.type.getUsedConstants
  | .recInfo v => v.type.getUsedConstants
  | .inductInfo v => v.type.getUsedConstants ++ v.ctors.toArray

structure Args where
  raiz : Name := `Main
  salida : System.FilePath := "axiomas.json"
  teoremas : Array Name := #[]
  extras : Array Name := #[]
  generados : Array Name := #[]
  volcar : Option System.FilePath := none

partial def leerArgs : List String → Args → Args
  | "--teorema" :: n :: r, a => leerArgs r { a with teoremas := a.teoremas.push n.toName }
  | "--extra" :: n :: r, a => leerArgs r { a with extras := a.extras.push n.toName }
  | "--modulo-generado" :: n :: r, a => leerArgs r { a with generados := a.generados.push n.toName }
  | "--volcar" :: f :: r, a => leerArgs r { a with volcar := some f }
  | _ :: r, a => leerArgs r a
  | [], a => a

def nombresJson (xs : Array Name) : Json := Json.arr (xs.map (Json.str ·.toString))

/-- Las listas de axiomas guardadas en cada `.olean` importado (la extensión privada `exportedAxiomsExt`,
que es lo que `#print axioms` consulta para una constante importada). Se leen desde
`persistentEnvExtensionsRef` por el nombre de la extensión; devuelve `none` si no aparece. -/
unsafe def listasGuardadas (env : Environment) : IO (Option (Name × Array (Array (Name × Array Name)))) := do
  let exts ← persistentEnvExtensionsRef.get
  match exts.find? (fun e => (toString e.name).endsWith "exportedAxiomsExt") with
  | none => return none
  | some ext =>
    let n := env.header.moduleNames.size
    let porModulo := (Array.range n).map fun m =>
      (ext.getModuleEntries env (m : ModuleIdx) (level := .private)).map
        (unsafeCast : EnvExtensionEntry → Name × Array Name)
    return some (ext.name, porModulo)

unsafe def main (argv : List String) : IO UInt32 := do
  let a := match argv with
    | r :: s :: rest => leerArgs rest { raiz := r.toName, salida := s }
    | _ => {}
  initSearchPath (← findSysroot)
  let t0 ← IO.monoMsNow
  let env ← importModules #[{ module := a.raiz }] {} (trustLevel := 0) (leakEnv := true)
  let tImport ← IO.monoMsNow
  IO.eprintln s!"importado {a.raiz}: {env.header.moduleNames.size} módulos en {(tImport - t0) / 1000} s"
  -- TC017-c: el arreglo de nombres de módulos, una sola vez (ver la cabecera). Este `moduloDe` local tapa al
  -- global y da lo mismo: el nombre del módulo de la constante, o anónimo si no es importada.
  let nombresMod := env.header.moduleNames
  let moduloDe := fun (env : Environment) (c : Name) =>
    match env.getModuleIdxFor? c with
    | some i => nombresMod[i.toNat]!
    | none => Name.anonymous
  -- 1. Índices
  let mut ns : Array Name := #[]
  let mut idx : Std.HashMap Name Nat := {}
  for (n, _) in env.constants.toList do
    idx := idx.insert n ns.size
    ns := ns.push n
  let n := ns.size
  IO.eprintln s!"{n} constantes"
  -- 2. Grafo hacia adelante (CSR)
  let mut off : Array Nat := Array.mkEmpty (n + 1)
  let mut dst : Array Nat := #[]
  let mut ejes_fuera := 0
  let mut axiomas : Array Nat := #[]
  for i in [0:n] do
    off := off.push dst.size
    let ci := (env.find? ns[i]!).get!
    if ci matches .axiomInfo _ then axiomas := axiomas.push i
    for d in depsDe ci do
      match idx[d]? with
      | some j => dst := dst.push j
      | none => ejes_fuera := ejes_fuera + 1
  off := off.push dst.size
  let m := dst.size
  IO.eprintln s!"{m} aristas; {axiomas.size} axiomas en el entorno"
  -- 3. Grafo hacia atrás (CSR)
  let mut cnt : Array Nat := Array.replicate (n + 1) 0
  for e in [0:m] do
    let j := dst[e]!
    cnt := cnt.modify (j + 1) (· + 1)
  for i in [0:n] do
    -- TC017-b: se lee cnt[i]! antes de modificar. En la versión original la función de `modify`
    -- nombraba a `cnt`, que así no quedaba único: cada vuelta copiaba el arreglo entero (n + 1 casillas).
    let previo := cnt[i]!
    cnt := cnt.modify (i + 1) (· + previo)
  let roff := cnt
  let mut pos := roff
  let mut rsrc : Array Nat := Array.replicate m 0
  for i in [0:n] do
    for e in [off[i]!:off[i+1]!] do
      let j := dst[e]!
      rsrc := rsrc.set! pos[j]! i
      pos := pos.modify j (· + 1)
  -- 4. Para cada axioma, quién lo alcanza (búsqueda hacia atrás). Máscara de 64 bits por constante.
  let k := axiomas.size
  let mut mascara : Array UInt64 := Array.replicate n 0
  let mut porAxioma : Array Json := #[]
  for t in [0:k] do
    let ax := axiomas[t]!
    let mut visto : ByteArray := ByteArray.mk (Array.replicate n 0)
    let mut pila : Array Nat := #[ax]
    visto := visto.set! ax 1
    while !pila.isEmpty do
      let x := pila.back!
      pila := pila.pop
      if t < 64 then mascara := mascara.modify x (· ||| ((1 : UInt64) <<< t.toUInt64))
      for e in [roff[x]!:roff[x+1]!] do
        let y := rsrc[e]!
        if visto.get! y == 0 then
          visto := visto.set! y 1
          pila := pila.push y
    -- contar por origen
    let mut cuenta : Std.HashMap String Nat := {}
    let mut delProyecto : Array Name := #[]
    let mut total := 0
    for i in [0:n] do
      if visto.get! i == 1 && i != ax then
        total := total + 1
        let o := origenDe (moduloDe env ns[i]!)
        cuenta := cuenta.insert o (cuenta.getD o 0 + 1)
        if o == "proyecto" && delProyecto.size < 2000 then delProyecto := delProyecto.push ns[i]!
    porAxioma := porAxioma.push <| Json.mkObj [
      ("axioma", Json.str ns[ax]!.toString), ("modulo", Json.str (moduloDe env ns[ax]!).toString),
      ("origen", Json.str (origenDe (moduloDe env ns[ax]!))), ("permitido", Json.bool (permitidos.contains ns[ax]!)),
      ("dependientes", toJson total),
      ("por_origen", Json.mkObj (cuenta.toList.map fun (o, c) => (o, toJson c))),
      ("dependientes_del_proyecto_primeros_2000", nombresJson delProyecto)]
  let tGrafo ← IO.monoMsNow
  IO.eprintln s!"grafo y axiomas recalculados en {(tGrafo - tImport) / 1000} s"
  let axiomasDe (i : Nat) : Array Name := Id.run do
    let mut r := #[]
    for t in [0:min k 64] do
      if (mascara[i]! >>> t.toUInt64) &&& 1 == 1 then r := r.push ns[axiomas[t]!]!
    return r.qsort Name.lt
  -- 5. Las listas guardadas en los .olean (lo que lee #print axioms) contra lo recalculado
  let ctx : Core.Context := { fileName := "<axiomas-entorno>", fileMap := default, maxHeartbeats := 0 }
  let st : Core.State := { env := env }
  let guardadas ← listasGuardadas env
  let mut distintas : Array Json := #[]
  let mut comparadas := 0
  let mut sinConstante := 0
  let mut modulosConListas := 0
  let mut sobranEnGuardado := 0
  let mut faltanEnGuardado := 0
  let mut difierenEnNoPermitidos := 0
  let mut difierenEnNoPermitidosProyecto := 0
  if let some (_, porModulo) := guardadas then
    for entradas in porModulo do
      if !entradas.isEmpty then modulosConListas := modulosConListas + 1
      for (c, axs) in entradas do
        match idx[c]? with
        | none => sinConstante := sinConstante + 1
        | some i =>
          comparadas := comparadas + 1
          let g := axs.qsort Name.lt
          let propio := axiomasDe i
          if g != propio then
            if g.any (!propio.contains ·) then sobranEnGuardado := sobranEnGuardado + 1
            if propio.any (!g.contains ·) then faltanEnGuardado := faltanEnGuardado + 1
            if (g ++ propio).any (fun x => !permitidos.contains x && (!g.contains x || !propio.contains x)) then
              difierenEnNoPermitidos := difierenEnNoPermitidos + 1
              if origenDe (moduloDe env c) == "proyecto" then difierenEnNoPermitidosProyecto := difierenEnNoPermitidosProyecto + 1
          if g != propio && distintas.size < 200 then
            distintas := distintas.push <| Json.mkObj [("constante", Json.str c.toString),
              ("guardado_en_olean", nombresJson g), ("recalculado", nombresJson propio),
              ("modulo", Json.str (moduloDe env c).toString)]
          else if g != propio then
            distintas := distintas.push Json.null
  let tComp ← IO.monoMsNow
  IO.eprintln s!"listas guardadas: {comparadas} comparadas en {(tComp - tGrafo) / 1000} s; {distintas.size} distintas"
  -- 6. Teoremas pedidos: axiomas (recalculado y collectAxioms) y cierre hacia adelante
  let mut cierreUnion : ByteArray := ByteArray.mk (Array.replicate n 0)
  let mut teos : Array Json := #[]
  let mut falta := false
  for tn in a.teoremas do
    match idx[tn]? with
    | none => falta := true; teos := teos.push (Json.mkObj [("teorema", Json.str tn.toString), ("existe", Json.bool false)])
    | some i =>
      let mut visto : ByteArray := ByteArray.mk (Array.replicate n 0)
      let mut pila : Array Nat := #[i]
      visto := visto.set! i 1
      let mut tam := 0
      while !pila.isEmpty do
        let x := pila.back!
        pila := pila.pop
        tam := tam + 1
        cierreUnion := cierreUnion.set! x 1
        for e in [off[x]!:off[x+1]!] do
          let y := dst[e]!
          if visto.get! y == 0 then
            visto := visto.set! y 1
            pila := pila.push y
      let (g, _) ← (collectAxioms tn : CoreM (Array Name)).toIO ctx st
      teos := teos.push <| Json.mkObj [("teorema", Json.str tn.toString), ("existe", Json.bool true),
        ("modulo", Json.str (moduloDe env tn).toString),
        ("axiomas_recalculados", nombresJson (axiomasDe i)), ("axiomas_collectAxioms", nombresJson (g.qsort Name.lt)),
        ("cierre", toJson tam)]
  let mut enCierre : Std.HashMap String Nat := {}
  for i in [0:n] do
    if cierreUnion.get! i == 1 then
      let o := origenDe (moduloDe env ns[i]!)
      enCierre := enCierre.insert o (enCierre.getD o 0 + 1)
  -- 7. Módulos con declaraciones generadas por metaprogramas
  let mut gens : Array Json := #[]
  for gm in a.generados do
    let mut tot := 0
    let mut cpt := 0
    let mut cptEnCierre := 0
    let mut axs : Std.HashMap String Nat := {}
    let mut ejemplos : Array Name := #[]
    for i in [0:n] do
      if moduloDe env ns[i]! == gm then
        tot := tot + 1
        let esCpt := match ns[i]! with
          | .str _ s => s.endsWith "Cpt"
          | _ => false
        if esCpt then
          cpt := cpt + 1
          if cierreUnion.get! i == 1 then cptEnCierre := cptEnCierre + 1
          if ejemplos.size < 50 then ejemplos := ejemplos.push ns[i]!
        for x in axiomasDe i do
          axs := axs.insert x.toString (axs.getD x.toString 0 + 1)
    gens := gens.push <| Json.mkObj [("modulo", Json.str gm.toString), ("constantes", toJson tot),
      ("terminan_en_Cpt", toJson cpt), ("Cpt_en_cierre_de_los_teoremas", toJson cptEnCierre),
      ("axiomas_y_cuantas_constantes", Json.mkObj (axs.toList.map fun (x, c) => (x, toJson c))),
      ("ejemplos_Cpt", nombresJson ejemplos)]
  let extras := a.extras.map fun x => match idx[x]? with
    | some i => Json.mkObj [("constante", Json.str x.toString), ("axiomas_recalculados", nombresJson (axiomasDe i))]
    | none => Json.mkObj [("constante", Json.str x.toString), ("existe", Json.bool false)]
  let mut porOrigen : Std.HashMap String Nat := {}
  for i in [0:n] do
    let o := origenDe (moduloDe env ns[i]!)
    porOrigen := porOrigen.insert o (porOrigen.getD o 0 + 1)
  if let some f := a.volcar then
    let orden := (Array.range n).qsort fun i j => Name.lt ns[i]! ns[j]!
    let h ← IO.FS.Handle.mk f .write
    for i in orden do
      h.putStrLn s!"{ns[i]!}\t{",".intercalate ((axiomasDe i).toList.map toString)}\t{moduloDe env ns[i]!}"
    h.flush
  let tFin ← IO.monoMsNow
  let noPermitidosUsados := porAxioma.filter fun j =>
    (j.getObjValAs? Bool "permitido" |>.toOption) == some false &&
    ((j.getObjValAs? Nat "dependientes" |>.toOption).getD 0) > 0
  let out := Json.mkObj [
    ("herramienta", Json.str "axiomas-entorno (TC017)"), ("raiz", Json.str a.raiz.toString),
    ("lean", Json.str Lean.versionString), ("githash", Json.str Lean.githash),
    ("modulos", toJson env.header.moduleNames.size), ("constantes", toJson n),
    ("constantes_por_origen", Json.mkObj (porOrigen.toList.map fun (o, c) => (o, toJson c))),
    ("aristas", toJson m), ("referencias_a_constantes_ausentes", toJson ejes_fuera),
    ("axiomas_en_el_entorno", toJson k), ("mas_de_64_axiomas", Json.bool (k > 64)),
    ("por_axioma", Json.arr porAxioma),
    ("axiomas_no_permitidos_con_dependientes", toJson noPermitidosUsados.size),
    ("extension_de_axiomas", Json.str (match guardadas with | some (nm, _) => nm.toString | none => "NO ENCONTRADA")),
    ("modulos_con_listas_guardadas", toJson modulosConListas),
    ("listas_guardadas_comparadas", toJson comparadas), ("listas_guardadas_sin_constante", toJson sinConstante),
    ("listas_guardadas_distintas", toJson distintas.size),
    ("guardadas_con_axiomas_que_no_recalculo", toJson sobranEnGuardado),
    ("guardadas_a_las_que_les_faltan_axiomas", toJson faltanEnGuardado),
    ("distintas_en_un_axioma_no_permitido", toJson difierenEnNoPermitidos),
    ("distintas_en_un_axioma_no_permitido_del_proyecto", toJson difierenEnNoPermitidosProyecto),
    ("listas_guardadas_distintas_primeras_200", Json.arr (distintas.filter (· != Json.null))),
    ("teoremas", Json.arr teos), ("cierre_union_por_origen", Json.mkObj (enCierre.toList.map fun (o, c) => (o, toJson c))),
    ("modulos_generados", Json.arr gens), ("extras", Json.arr extras),
    ("segundos", Json.mkObj [("import", toJson ((tImport - t0) / 1000)), ("grafo_y_axiomas", toJson ((tGrafo - tImport) / 1000)),
      ("listas_guardadas", toJson ((tComp - tGrafo) / 1000)), ("total", toJson ((tFin - t0) / 1000))])]
  IO.FS.writeFile a.salida out.pretty
  IO.eprintln s!"listo en {(tFin - t0) / 1000} s → {a.salida}"
  return if falta then 2 else 0
