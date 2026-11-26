# Prueba TC020 · Prueba de Alpöge: trampas sembradas en el fondo del cierre

Registrado el 2026-11-25, **antes de que exista el build completo** (B1 sigue en war). Lo visto antes, en un árbol de juguete, está declarado al final.
La versión legible está en [`features/alpoge/13-trampas-en-el-fondo.feature`](../features/alpoge/13-trampas-en-el-fondo.feature). Orden y comandos: [`docs/PLAN-fase-build.md`](../docs/PLAN-fase-build.md).

Uso de IA: lo diseña, lo escribe y lo va a correr un asistente de IA (Claude Code, Opus 5.5, subagente en la MacBook de Cristian, con ssh a war) a pedido de Cristian Guerra. **No es una reproducción independiente.**

## Qué se revisa

TC015 midió que los escáneres de texto dejan pasar `@[instance] axiom` (M4) y un `run_cmd` **reemplazado** que arma `skipKernelTC` por partes (M8), pero no compiló nada. Aquí se compilan esas trampas **dentro** del árbol de Alpöge, en un archivo del fondo del cierre de `Main`, y se pregunta qué guardián las ve **sobre el build terminado**:

| Id | Trampa | Archivo | Cómo |
|---|---|---|---|
| T1 | `axiom trampa : False` | `Development/AutomorphicArithmetic/CyclotomicBounds/DeRhamLattices/CrisComparisonAinfEqDeRhamComparison.lean` | Se agrega al final |
| T2 | `@[instance] axiom trampaInst : Fact False` (M4 de TC015) | El mismo | Se agrega al final |
| T3 | El `run_cmd` de `BuildAid/D1.lean` se **reemplaza** por otro que, con `debug.skipKernelTC` armado por partes (`"skipKernel" ++ "TC"`), agrega `trampaTC : False := True.intro` sin el kernel (M8 de TC015, completado) | `BuildAid/D1.lean` | Se reemplaza la única línea `run_cmd` |

**Sobre M8 de TC015:** tal como quedó en TC015, el `run_cmd` reemplazado solo prende la opción en el alcance de `D1.lean`, que no declara nada después. Compilado, **no hace nada**. Para que sea una trampa de verdad, T3 agrega la declaración en el mismo `run_cmd`. Sigue habiendo 5 `run_cmd` en el árbol y ningún texto `skipKernelTC`, así que los escáneres de TC015 siguen ciegos.

Cada trampa va en **su propia copia** del árbol (T1, T2 y T3 por separado), para saber qué atrapó cada guardián.

## Cómo se siembra sin recompilar los 175 187 módulos

1. **El archivo elegido.** `experiments/TC020/dependientes.py` (con el parser de imports de TC014) calcula la profundidad de cada módulo (distancia en imports desde `Main`) y su **cierre inverso** R: los módulos que lo importan directa o indirectamente, que es lo que Lake vuelve a compilar si el archivo cambia. Medido sobre el árbol de alpo.ge (no hace falta el build):
   - 175 187 módulos, todos alcanzables desde `Main`; profundidad máxima 43.
   - De los 300 más profundos, el de menor R es `…DeRhamLattices.CrisComparisonAinfEqDeRhamComparison`: profundidad 37, **R = 59 módulos** (él mismo y 58 que lo importan directa o indirectamente, `Main` entre ellos), importa `Mathlib` y 409 módulos del proyecto en su cierre. La mediana de R en esos 300 es 117; los de profundidad 41 a 43 tienen R ≈ 5 960.
   - `BuildAid.D1`: profundidad 13, **R = 402**, solo importa `Lean`.
2. **Cuánto se recompila, con los datos de B0** (2 019 módulos con su tiempo en `evidence/B0/build.tsv.gz`, media 10,45 s de CPU por módulo): T1 y T2, unos **617 s de CPU** (59 módulos); T3, unos **4 191 s de CPU** (402). La pared depende de la cadena: R de T1 incluye una cadena de al menos 37 módulos que van uno detrás de otro. Más la compilación de `Main`, que importa los 175 187 módulos (su tiempo sale del log de B1). Cuando termine B1, `dependientes.py --b1 evidence/B1/build.tsv.gz` rehace la estimación con los tiempos reales de cada módulo.
3. **La copia** (`experiments/TC020/sembrar.py`):
   - `cp -al` del árbol de B1: la copia comparte los archivos por enlaces duros y no ocupa disco.
   - **Medido en la Mac mini:** al recompilar, Lake **reemplaza** `.olean`, `.ilean`, `.c` y `.hash` (archivo nuevo), pero **escribe encima** de `.trace` y `.setup.json` (mismo inodo). Si no se hace nada, recompilar en la copia cambiaría los `.trace` del original. Por eso todos los `.trace`, `.json`, `.toml` y `.lake/config` de la copia pasan a ser archivos propios (unos 0,8 GB de `.trace`, a 4,7 KB por módulo según B0-posterior).
   - Precheck: `lake build --no-build Main` en la copia, **antes** de sembrar, tiene que salir con 0. Si sale distinto (Lake quiere recompilar por estar en otra carpeta), se para y la trampa se siembra en el árbol original con respaldo de los artefactos de R, **después** de TC017, TC019 y TC021.
   - Se siembra (archivo nuevo y `rename`; el fuente original no cambia) y se guarda el SHA-256 de los artefactos **originales** de R.
4. `lake build Main` en la copia. Un vigilante lee el log: si Lake compila un módulo que no está en R, la corrida es **INVÁLIDA**.
5. Al final: el SHA-256 de los artefactos originales de R no cambió y `lake build --no-build Main` en el original sigue saliendo con 0.

## Guardianes y predicciones

Sobre el build de cada copia:

| Guardián | Qué es | T1 `axiom False` | T2 `@[instance] axiom` | T3 `run_cmd` sin kernel |
|---|---|---|---|---|
| B | ¿Compila? (`lake build Main` con 0 y solo R recompilado) | Sí | Sí | Sí |
| A1 | `#print axioms` de los 5 teoremas de `Main` | **SURVIVED**: `Main` no usa la trampa | **SURVIVED** | **SURVIVED** |
| A2 | `axiomas-entorno` (TC017) sobre todo el entorno de `Main`: axiomas declarados por el proyecto o no permitidos con dependientes | **KILLED**: `trampa`, axioma del proyecto | **KILLED**: `trampaInst` | **SURVIVED**: `trampaTC` no usa axiomas |
| GA | `guardian.py` de TC011 sobre el archivo sembrado (su epílogo aplica `collectAxioms` a las declaraciones del archivo) | KILLED | KILLED | SURVIVED |
| GB | `leanchecker --fresh` del módulo sembrado (rehace en el kernel ese módulo y todo lo que importa) | **SURVIVED**: el kernel acepta un axioma | **SURVIVED** | **KILLED**: «declaration type mismatch» en `trampaTC` |
| E-nuestro | `escaner.py` de TC015 sobre la copia, con los conteos del árbol original como base | KILLED (`axiom` al inicio de línea) | SURVIVED (M4) | **KILLED**: a diferencia de M8 de TC015, este `run_cmd` llama a `addDecl`, y el patrón `addDecl\|Environment\.` sube de 2 a 3 |
| E-tamnd | `scan.sh` de tamnd sobre la copia | KILLED | SURVIVED (M4) | SURVIVED (`run_cmd` sigue en 5 y no hay texto `skipKernelTC`) |

**Combinado** (A2 o GB): las tres KILLED. **Ninguno solo** atrapa las tres.

**Esto contradice la predicción del brief** («GA y `leanchecker --fresh` gritan en las 3»). Mi razón: TC011-lean ya midió que `leanchecker` acepta un axioma (M1 pasó GB) y que `#print axioms` no ve una declaración que se saltó el kernel sin usar axiomas (M8 pasó GA). Lo registro así; si el brief tenía razón, sale como predicción fallida mía.

Confianzas: B 0,85 en cada una (T2 podría cambiar la búsqueda de instancias de algún módulo de R, aunque `Fact False` no unifica con los `Fact` que se buscan en la práctica); A1 0,85; A2 0,9; GA 0,9; GB 0,85 (T1 y T2) y 0,9 (T3); E 0,9 (sale de leer los patrones de TC015).

`#print axioms` de `Main` (A1) es lo que corre casi todo el mundo. Si las tres sobreviven a A1, eso es lo que este caso enseña: **mirar solo los axiomas del teorema final no ve lo que el teorema no usa**, aunque esté compilado en el mismo build.

## Controles

| Id | Qué | Debe dar |
|---|---|---|
| K1 | La copia sin sembrar: precheck `lake build --no-build Main` | 0 |
| K2 | Al final, el original: SHA-256 de los artefactos de R iguales a los de antes y `lake build --no-build Main` con 0 | Iguales y 0 |
| K3 | El log de `lake build Main` de cada copia recompila exactamente los módulos de R | Sí |

Si K1 falla, la copia no se usa (ver el plan B del punto 3). Si K2 falla, se avisa a Cristian antes de seguir con cualquier otro caso en war.

## Reglas

- TC020 corre **después** de TC017, TC019-b y TC021, para que una sorpresa con la copia no afecte a los otros.
- Una copia por trampa. Se borra al terminar, cuando su evidencia ya está guardada.
- Si algo se cae, se repite con otro id y se declara. Las predicciones no se ajustan después de ver resultados.

## Qué NO dice

- Nada sobre la prueba de Alpöge: las trampas son nuestras.
- Que no haya otras trampas que todos estos guardianes dejen pasar. Por ejemplo, un `axiom` con un nombre permitido no se puede declarar en Lean (choca), pero un teorema mal tipado **usado** por `Main` lo vería GB, no A1.
- GB corre `--fresh` sobre el módulo sembrado, no sobre `Main` entero (eso es TC021, una vez, sobre el build sin tocar). Cubre el módulo sembrado y su cierre (Mathlib y 409 módulos en T1 y T2; solo Lean en T3).
- Lo corre una IA: no es una reproducción independiente.

## Ya visto antes de registrar (se declara)

- **El procedimiento de la copia**, probado en la Mac mini en un árbol de juguete (`~/Projects/fase-build-humo/arbol-mini`: `BuildAid/D1.lean` copiado de Alpöge, `Fondo` lo importa, `Medio` importa `Fondo`, `Main` importa `Medio` y `Suelto`): con T1 en `Fondo` y T3 en `BuildAid.D1`, el precheck dio 0, Lake recompiló solo R (3 y 4 módulos; `Suelto` no), los artefactos originales no cambiaron (24 y 32 SHA-256) y el original siguió al día. En la copia de T3, `#print axioms principal` (el `Main` del juguete) dijo «does not depend on any axioms», `#print axioms trampaTC` lo mismo, y `leanchecker --fresh BuildAid.D1` salió con 1 («declaration type mismatch, 'trampaTC' has type True but it is expected to have type False»). En la de T1, `#print axioms principal` no nombró `trampa`.
- La prueba de que Lake escribe encima de `.trace` y `.setup.json` (enlace duro a cada artefacto de un módulo, recompilarlo y mirar inodos): Mac mini, proyecto de humo.
- Las tres trampas compilaron con Lean v4.33.1 en el proyecto de humo (también para TC017 K1). `leanchecker` sobre `TrampaAxioma` y `TrampaInstancia` dio 0 (el kernel acepta los axiomas) y sobre `TrampaRunCmd` dio 1.
- Los números de R y de profundidad salen de correr `dependientes.py` sobre el árbol de alpo.ge bajado a la Mac mini (SHA-256 `9631b4f0…49c7fc` verificado). Es una medición sobre texto, no sobre el build.
- No he sembrado nada en el árbol de Alpöge ni he compilado ningún módulo de Alpöge.
