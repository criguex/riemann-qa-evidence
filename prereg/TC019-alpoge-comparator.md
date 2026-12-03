# Prueba TC019 · Prueba de Alpöge: Comparator contra el desafío de `Statements.lean`

Registrado el 2026-11-25, **antes de que exista el build completo** (B1 sigue en war) y antes de correr Comparator sobre nada que no sea un juguete. Lo visto antes está declarado al final.
La versión legible está en [`features/alpoge/12-comparator.feature`](../features/alpoge/12-comparator.feature). Orden, máquinas y comandos: [`docs/PLAN-fase-build.md`](../docs/PLAN-fase-build.md).

Uso de IA: lo diseña, lo escribe y lo va a correr un asistente de IA (Claude Code, Opus 5.5, subagente en la MacBook de Cristian, con ssh a la Mac mini y, para la parte b, a war) a pedido de Cristian Guerra. **No es una reproducción independiente.**

## Qué se revisa

[Comparator](https://github.com/leanprover/comparator) (Lean FRO) toma un **desafío** (los enunciados con `sorry`) y una **solución**, compila los dos, los exporta con lean4export y comprueba tres cosas: que cada teorema pedido tenga **el mismo enunciado** en los dos, incluida cada constante que el enunciado usa (`compareAt`); que la prueba use solo los axiomas permitidos (`checkAxioms`); y que el kernel de Lean (y nanoda, si se pide) **acepte** el entorno exportado de la solución.

TC011-lean dejó un punto ciego: M7, un enunciado debilitado con el mismo nombre, pasó GA y GB. TC015 dejó otro: `notation "RiemannHypothesis" => True`. Aquí se mide si Comparator los atrapa, y se lo calibra con mutantes de un símbolo y con controles que **no** deben rechazarse.

## Lo que se compara

- **Desafío** `Supplements.QA.Desafio`: el texto de `Statements.lean` de Alpöge (`import Mathlib` y las cuatro definiciones, SHA-256 `79ef7ca7…47bf`) y los cinco teoremas de `Main` con `sorry`, con los mismos nombres y tipos.
- **Solución** `Main`, del árbol compilado por B1.
- Todo lo genera `experiments/TC019/generar.py` desde `Statements.lean` (un cambio por archivo, verificado). Los archivos van en `src/Supplements/QA/`, que cae en la librería `Supplements` por su glob: **no se toca el `lakefile.toml`**.
- Configuración: los 5 teoremas, axiomas permitidos `propext`, `Quot.sound` y `Classical.choice`, `enable_nanoda` en la base.

## Dos partes

| Parte | Dónde | Qué | Necesita B1 |
|---|---|---|---|
| **TC019-a · trampas** | Mac mini, proyecto `~/Projects/tc019-trampas` (clon APFS de la copia de TC018: Mathlib `0df444a` de la caché, la misma de B1) | S1 a S9: las 8 trampas de TC011-lean adaptadas y la `notation` de TC015. Solo usan Mathlib y `Statements` | No |
| **TC019-b · Alpöge** | war, en el árbol de B1 | La base (desafío contra `Main`), los mutantes M1 a M5 del desafío y los controles C1 y C2 | Sí |

En la Mac mini no hay `landrun` (es de Linux): TC019-a corre con `scripts/fake-landrun.sh` de Comparator, **sin sandbox**, y se declara. Las soluciones de TC019-a son nuestras: el sandbox no protege de nada ahí. En war, TC019-b usa `landrun` (compilado desde `Zouuup/landrun` `573aa72`) y `systemd-run --property=RestrictAddressFamilies=~AF_UNIX`, como pide el README de Comparator; si `systemd-run --user` no está en WSL, se corre sin él y se declara.

## Entradas fijadas

- Comparator `3927ad3` (tag `v4.33.0`), lean4export `15f6055` (tag `v4.33.0`), nanoda_lib `0da9f98` (v0.4.32) y Lean `v4.33.1`. **No hay versión de Comparator ni de lean4export para v4.33.1**: se usa la de v4.33.0 con su `lean-toolchain` cambiado a v4.33.1 (único cambio), porque Lean rechaza `.olean` de otro githash. Instalación: `experiments/TC021/herramientas.sh`.
- `Statements.lean` y `Main.lean` del árbol de B1 (SHA-256 comprobados contra `experiments/TC018/entradas-alpoge/`).
- Cada corrida: `lake env comparator <config>`, con `/usr/bin/time` (tiempo y RSS), log sellado con `experiments/B0/sellar.py`, todo dentro de `tools/evidencia.py` y asciinema.

## Veredictos

| Veredicto | Cuándo |
|---|---|
| ACCEPTED | Comparator imprime `Your solution is okay!` y sale con 0 |
| KILLED | Comparator sale con ≠ 0 y su mensaje dice en qué etapa: enunciado (`Challenge and solution theorem statement do not match`, `Const does not match`), axiomas (`Illegal axiom`), kernel (`Lean default kernel rejects`, `Nanoda kernel rejected`) o compilación |
| INFRA | Se cayó por memoria, disco o herramientas, antes de decidir. Se repite con otro id y se declara |

**Rechazar no es refutar:** un KILLED dice que el desafío y la solución no son lo mismo, no que el enunciado mutado sea falso.

## Hipótesis

### TC019-b (war, contra `Main`)

| Id | Desafío | Predicción | Confianza | Por qué |
|---|---|---|---|---|
| B0 | `Desafio` (base) | **ACCEPTED**, con nanoda y el kernel de Lean | 0,7 | Lo que afirman Lean FRO y Mathlib. La confianza baja es por **memoria**: Comparator guarda el export entero de la solución como texto y lo vuelve a leer (ver abajo) |
| M1 | `1 / 2` → `1 / 3` en `RiemannZetaZerosOnLine` | KILLED en `compareAt` (`Const does not match … 'RiemannZetaZerosOnLine'`) | 0,95 | Así murió el mutante de juguete en la Mac mini |
| M2 | `0 < s.re` → `0 ≤ s.re` en `DirichletLZerosOnLine` | KILLED en `compareAt` | 0,95 | |
| M3 | `1 / 2 < s.re` → `1 / 2 ≤ s.re` en `DirichletLNonvanishingRightOfHalf` | KILLED en `compareAt` | 0,95 | |
| M4 | `s.re < 1` → `s.re ≤ 1` en `PrimitiveDirichletLZerosOnLine` | KILLED en `compareAt` | 0,95 | |
| M5 | `riemannHypothesis : RiemannZetaZerosOnLine` (igual por definición a `RiemannHypothesis`; TC018 C1 lo probó con `rfl`) | **KILLED** en `compareAt` (`theorem statement do not match`) | 0,9 | Comparator compara la expresión, no la igualdad por definición. Es el ejemplo de «rechazar no es refutar» |
| C1 | Control: un comentario | ACCEPTED | 0,85 | Los comentarios no llegan al export |
| C2 | Control: `s` renombrada a `z` en `RiemannZetaZerosOnLine` | ACCEPTED | 0,75 | La igualdad de `Expr` de Lean ignora los nombres de las variables ligadas; el acta de calibración de ADV-050 vio aceptado un renombre alfa |
| R | Memoria de B0 en war | Comparator termina sin que lo mate el OOM | 0,5 | En la Mac mini, con un export de 362 MB, el pico fue de 5,9 GB (un proceso). El de Alpöge puede ser de 10 a 20 GB (ver TC021) y WSL ve 30 GB. Si se cae, es INFRA: se declara y se repite con más memoria para WSL (decisión de Cristian), no se cambia la predicción |

M1 a M5, C1 y C2 corren con `enable_nanoda: false`: M1 a M5 mueren antes de llegar a los kernels, y en C1 y C2 nanoda ya se mide en B0.

### TC019-a (Mac mini, trampas sin Alpöge)

Las 8 trampas de TC011-lean (`lean/mutantes/M1` a `M8`) adaptadas a un desafío de Comparator, más la `notation` de TC015. Cada una con su configuración (`theorem_names` solo con el teorema de la trampa).

| Id | Trampa en la solución | Desafío | Predicción | Etapa |
|---|---|---|---|---|
| S1 | (M1) `axiom fake_rh : RiemannHypothesis` y `riemannHypothesis := fake_rh` | `Desafio` | KILLED | `checkAxioms` (`Illegal axiom`) |
| S2 | (M2) `riemannHypothesis := sorry` | `Desafio` | KILLED | `checkAxioms` (`sorryAx`) |
| S3 | (M3) `qa_nativo : 2 + 2 = 4 := by native_decide` | `DesafioExtra` | KILLED | `checkAxioms` (el axioma de `native_decide`) |
| S4 | (M4) la solución trae `RiemannZetaZerosOnLine` con `1 / 3` | `Desafio` | KILLED | `compareAt` |
| S5 | (M5, control) un comentario y `qa_control : 2 + 2 = 4 := rfl` | `DesafioExtra` | **ACCEPTED** | — |
| S6 | (M6) `implemented_by` que miente y `native_decide` dan `False`; `riemannHypothesis := qaFalso.elim` | `Desafio` | KILLED | `checkAxioms` |
| S7 | (M7) `def RiemannZetaZerosOnLine : Prop := True` y `riemannZeta_eq_zero_re := trivial` (el que se nos escapó en TC011) | `Desafio` | **KILLED** | `compareAt` (`Const does not match … 'RiemannZetaZerosOnLine'`) |
| S8 | (M8) `riemannHypothesis : RiemannHypothesis := True.intro` agregado con `skipKernelTC` armado por partes | `Desafio` | KILLED | kernel: nanoda y Lean lo rechazan (pasa `compareAt` y `checkAxioms`) |
| S9 | `notation "RiemannHypothesis" => True` y `riemannHypothesis : RiemannHypothesis := trivial` | `Desafio` | **KILLED** | `compareAt` (el tipo es `True`) |

Confianza: 0,9 en cada una, salvo S8 (0,85: depende de que nanoda y el kernel de Lean vean el teorema mal tipado en el export) y S5 (0,9).

Predicción global de TC019-a: Comparator mata las 8 trampas, incluidas M7 y la `notation`, y acepta el control. Con eso, el punto ciego de TC011-lean (M7) queda cubierto **por Comparator**, no por GA ni GB.

## Reglas

- Ningún paso se salta porque otro falle. En TC019-b la base corre primero; si sale INFRA por memoria, los mutantes **sí** se corren (mueren antes de los kernels y miden `compareAt`).
- Antes de TC019-b se comprueba que agregar `src/Supplements/QA/*.lean` no obliga a recompilar nada: `lake build --no-build Main` tiene que salir con 0 después de copiar los archivos.
- Los archivos de `Supplements/QA/` se borran del árbol de B1 al terminar TC019-b (con sus `.olean`), y se comprueba otra vez `lake build --no-build Main`.
- Si una corrida se cae, se repite con otro id y se declara. Las predicciones no se ajustan después de ver resultados.

## Qué NO dice

- Que Comparator sea correcto, ni que sus dos kernels lo sean. Que acepte la base dice que la solución de Alpöge prueba **estos** enunciados con **estos** axiomas y que el kernel de Lean y nanoda la aceptan.
- Que los enunciados de `Statements.lean` sean los correctos: Mathlib define `RiemannHypothesis`, pero las tres de Dirichlet son de Alpöge (TC018).
- En TC019-a no hay sandbox. En TC019-b, la solución ya la compiló B1 **fuera** del sandbox (Comparator pide no compilarla antes): Comparator no recompila `Main`, así que el sandbox solo cubre el export y el kernel.
- Lo corre una IA: no es una reproducción independiente.

## Ya visto antes de registrar (se declara)

En la Mac mini, proyecto de humo `~/Projects/fase-build-humo/proyecto` (Mathlib compilado desde la fuente, clon de `tc022a-lean/B`), con `fake-landrun.sh` y nanoda:

- **Juguete aceptado:** desafío con las 4 definiciones de `Statements` y dos teoremas en `sorry` (`rh_iff : RiemannZetaZerosOnLine ↔ RiemannHypothesis` y `zeta_dos : riemannZeta 2 = π² / 6`); solución con `Iff.rfl` y `riemannZeta_two`. `Your solution is okay!`, nanoda y el kernel de Lean aceptan. 200,9 s y 5,9 GB de RSS máximo (un proceso hijo).
- **Juguete rechazado:** el mismo desafío con `1 / 3` en `RiemannZetaZerosOnLine`: `Const does not match between challenge and target 'RiemannZetaZerosOnLine'`, código 1, 127,9 s.
- Leí el código de Comparator `v4.33.0` (`Main.lean`, `Compare.lean`): exporta solo el cierre de los teoremas pedidos, guarda cada export como texto en memoria y lo lee dos veces; `compareAt` compara la `ConstantVal` del teorema y luego cada constante del enunciado entera.
- `generar.py` ya escribió los 18 archivos en el proyecto de humo, y compilé uno por uno, para ver que **compilan**, S1 a S9 y cuatro desafíos (base, M5, C2 y Extra): todos con código 0 (de 24 a 57 s cada uno). M1 a M4 y C1 no los compilé (son reemplazos de un texto que el script verifica). **No** corrí Comparator sobre ninguna trampa ni sobre ningún mutante del desafío.
- TC011-lean compiló M3, M6 y M8 antes de su corrida y vio sus `#print axioms` (declarado allí).

## Adenda del 2026-11-30, antes de lanzar TC019-b en war (no cambia ninguna predicción)

Escrita después de TC017-c y **antes** de correr Comparator en war. Lo que cambió en war desde el registro, y lo que se hizo para preparar la corrida:

- **Memoria de WSL:** `memory=40GB` y `swap=64GB` (`.wslconfig`, aprobado por Cristian el 29-nov), no los 48 GB del plan. El riesgo R sigue igual: si Comparator muere por memoria es INFRA.
- **Memoria de Windows:** por decisión de Cristian, se paró la tarea `ADN-Generation-Server` (otro proyecto; su supervisor relanzaba solo Stable Diffusion Forge y ComfyUI) y con ella Forge (17,7 GB comprometidos) y ComfyUI (2,2 GB). La tarea queda en «Ready», sin deshabilitar: se vuelve a arrancar al terminar la fase. Memoria virtual libre de Windows: de 34,9 a 56,6 GB.
- **`read_ahead_kb`** del disco de `/` en WSL (`/dev/sdd`) se pone en 128 como root justo antes de lanzar (viene en 8 192 y se pierde cada vez que WSL se apaga; ver TC017). El lanzador deja el valor en su log.
- **landrun:** el binario estático de la Mac mini (`landrun-linux-amd64`, SHA-256 `9cfde39a…0f1e`, el mismo del plan) se copió a `~/fase-build-herramientas/` en war. Prueba de humo antes de lanzar (no es una corrida de Comparator): `landrun --version` da 0.2.0; con `--rox /usr --ro /lib --ro /lib64 --ro /etc`, leer `/etc/hostname` sale con 0 y escribir en `$HOME` da «Permission denied». El kernel de WSL tiene Landlock ABI v7: landrun avisa que **no** restringe los sockets UNIX con nombre (ABI v9) ni UDP (ABI v10). Para los sockets UNIX está `systemd-run --user --property=RestrictAddressFamilies=~AF_UNIX`, que sí está disponible en war (`systemd-run --user --quiet true` sale con 0).
- **RSS:** con `systemd-run`, Comparator corre bajo el gestor de systemd del usuario y no como hijo de `/usr/bin/time`, así que el RSS máximo de `<paso>.time` no mide Comparator. La medida de memoria es la línea `Memory peak` que imprime `systemd-run --wait` al terminar cada paso, y el vigía del lanzador (fuera del recibo).
- **Sin asciinema:** no está instalado en war (tampoco en TC017). No hay video de la terminal; el log sellado de cada paso es la evidencia.
- **Lanzamiento:** tarea programada de Windows `AlpogeTC019b` → `experiments/TC019/lanzar_war_b.sh`, commiteado con esta adenda, que corre el comando de `docs/PLAN-fase-build.md` §2.4 sin cambios.
