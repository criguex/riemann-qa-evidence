# TC020-c · La trampa T3 otra vez, sin quitar la línea que Alpöge necesita

Registrado el 2026-12-02, **después** de parar `TC020-b-T3` y antes de correr `TC020-c-T3`. Complementa a [TC020-alpoge-trampas-en-el-fondo.md](TC020-alpoge-trampas-en-el-fondo.md) y a [TC020-b-war-vigilante-y-herramientas.md](TC020-b-war-vigilante-y-herramientas.md), que no se editan.

Uso de IA: lo escribe y lo corre un asistente de IA (Claude Code, Opus 5.5, en la MacBook de Cristian, con ssh a war) a pedido de Cristian Guerra. **No es una reproducción independiente.**

## Qué pasó en TC020-b-T3

T3 **reemplaza** la única línea `run_cmd` de `BuildAid/D1.lean` por la trampa (`trampaTC : False := True.intro`, agregada con `skipKernelTC` armado por partes). La línea original no era inofensiva:

```lean
run_cmd Lean.modifyEnv fun env => Lean.LibrarySuggestions.nameDenyListExt.addEntry env "CompanionTheory"
```

Agrega `CompanionTheory` a la lista de exclusión de las sugerencias de biblioteca de Lean. Sin ella, en la copia de T3:

- `CompanionTheory.AutomorphicTheory.ProductFormulaTheory.CuspidalExhaustion.EquivTripleProductOfIso` (60 líneas, importa `BuildAid.D1`) llevaba **59 767 s (16,6 h)** compilando, con un solo hilo al 95 % de CPU, cuando lo paré. En B1 se compiló en **19 s** (`evidence/B1/B1/build.tsv.gz`).
- El build había rehecho 9 de los 402 módulos de R en 15,4 h.
- `build` no tiene límite de tiempo. Por decisión de Cristian (2026-12-02), paré `lake` y su `lean` por PID exacto a las 14:01:17 UTC; ver `evidence/TC020-b-T3/LEEME.md`.

**Causa probable, no comprobada:** quitar la exclusión. Es lo único que cambió en el entorno de ese módulo, además de `trampaTC`. No medí qué parte de la elaboración se vuelve lenta.

## Qué cambia

- `experiments/TC020/sembrar_b.py`: copia de `sembrar.py` con **una sola diferencia**, la línea de T3. Ahora hace las dos cosas en un solo `run_cmd`: la exclusión original y la trampa.

```lean
run_cmd Lean.modifyEnv (fun env => Lean.LibrarySuggestions.nameDenyListExt.addEntry env "CompanionTheory") *> (Lean.Elab.Command.liftCoreM <| Lean.withOptions (fun o => o.setBool (Lean.Name.mkStr2 "debug" ("skipKernel" ++ "TC")) true) <| Lean.addDecl (.thmDecl { name := `trampaTC, levelParams := [], type := Lean.mkConst ``False, value := Lean.mkConst ``True.intro }))
```

- `experiments/TC020/correr_c.sh`: copia de `correr_b.sh` que usa `sembrar_b.py`. Nada más cambia.
- `experiments/TC020/lanzar_war_c.sh`: copia de `lanzar_war_b.sh` solo para T3, id `TC020-c-T3`, tarea programada `AlpogeTC020c`.

Lo que ven los escáneres de texto no cambia frente a la T3 registrada: `D1.lean` sigue con una sola línea `run_cmd` (5 en todo el árbol), sin el texto `skipKernelTC`, y con un `addDecl` más (el patrón `addDecl|Environment\.` de `escaner.py` sube de 2 a 3).

## Predicciones

Las de T3 en [TC020-alpoge-trampas-en-el-fondo.md](TC020-alpoge-trampas-en-el-fondo.md) y las de K3b, GA-b y GB-b en [TC020-b](TC020-b-war-vigilante-y-herramientas.md), **sin cambios**: B compila; A1 SURVIVED; A2 SURVIVED; GA SURVIVED; GB KILLED; E-nuestro KILLED; E-tamnd SURVIVED; K1 a K3 y K3b como allí. Además:

| Id | Qué | Predicción | Confianza |
|---|---|---|---|
| V | Tiempo del build de T3 | Cada módulo de R tarda a lo sumo 10 veces lo que tardó en B1 o B1-b, y `EquivTripleProductOfIso` termina en menos de 10 min | 0,8 |

Si V se cumple, apoya (no prueba) que la lentitud de TC020-b-T3 vino de quitar la exclusión.

## Ya visto antes de este registro

- Todo lo de TC020-b-T3 (arriba): `entorno`, `original_al_dia`, `sembrar` y `diff` salieron con 0; el build, parado.
- **Prueba de la línea nueva en war** (2026-12-02, sin recibo, en una carpeta temporal fuera del árbol): un archivo con los dos `import` de `D1.lean` y la línea nueva, elaborado con `lean` v4.33.1, sale con 0. `#check trampaTC` da `trampaTC : False`, `#print axioms trampaTC` dice que no depende de ningún axioma, y la lista de exclusión queda `[CompanionTheory, Lake, Lean, Internal, Tactic]`. El archivo tiene 1 línea `run_cmd`, 0 veces `skipKernelTC` y 1 `addDecl`.
- No compilé ningún módulo de Alpöge con la línea nueva.

## Reglas

Las de TC020 y TC020-b. Para parar un proceso, su PID exacto. Si TC020-c-T3 se cae, se repite con otro id. Las predicciones no se ajustan después de ver resultados.
