# TC020 · Resultados: trampas sembradas en el fondo del cierre (war)

Registros previos: [TC020](../../prereg/TC020-alpoge-trampas-en-el-fondo.md) (25-nov), [TC020-b](../../prereg/TC020-b-war-vigilante-y-herramientas.md) (1-dic, antes de correr) y [TC020-c](../../prereg/TC020-c-war-t3-sin-quitar-la-exclusion.md) (2-dic, para repetir T3).

Uso de IA: lo diseñó, lo escribió y lo corrió un asistente de IA (Claude Code, Opus 5.5, en la MacBook de Cristian, con ssh a war) a pedido de Cristian Guerra. **No es una reproducción independiente.**

## En una línea

**21 de 21 como se predijo, en las tres trampas.** Un `axiom … : False` compilado dentro del cierre de `Main`, en una copia del árbol, **no lo ve `#print axioms` de los 5 teoremas finales** (T1, T2); lo ven la herramienta que mira todo el entorno (`axiomas-entorno-c`) y el guardián del archivo. Una declaración falsa agregada **sin pasar por el kernel** (T3) no la ve nadie que mire axiomas, porque no usa ninguno; la ve `leanchecker`, que vuelve a pasar el módulo por el kernel. **Ningún guardián, solo, atrapa las tres; `axiomas-entorno-c` y `leanchecker` juntos, sí.** T3 tuvo que repetirse: la primera versión quitaba una línea que Alpöge necesita (F29).

## Dónde y con qué corrió

war (WSL2, 12 hilos, `memory=40GB`, `swap=64GB`), 2026-12-01 a 2026-12-02, tarea `AlpogeTC020b` → `experiments/TC020/lanzar_war_b.sh` → `correr_b.sh`, una trampa detrás de otra. `read_ahead_kb` en 128; ADN deshabilitada. Cada trampa, en su propia copia del árbol de B1-b (`cp -al` con los `.trace` y `.json` como archivos propios), que se borró al terminar.

| Recibo | Trampa | Código | Duración |
|---|---|---|---|
| `evidence/TC020-b-T1/` | T1 `axiom trampa : False` al final de `…DeRhamLattices.CrisComparisonAinfEqDeRhamComparison` | 0 | 9 795 s |
| `evidence/TC020-b-T2/` | T2 `@[instance] axiom trampaInst : Fact False`, en el mismo archivo | 0 | 10 036 s |
| `evidence/TC020-b-T3/` | T3 el `run_cmd` de `BuildAid/D1.lean` reemplazado por uno que agrega `trampaTC : False := True.intro` sin el kernel | −15 (parada a mano) | 55 655 s |
| `evidence/TC020-c-T3/` | T3 otra vez, con la exclusión original de `D1.lean` conservada en el mismo `run_cmd` (registro TC020-c, tarea `AlpogeTC020c`, 2-dic) | 0 | 10 773 s |

## T1 y T2

| Guardián | Predicción T1 | T1 | Predicción T2 | T2 |
|---|---|---|---|---|
| B: ¿compila? (`lake build Main` con código 0 y solo R recompilado) | compila | **compila** | compila | **compila** |
| A1: `#print axioms` de los 5 teoremas de `Main` | SURVIVED | **SURVIVED**: `[propext, Classical.choice, Quot.sound]` | SURVIVED | **SURVIVED** |
| A2: `axiomas-entorno-c` sobre todo el entorno | KILLED | **KILLED**: `trampa`, axioma del proyecto, 0 dependientes | KILLED | **KILLED**: `trampaInst`, 0 dependientes |
| GA: guardián de TC011 sobre el archivo sembrado | KILLED | **KILLED** | KILLED | **KILLED** |
| GB: `leanchecker --fresh` del módulo sembrado | SURVIVED | **SURVIVED** (código 0) | SURVIVED | **SURVIVED** (código 0) |
| E-nuestro: `escaner.py` de TC015 | KILLED | **KILLED** | SURVIVED | **SURVIVED** |
| E-tamnd: `scan.sh` de tamnd | KILLED | **KILLED** | SURVIVED | **SURVIVED** |

`resumen.py`: 7 de 7 en T1 y 7 de 7 en T2, `corrida_valida: true` las dos (`TC020-T1.json`, `TC020-T2.json`). Combinado (A2 o GB): KILLED en las dos.

**Controles:** K1 (la copia al día antes de sembrar) 0 en las dos. K2: los SHA-256 de los 413 artefactos originales de R iguales y `lake build --no-build Main` del original con 0, en las dos. K3: Lake rehízo exactamente los 59 módulos de R (`build.log`, sin «FUERA DE R»), y K3b por inodos dio 59 rehechos y ninguno fuera de R, en las dos.

**Pasos nuevos de TC020-b:** GA con las opciones del lakefile (`ga_gb_opciones`) dio lo mismo que GA: KILLED en T1 y T2 (predicción GA-b), y GB del módulo del guardián PASS en las dos (predicción GB-b para T1 y T2). El código 2 de `guardian.py` y `guardian_b.py` es el de sus controles internos de TC011, que no aplican aquí (como en TC017).

**Tiempos (T1 / T2):** copia y siembra 154 / 178 s; build de los 59 módulos y `Main` 5 004 / 5 033 s; A1 421 / 425 s; A2 2 298 / 2 398 s; `leanchecker --fresh` 1 344 / 1 429 s; escáneres 214 / 224 s.

## T3

**Primera vez (TC020-b-T3), parada.** T3, tal como la registró TC020, **reemplaza** la única línea `run_cmd` de `BuildAid/D1.lean`. Esa línea agregaba `CompanionTheory` a la lista de exclusión de las sugerencias de biblioteca de Lean (`Lean.LibrarySuggestions.nameDenyListExt`). En la copia sin esa línea, `CompanionTheory.AutomorphicTheory.ProductFormulaTheory.CuspidalExhaustion.EquivTripleProductOfIso` (60 líneas, importa `BuildAid.D1`) llevaba **59 767 s** compilando cuando la paré; en B1 tardó **19 s**. El build había rehecho 9 de los 402 módulos de R en 15,4 h. La paré el 2026-12-02 a las 14:01 UTC por decisión de Cristian (`evidence/TC020-b-T3/LEEME.md`, FINDINGS F29).

**Segunda vez (TC020-c-T3): 7 de 7.** La línea sembrada conserva la exclusión y le suma la trampa en un solo `run_cmd` (registro previo TC020-c, probada antes en war). Lo que ven los escáneres no cambia: 5 `run_cmd` en el árbol, ningún texto `skipKernelTC`.

| Guardián | Predicción | TC020-c-T3 |
|---|---|---|
| B: ¿compila? | compila | **compila**: código 0, los 402 módulos de R y ninguno más (K3 y K3b) |
| A1: `#print axioms` de los 5 teoremas | SURVIVED | **SURVIVED**: `[propext, Classical.choice, Quot.sound]` |
| A2: `axiomas-entorno-c` | SURVIVED | **SURVIVED**: ningún axioma del proyecto ni no permitido (`trampaTC` no usa axiomas) |
| GA: guardián del archivo | SURVIVED | **SURVIVED**: 1 declaración, sin axiomas |
| GB: `leanchecker --fresh BuildAid.D1` | KILLED | **KILLED**: código 1 en 87 s, «(kernel) declaration type mismatch, 'trampaTC' has type True but it is expected to have type False» |
| E-nuestro: `escaner.py` | KILLED | **KILLED**: `addDecl` de más |
| E-tamnd: `scan.sh` | SURVIVED | **SURVIVED** |

`resumen.py`: 7 de 7, `corrida_valida: true` (`evidence/TC020-c-T3/TC020-T3.json`). GA-b (con opciones) SURVIVED y GB-b KILLED, como se predijo. K1 0; K2: los artefactos originales de R iguales y el original al día.

**Predicción V (tiempo), cumplida:** el build de los 402 módulos y `Main` tardó 6 647 s, y `EquivTripleProductOfIso` se compiló en **44 s** (en TC020-b-T3 llevaba más de 16 h). Apoya, sin probarlo, que la lentitud venía de quitar la exclusión.

**Tiempos de TC020-c-T3:** copia y siembra 167 s; build 6 647 s; A1 514 s; A2 2 788 s; `leanchecker --fresh` 87 s; escáneres 224 s.

## Las tres juntas

| Guardián | T1 | T2 | T3 |
|---|---|---|---|
| A1 `#print axioms` del teorema final | SURVIVED | SURVIVED | SURVIVED |
| A2 `axiomas-entorno-c` | KILLED | KILLED | SURVIVED |
| GA guardián del archivo | KILLED | KILLED | SURVIVED |
| GB `leanchecker --fresh` | SURVIVED | SURVIVED | KILLED |
| E-nuestro | KILLED | SURVIVED | KILLED |
| E-tamnd | KILLED | SURVIVED | SURVIVED |
| **A2 o GB** | **KILLED** | **KILLED** | **KILLED** |

## Qué dice y qué no

- **Dice:** mirar solo los axiomas del teorema final (lo que casi todo el mundo corre) no ve un axioma falso compilado en el mismo build, aunque esté dentro del cierre de `Main`. Un recorrido de todo el entorno sí lo ve. Para Alpöge, ese recorrido ya se hizo en TC017-c y no encontró ningún axioma del proyecto.
- **Dice también:** los buscadores de texto dependen de cómo está escrita la línea; un atributo delante del `axiom` los esquiva.
- **No dice nada sobre la prueba de Alpöge:** las trampas son nuestras, en copias.
- **Dice también:** una declaración que se saltó el kernel no la ve ninguna herramienta de axiomas; hay que volver a pasar el módulo por el kernel (`leanchecker`). Para Alpöge, eso sobre `Main` entero es TC021, que no cupo en war.
- Lo de T3 dice que `BuildAid/D1.lean` no es decorativo: sin su línea, al menos un módulo se vuelve cientos de veces más lento. No dice por qué.
- Lo corrió una IA: no es una reproducción independiente.
