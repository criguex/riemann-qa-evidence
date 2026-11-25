# Brief · Fase con build: escenarios negativos sobre la prueba de Alpöge

Para la sesión que tenga la máquina grande (la nube «obsidian» o war, cuando tenga disco). Escrito el 2026-11-25 por Claude Code en el Mac de Cristian, a pedido de Cristian Guerra. Rama: `alpoge-negativos`.

## Lo que ya está hecho (sin build, en el Mac)

| Caso | Resultado | Dónde |
|---|---|---|
| TC013 · Integridad y guardianes del espejo tamnd | Línea base PASS. `verify-source.sh` de tamnd **no ve** que cambie `1/2` por `1/3` en `Statements.lean` (no hashea su `lean/` local). Su CI no ve un manifiesto reescrito ni un archivo intruso | `experiments/TC013`, `evidence/TC013` |
| TC014 · Cifras y cierre de imports | 175 187 archivos, 17 374 215 líneas y 1 061 425 declaraciones (textual). **Los 175 187 módulos están en el cierre de `Main`** (mi predicción de módulos muertos falló). `CutCptCopy` está en el camino | `experiments/TC014` |
| TC015 · Escáneres de texto contra trampas | (ver RESULTADOS cuando termine) | `experiments/TC015` |
| TC016 · Kernel v4.33.1 | Tiene los parches de solidez de 2026 (árbol `636837af`, igual a v4.34.x). Riesgo: v4.33.1 todavía permite la reducción nativa (#14953 la quitó en v4.35) | `experiments/TC016` |

El contexto completo (enunciados, toolchain, superficie de ataque) está en `docs/CONTEXTO-ALPOGE.md`.

## Objetivo de esta fase

Romper la **cadena de verificación** de la prueba con escenarios negativos que **deben fallar**. Si alguno pasa, es un hallazgo real. No se trata de leer las matemáticas, sino de probar a los que prueban.

| Caso | Escenario negativo | Predicción | Herramienta que ya existe |
|---|---|---|---|
| TC017 · Axiomas | `#print axioms` de los 5 teoremas de `Main` y `collectAxioms` sobre **todo** el entorno, incluidas las declaraciones que crea `CutCptCopy` con `addDecl` | Solo `propext`, `Classical.choice` y `Quot.sound`. Si aparece `ofReduceBool`, `sorryAx` u otro, es un hallazgo | `riemann-qa-evidence/experiments/TC011-lean/guardian.py` (GA). Cambiar `tiposRH` y el toolchain. Ojo: su marca `GUARDIAN_RHTIPO` **va a saltar** con `riemannHypothesis` y aquí eso es lo esperado |
| TC018 · Mutantes del enunciado (solo necesita Mathlib) | M1: `1/2 → 1/3` en `RiemannZetaZerosOnLine` (KILLED). M2: quitar «no trivial» (KILLED: ya se probó falso en TC-001). M3: quitar `(χ ≠ 1 ∨ s ≠ 1)` (¿EQUIVALENT por el valor basura de `LFunction 1 1`?). M4: `0 < s.re` → `0 ≤ s.re` (¿KILLED si hay cero trivial en s = 0 para χ par?). Control: `RiemannZetaZerosOnLine = RiemannHypothesis := rfl` | Las de arriba | `experiments/TC001`, `lean/mutantes/M4_un_tercio.lean` y `M7_enunciado_debil.lean`. La guarda `#guard_independent` de `scientific-qa-evidence/experiments/mathlib-controls/lean/QAControls/Guard.lean` es **obligatoria**: un puente que importe `Main` sale trivial. Debe exigir que no dependa de `rhOfAll`, `allChi`, `claimAll` ni `critAll` |
| TC019 · Comparator | Desafío: `Statements.lean` con los 5 teoremas en `sorry`. Solución: `Main`. Mutantes de un símbolo (KILLED) y un control de comentario (aceptado). Además, nuestras 8 trampas de TC011-lean, incluida M7 (enunciado debilitado con el mismo nombre, que se nos escapó) y `notation "RiemannHypothesis" => True` | Comparator atrapa M7 y la notation | `scientific-qa-evidence/evidence/formal/cd-validation/` y `adv-050-auditoria/evidence/report_v4/ACTA_CALIBRACION_COMPARATOR.md` |
| TC020 · Trampas sembradas en el fondo | En una copia: `axiom trampa : False` en un archivo del fondo del cierre; `@[instance] axiom` (el que se le escapó a los escáneres de texto en TC015); un `run_cmd` reemplazado que arma `skipKernelTC` por partes | GA y `leanchecker --fresh` gritan en las 3 (KILLED). Si alguna compila y pasa, es un punto ciego del build | `guardian.py` (GA y GB) |
| TC021 · Kernel independiente | Export con lean4export y replay en nanoda y lean4lean. Antes, control `mutate_export.py`: el kernel debe rechazar un export mutado | Acepta la base y rechaza el mutado | `scientific-qa-evidence/evidence/codex-2026-10-20/formal-controls/kernel_validation/`. **Falta compilar estas herramientas para v4.33.1** (solo hay rc2, 4.34.0 y 4.35.0) |
| TC022 · Caché envenenado | Build con la caché oficial de Mathlib frente a `--no-cache`; fechas de `.olean` frente al inicio del build; revisar `.lake/packages` | Mismos hashes de los oleans del proyecto en el mismo equipo | `scientific-qa-evidence` `cd-validation` §B3–B4 y `experiments/blind-faults/v2/protocol_lib_v2.py` |
| TC023 · ¿Es la zeta de verdad? (solo Mathlib) | Fronteras de `LFunction`: módulo 1 = ζ, y L(χ, 1) ≠ 0 para χ ≠ 1. Valores de `riemannZeta` contra el oráculo FLINT y Odlyzko | Coinciden | `lean/RH/Defs/Fronteras.lean` (TC002), `experiments/TC003B/oraculo.py` |

## Antes de correr

1. **Medir primero, sin estimar de memoria.** Hacer un piloto que compile `Statements.lean` con Mathlib `0df444a` y caché. Después correr el build completo durante 30 minutos y medir el ritmo: módulos por minuto, GB de `.lake` y RAM máxima. Con eso se estima el total y se le pregunta a Cristian antes de seguir.
2. Red: `alpo.ge`, `cache.mathlib.org` y GitHub. El servidor de Odlyzko usa una raíz emSign; se verifica con `certifi`, sin desactivar TLS.
3. Registro previo commiteado antes de cada corrida, con recibos de `tools/evidencia.py`. Un resultado no se edita: las correcciones van en `FINDINGS.md` o en un registro nuevo.

## Lecciones que hay que aplicar (de FINDINGS y del inventario)

- Exit 0 no es «demostrado»: `sorry` compiló con 0, y M6 y M8 dieron teoremas de tipo `False` con 0.
- `#print axioms` lee la lista guardada en el `.olean`, y con caché no se recalcula. Para TC017, el proyecto se compila desde la fuente.
- `leanchecker` sin `--fresh` dio SIGSEGV en modo de varios módulos.
- Rechazar no es refutar. Comparator compara estructura y rechaza hasta lo que es igual por definición.
- Herramientas «independientes» que comparten código no son independientes. Hay que verificar qué son con-leche y con-ron antes de contarlos como tres kernels.
- Nunca escribir hashes ni constantes de memoria.
- Todo lo corre una IA: declarar que no es una reproducción independiente.

## Infraestructura (medida el 2026-11-25)

| Máquina | CPU y RAM | Disco | Sirve para |
|---|---|---|---|
| war (RTX 5070) | 12 hilos y 61,7 GB de RAM (43 libres) | **C: con 1 GB libre de 930.** WSL Ubuntu 24.04 falla con error de E/S, seguramente por el disco lleno | La mejor CPU y RAM para el build, **cuando se libere disco**. La GPU no ayuda: Lean usa solo CPU |
| guerra (RTX 4060) | 16 hilos y 15,7 GB de RAM (4 libres) | 18 GB libres | Poco disco y poca RAM para 17 M de líneas. Sirve para pruebas chicas (TC018 y TC023 solo con Mathlib) si se libera algo |
| Mac mini (M2 Pro) | 10 núcleos y 16 GB, swap en 0 | 47 GB libres | TC018 y TC023 (solo Mathlib, ~7 GB de caché) y `verificar.py`. Para el build completo, no |
| MacBook (M1 Pro) | 8 núcleos y 16 GB | 13 GB libres (97 %) | Nada pesado. Aquí se hicieron TC013 a TC016 |
| Nube «obsidian» | Sin medir | Ya tiene Lean y la caché de Mathlib v4.36 (7,4 GB) | Lo primero que se intenta, con el piloto del punto 1 |
