# Revisión de la nota de Alpöge (`remark.pdf`): qué afirma y qué podemos comprobar

> **Quién la hizo:** una IA (Claude Code, Opus 5.5), a pedido de Cristian Guerra, el 2026-11-25, y puesta al día el 2026-12-03 con con-leche (TC021-c2 y TC021-c3). **No es una revisión por pares ni una reproducción independiente.** No juzga las matemáticas de la nota: solo separa lo que ya medimos, lo que falta medir y lo que no está a nuestro alcance.

- **Original:** https://alpo.ge/remark.pdf, SHA-256 `3fc97784b71ddd44ff8aa0a177e99622a1c61b13cfa843a0989ee4a7a0cfeb8d`, 245 114 bytes, 4 páginas. El hash del archivo bajado coincide con el de [`docs/CONTEXTO-ALPOGE.md`](../CONTEXTO-ALPOGE.md).
- **Traducción no oficial:** [`remark.es.md`](remark.es.md). La licencia está explicada ahí: **la nota no trae licencia ni aviso de derechos**.
- **Versión en Gherkin:** [`features/alpoge/09-lo-que-afirma-alpoge.feature`](../../features/alpoge/09-lo-que-afirma-alpoge.feature).

## En una frase

La nota hace **25 afirmaciones**. Medimos 8, y las 8 coinciden con lo que dice la nota. Ninguna choca con lo medido en el repo. No queda ninguna pendiente. Las otras 17 no las podemos comprobar nosotros: son matemáticas de fondo, opiniones o cosas del proceso con Claude. (Hasta el 30-nov eran 4 medidas y 4 pendientes: A7 y A12 se midieron con B1-b y TC017, y el 3-dic A4 y A5 con con-leche, TC021-c2 y TC021-c3.) «Medida» en A4 y A5 quiere decir que la prueba escrita en Lean pasa dos revisores y demuestra los enunciados de `Statements.lean`; que la matemática sea correcta lo tienen que revisar personas.

| Estado | Cuántas | Cuáles |
|---|---|---|
| **Medida** (y coincide) | 8 | A2, A3, A4, A5, A7, A11, A12, A15 |
| **Contradicha** | 0 | ninguna |
| **Pendiente** | 0 | ninguna (A4 y A5 se midieron el 3-dic) |
| **No comprobable por nosotros** | 17 | A1, A6, A8, A9, A10, A13, A14, A16 a A25 |

## Cómo se leyó

- **Qué cuenta como afirmación:** todo lo que la nota da por cierto o espera, sea un hecho, un resultado, algo del proceso, una expectativa o una opinión. Se numeran en el orden en que aparecen.
- **Qué no se numera:** los agradecimientos (la lista de nombres de la sección 1), las frases de sentimiento («quiero que estén orgullosos», «no podría vivir si esperaba más») y la anécdota de la nota 5 sobre Sussman, Bałaban y Borger. No afirman nada que se pueda revisar.
- **La cronología** de la sección 2 tiene 20 pasos. Cuentan como una sola afirmación (A23), con 20 partes (A23.1 a A23.20).
- **Estados:**
  - **Medida:** hay una cifra en un archivo del repo, y se dice cuál.
  - **Contradicha:** lo medido dice otra cosa.
  - **Pendiente:** se puede medir, pero falta el build completo (B1) o un caso que depende de él. Los casos están en [`docs/BRIEF-fase-build-alpoge.md`](../BRIEF-fase-build-alpoge.md).
  - **No comprobable por nosotros:** no hay forma de medirlo con lo que tenemos. Eso **no** quiere decir que sea falso.
- **Regla:** toda cifra sale de la nota o de un archivo del repo, con su ruta. Lo que no se verificó dice «sin confirmar».

## Las afirmaciones, una por una

### A1 · La hipótesis de Riemann pide control óptimo sobre los primos y ha guiado a los matemáticos durante 150 años

- **Dónde:** página 1, párrafo 1.
- **¿Comprobable?** Es contexto histórico y matemático. Ningún caso del repo lo mide, y la fecha del artículo de Riemann no está en el repo, así que los «150 años» quedan **sin confirmar**.
- **Estado:** **no comprobable por nosotros.**

### A2 · La prueba está en los 14 archivos de la nota 1

- **Qué dice:** la nota 1 enlaza `https://alpo.ge/lean.tar.gz.part01` a `part14`.
- **¿Comprobable?** Sí: bajando las partes, uniéndolas y calculando su hash.
- **Evidencia:**
  - TC013 bajó las **14 partes** de alpo.ge; sus hashes están en `evidence/TC013/TC013.json` (`entradas.partes`).
  - Unidas dan `lean.tar.gz` de **239 275 554 bytes** y SHA-256 `9631b4f0…49c7fc` ([`docs/CONTEXTO-ALPOGE.md`](../CONTEXTO-ALPOGE.md), §1, medido; igual en `experiments/TC013/tamnd/SOURCE.md`).
  - El árbol extraído tiene **175 190 archivos** y coincide archivo por archivo con el manifiesto del espejo tamnd: 0 modificados, 0 faltantes, 0 agregados (`evidence/TC013/TC013.json`, `referencia`; [TC013](../../experiments/TC013/RESULTADOS.md), H1).
- **Estado:** **medida.** Coincide.

### A3 · Lo que se prueba es la hipótesis de Riemann

- **Qué dice:** «una prueba de la hipótesis de Riemann».
- **¿Comprobable?** El **enunciado** sí: se lee qué teorema declara `Main.lean` y se revisa que su tipo sea la hipótesis de Riemann sobre la zeta de verdad. La prueba de ese enunciado es A4.
- **Evidencia:**
  - `Main.lean` declara `theorem riemannHypothesis : RiemannHypothesis := rhOfAll`, sin premisas (`experiments/TC018/entradas-alpoge/Main.lean`; su SHA-256 coincide con el manifiesto de tamnd, TC018 C0).
  - `RiemannHypothesis` es la definición de Mathlib, no una del autor ([`docs/CONTEXTO-ALPOGE.md`](../CONTEXTO-ALPOGE.md), §2).
  - `RiemannZetaZerosOnLine = RiemannHypothesis := rfl` compila con el toolchain de Alpöge (TC018 C1, PASS, `evidence/TC018-b/TC018.json`).
  - Cambiar `1 / 2` por `1 / 3` (M1, KILLED condicional) o quitar «no trivial» (M2, KILLED) da enunciados que Lean refuta (TC018, mismo archivo).
  - El `riemannZeta` de Mathlib `0df444a` es la zeta clásica: la serie, el producto de Euler, la unicidad de la continuación y los valores conocidos, demostrados en Lean con solo los axiomas estándar (TC023, L1 a L7, `evidence/TC023/lean.tsv`). FLINT da los mismos números, y los primeros 100 ceros coinciden con la tabla de Odlyzko con una diferencia máxima de 4,99·10⁻¹⁰ (TC023 F3, `evidence/TC023/numeros.json`).
- **Estado:** **medida.** Coincide. Mide el enunciado, no la prueba.

### A4 · Es una prueba: el argumento es correcto

- **Qué dice:** «creo que […] he descubierto una prueba».
- **¿Comprobable?** La parte que se puede medir es que **Lean la acepte entera**, con solo los axiomas estándar y con un kernel que no sea el de Lean. Que las matemáticas sean correctas más allá de eso lo tienen que revisar personas.
- **Evidencia hasta hoy:**
  - B0 compiló **2 014 módulos** en 30 minutos con **0 líneas `error:`** en 35 263 (`experiments/B0/RESULTADOS.md`, `evidence/B0/resumen.json`). Faltan los demás de los **175 187** (TC014 H1).
  - El kernel v4.33.1 trae los parches de solidez conocidos, pero todavía tiene la reducción nativa dentro del kernel (TC016).
- **Lo que falta:** B1 (el build completo, en curso, `prereg/B1-build-completo-alpoge-war.md`), TC017 (axiomas), TC021 (kernel independiente), TC022 (caché envenenada) y TC019 (Comparator).
- **Estado:** **pendiente de B1, TC017, TC019, TC021 y TC022.**
- **Nota del 2026-12-03 (B1-b, TC017-c, TC020, TC021-c2 y TC021-c3, en war):**
  - **Lean la acepta entera:** B1-b compiló los 175 187 módulos con exit 0 y 0 líneas `error:` (`experiments/B1/RESULTADOS.md`).
  - **Solo los axiomas estándar:** `propext`, `Classical.choice` y `Quot.sound`, recalculados desde las pruebas en los 5 teoremas y en todo el proyecto (TC017-c; ver A7). TC020 sembró 3 trampas en el fondo del cierre y mostró que `#print axioms` del teorema final no las ve, pero `axiomas-entorno-c` y `leanchecker` juntos sí: 21 de 21 como se predijo (`experiments/TC020/RESULTADOS.md`).
  - **Otro revisor la acepta:** con-leche, escrito aparte del kernel de Lean y con su propio lector de `.olean`, revisó en un solo proceso los 5 teoremas de `Main` y todo lo que usan: **1 468 414 declaraciones aceptadas**, código 0, 35 min 46 s, 23,7 GiB de pico. En la misma corrida aceptó el control bueno y rechazó el mutante y la declaración que se saltó el kernel (TC021-c2, `experiments/TC021-c/RESULTADOS-c2.md`, `evidence/TC021-c2/`).
  - **Demuestra exactamente los enunciados:** con `--compare`, con-leche comprobó que cada uno de los 5 teoremas del desafío (los enunciados de `Statements.lean` con `sorry`) tiene en `Main` un teorema con el mismo nombre y **el mismo tipo**: «5 axioms justified by the solution Main (2660201 declarations accepted)», código 0. Con el mutante M1 (`1 / 2` → `1 / 3`) lo rechazó con código 1. 4 de 4 como se predijo (TC021-c3, `experiments/TC021-c/RESULTADOS-c3.md`, `evidence/TC021-c3/`).
  - **Lo que no se pudo:** Comparator (TC019-b2) y nanoda, lean4lean y el kernel de Lean sobre el export (TC021) siguen **sin veredicto**: el export de `Main` no cabe en la memoria de war. Eso es «no cupo», no «está mal».
  - **La caché:** se usó la caché oficial de Mathlib, como decidió Cristian. TC022a mostró que sus 8 691 `.olean` públicos son idénticos byte a byte a compilar Mathlib desde la fuente, y que 10 `.olean.private` difieren en lemas auxiliares (hallazgos 4 y 7). La caché envenenada a propósito (el resto de TC022) no se corrió.
  - **Contexto:** la comunidad de Lean ya había verificado la prueba entre el 20 y el 24-nov, con muchos más revisores y máquinas, y lo certificó en una [declaración conjunta](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) el 21-nov ([resumen](https://math.mit.edu/~drew/grh/)). Lo de arriba lo repite en una máquina modesta, desde nuestra build, y coincide.
  - **Estado desde el 3-dic: medida, y coincide.** Lo que no dice: que la matemática sea correcta. Un revisor que acepta dice que la prueba escrita en Lean pasa sus reglas, no que la idea sea buena; con-leche puede tener errores, y todo lo corrió una IA en la máquina de Cristian. Hace falta que otras personas lo repitan.

### A5 · El método resuelve la hipótesis de Riemann generalizada (GRH)

- **Qué dice:** «resuelve la llamada hipótesis de Riemann generalizada»; el paso 20 de la cronología es «GRH».
- **¿Comprobable?** Igual que A4, para los tres teoremas de Dirichlet de `Main.lean`.
- **Lo que ya se midió del enunciado:**
  - En Lean, «GRH» son **tres definiciones del autor** sobre funciones L de Dirichlet (`DirichletLNonvanishingRightOfHalf`, `DirichletLZerosOnLine` y `PrimitiveDirichletLZerosOnLine`, en `experiments/TC018/entradas-alpoge/Statements.lean`). Mathlib no tiene una definición de GRH que sirva de referencia ([`docs/CONTEXTO-ALPOGE.md`](../CONTEXTO-ALPOGE.md), §2).
  - TC018 (`evidence/TC018-b/TC018.json`): poner `0 ≤ s.re` en los ceros (M4) da un enunciado falso, que Lean refuta (KILLED); poner `1 / 2 ≤ s.re` en la no anulación (M5) también (KILLED condicional). Quitar `(χ ≠ 1 ∨ s ≠ 1)` (M3) da un enunciado equivalente en matemáticas; en Lean está demostrado para el módulo 1 y respaldado con números para módulos hasta 30, pero sin cerrar para N ≥ 2 (M3d, INDECIDIDO).
  - **Nota del 2026-11-25 (noche), TC018-m3** (`evidence/TC018-m3/TC018-m3.json`): Lean ya demuestra, con Mathlib `0df444a` y solo los tres axiomas estándar, que `LFunction (1 : DirichletCharacter ℂ N) 1 ≠ 0` para todo N y que M3 es equivalente al original (`m3_equivalente`). La cláusula `(χ ≠ 1 ∨ s ≠ 1)` sobra, demostrado en Lean. Ver [experiments/TC018-m3/RESULTADOS.md](../../experiments/TC018-m3/RESULTADOS.md).
  - No se probó el mutante `0 ≤ s.re` sobre `PrimitiveDirichletLZerosOnLine` (TC018, «Qué NO dice»).
- **Precisión, no contradicción:** la nota dice «GRH» sin más. Lo que está en Lean es GRH para funciones L de Dirichlet. Ninguno de los cinco teoremas de `Main.lean` habla de otras funciones L.
- **Estado:** **pendiente de B1, TC017, TC019, TC021 y TC022.**
- **Nota del 2026-12-03:** los tres teoremas de Dirichlet de `Main.lean` (`LFunction_ne_zero_of_half_lt_re`, `LFunction_eq_zero_re` y `LFunction_eq_zero_re_of_isPrimitive`) están entre los 5 que midió A4: compilan en B1-b, usan solo los tres axiomas estándar (TC017-c), con-leche los acepta (TC021-c2) y demuestran exactamente los enunciados de `Statements.lean` (TC021-c3). **Estado desde el 3-dic: medida, y coincide**, con dos precisiones: lo demostrado es GRH **para funciones L de Dirichlet**, en las definiciones del autor (no otras funciones L), y vale todo lo que A4 dice que no dice.

### A6 · Con más tiempo, espera también la hipótesis de Riemann extendida

- **¿Comprobable?** Es una expectativa sobre el futuro.
- **Lo que sí se ve:** ninguno de los cinco teoremas de `experiments/TC018/entradas-alpoge/Main.lean` es sobre otra función que ζ o las L de Dirichlet. Eso cuadra con que la extendida no está hecha.
- **Estado:** **no comprobable por nosotros.**

### A7 · Los argumentos están formalizados «sin suposiciones»

- **¿Comprobable?** Sí: con `#print axioms` sobre los cinco teoremas de `Main` y con `collectAxioms` sobre todo el entorno compilado, incluidas las declaraciones que `CutCptCopy` crea por metaprogramación.
- **Evidencia hasta hoy:**
  - Los cinco teoremas de `Main.lean` no tienen premisas: su tipo es directamente la proposición (`experiments/TC018/entradas-alpoge/Main.lean`).
  - La búsqueda de texto da **0** apariciones de `sorry`, `admit`, `axiom`, `native_decide`, `implemented_by`, `unsafe`, `opaque` y `skipKernelTC` en los dos escáneres (TC015 H1, PASS, `evidence/TC015/TC015.json`).
  - **Pero** esos escáneres dejan pasar **3 de 10** trampas sembradas (M4, M5 y M8 de TC015), y `CutCptCopy` crea declaraciones que no están en el texto (TC014 H5: está en el cierre de `Main`).
  - TC016: el kernel v4.33.1 todavía acepta la reducción nativa. Si la prueba la usara, aparecería el axioma `Lean.ofReduceBool`. El texto no lo menciona, pero eso solo lo confirma `#print axioms`.
- **Estado:** **pendiente de TC017** (sobre el build de B1), con TC020 para las trampas en el fondo y TC022 para la caché.
- **Nota del 2026-11-30 (TC017, en war sobre el build de B1-b):**
  - `#print axioms` de los cinco teoremas de `Main` da `[propext, Classical.choice, Quot.sound]` en las tres corridas (TC017, TC017-b y TC017-c).
  - Recalculados desde las pruebas, sin la lista que guarda cada `.olean` (TC017-c, `evidence/TC017-c/a2.json`): lo mismo en los cinco. En el entorno de `Main` (2 701 132 constantes) hay 15 axiomas, los mismos 15 de Lean que ya están en el entorno de `import Statements`; **ninguno es del proyecto**. Ninguna de las 1 905 921 constantes del proyecto depende de un axioma fuera de los tres, tampoco las 45 `…Cpt` de `CutMainCpt` (las 21 que crea `cpt_copy_thms` incluidas). `sorryAx`, `Lean.ofReduceBool` y `Lean.ofReduceNat` tienen 0 dependientes, y no hay ningún axioma `….native_decide.ax_…`.
  - Lo que se vio raro, explicado: el guardián de TC011, que vuelve a elaborar `CutMainCpt.lean` con `lake env lean`, da un error y `sorryAx` en 4 declaraciones de su copia, porque no aplica las opciones del lakefile de Alpöge; con ellas compila sin errores y solo con los tres axiomas (TC017-c, paso A3-b). Detalle en `experiments/TC017/RESULTADOS.md`.
  - **Estado desde el 30-nov: medida, y coincide.** Lo que no dice: que el kernel revisara bien la prueba (TC021), que una trampa en el fondo se viera (TC020) ni que demuestre exactamente el enunciado (TC019).

### A8 · Claude lo superó cerca de la meta; él guio hasta la situación análoga al modelo de juguete

- **¿Comprobable?** Es sobre el proceso entre el autor y Claude. No hay registro publicado.
- **Estado:** **no comprobable por nosotros.**

### A9 · La idea: un descendiente del argumento de Stepanov, con la multiplicidad imitada por una cadena de levantamientos theta de longitud √X, que sugirió Claude

- **¿Comprobable?** El contenido es matemática de fondo; quién lo sugirió es del proceso. Que el árbol de Lean tenga una cadena así se podría buscar, pero no lo hicimos: **sin confirmar.**
- **Estado:** **no comprobable por nosotros.**

### A10 · El argumento tiene muchísimas matemáticas, y se simplificará masivamente, probablemente de inmediato

- **¿Comprobable?** Es una opinión y una expectativa.
- **Estado:** **no comprobable por nosotros.**

### A11 · El argumento es increíblemente largo

- **¿Comprobable?** Sí, contando.
- **Evidencia:** **175 187** archivos `.lean`, **17 374 215** líneas y **1 061 425** declaraciones contadas sobre el texto (`evidence/TC014/TC014.json`, H1 y H2). Los 175 187 módulos están en el cierre de imports de `Main`: no sobra ninguno (H4).
- **Estado:** **medida.** Coincide. «Increíblemente» es un juicio; las cifras lo respaldan.

### A12 · La formalización está terminada

- **¿Comprobable?** Sí: compilando todo y mirando que no quede ningún hueco (`sorry` o axioma nuevo).
- **Evidencia hasta hoy:** B0 compiló 2 014 módulos sin errores (`experiments/B0/RESULTADOS.md`). El texto no tiene `sorry` (TC015 H1). Falta el resto del build y los axiomas.
- **Estado:** **pendiente de B1 y TC017.**
- **Nota del 2026-11-30:** B1-b compiló los 175 187 módulos con exit 0 y 0 líneas `error:` (`experiments/B1/RESULTADOS.md`), y TC017-c no encontró ningún hueco: ninguna constante del entorno de `Main` depende de `sorryAx` y el proyecto no declara ningún axioma (`experiments/TC017/RESULTADOS.md`). **Estado desde el 30-nov: medida, y coincide.** «Terminada» aquí quiere decir «sin huecos que Lean registre»; que las matemáticas sean correctas lo revisa el kernel (TC021), no esto.

### A13 · Es rutina producir un documento enorme e ilegible con suficiente detalle

- **¿Comprobable?** El documento no está publicado.
- **Estado:** **no comprobable por nosotros.**

### A14 · Las circunstancias del anuncio

- **Qué dice:** todo pasó tarde el domingo; le escribió a Dario; había una restricción que respetar; el liderazgo y los matemáticos que consultó opinan parecido; él es el único responsable de no esperar más; la visión cínica sobre el momento es falsa.
- **¿Comprobable?** Son hechos internos y opiniones. No hay registro público.
- **Lo que sí cuadra:** el 15-nov-2026 fue domingo (`python3 -c "import datetime; print(datetime.date(2026,11,15).strftime('%A'))"` da `Sunday`). Los pasos 8, 9, 10, 12, 14, 15, 17 y 18 de la cronología tienen esa fecha, y el paso 20 («GRH») es del 16-nov, lunes.
- **Estado:** **no comprobable por nosotros.**

### A15 · Decidió presentar solo Lean

- **¿Comprobable?** Sí, en lo que publicó: qué hay en alpo.ge y qué hay en el archivo.
- **Evidencia:**
  - En alpo.ge están las 14 partes y esta nota; no hay paper (`experiments/TC013/tamnd/SOURCE.md`; `prereg/TC013-alpoge-integridad-y-guardianes-del-espejo.md`).
  - El árbol tiene **175 190** archivos (`evidence/TC013/TC013.json`) y **175 187** son `.lean` (`evidence/TC014/TC014.json`). Quedan 3; entre las entradas de TC018 están `lakefile.toml`, `lean-toolchain` y `lake-manifest.json`, pero que esos sean exactamente los 3 queda **sin confirmar**.
- **Estado:** **medida.** Coincide. No podemos descartar que exista otro documento que no se publicó.

### A16 · El documento llegó a más de 250 000 páginas; Claude lo llamó el «libro» de GRH; su Teorema 1 empezaba con «si σ ≠ ½ entonces σ > ½ o σ < ½» (nota 2)

- **¿Comprobable?** El documento no está publicado.
- **Estado:** **no comprobable por nosotros.**

### A17 · Opiniones sobre resultados de OpenAI

- **Qué dice:** la conjetura de Ehrhart fue una elección de buen gusto; al ver el caso de igualdad entendió que Navier-Stokes iba a caer; el resultado del argumento de Siegel quedaba dominado por el truco del grupo triangular $(2, 3, 6)$, y lo reconoció como «Stepanov sin multiplicidad».
- **¿Comprobable?** Son opiniones y matemática de fondo fuera de este repo.
- **Estado:** **no comprobable por nosotros.**

### A18 · Tenía una prueba «solo de signo» de Weil y Deligne con $qN = M^k + R$ (sección 1 y nota 3)

- **¿Comprobable?** Es matemática de fondo. La nota 3 da un esbozo. Si esa prueba está formalizada en el árbol de Lean queda **sin confirmar**.
- **Estado:** **no comprobable por nosotros.**

### A19 · Al ver multiplicidad 2 en $O(2, n)$ con el determinante «nativamente automorfo», y más multiplicidad con más levantamientos theta, «íbamos a ganar»

- **¿Comprobable?** Es matemática de fondo y una apreciación del momento.
- **Estado:** **no comprobable por nosotros.**

### A20 · Él domina poco las formas automorfas en grupos de rango superior

- **¿Comprobable?** Es una autodescripción.
- **Estado:** **no comprobable por nosotros.**

### A21 · Puede haber metido elecciones subóptimas; espera argumentos cortos pronto; el truco de Behrend será innecesario (nota 7)

- **¿Comprobable?** Son expectativas.
- **Estado:** **no comprobable por nosotros.**

### A22 · La cronología la dio Claude tras una búsqueda exhaustiva, y es aproximada (notas 4 y 5)

- **Qué dice:** la cronología es «aproximada»; en las partes donde el experto es Claude, el autor parafrasea un resumen «slop» que «podría no tener ningún sentido»; la descripción está «comprimida con pérdida».
- **¿Comprobable?** No hay historial publicado (ni de git ni de las conversaciones).
- **Lo que sí se ve en la nota:** la lista no va en orden de fecha. Por ejemplo, el paso 4 («10/6/26+») va después del 3 («10/19/26+»), y el 6 (10/8/26) va después del 5 (10/20/26).
- **Estado:** **no comprobable por nosotros.**

### A23 · Los 20 pasos de la cronología

Todos son matemática de fondo con una fecha. Ninguno se puede medir con lo que tenemos. Si el árbol de Lean tiene un módulo para cada paso queda **sin confirmar**.

| Id | Fecha | Paso (resumido de la traducción) | Estado |
|---|---|---|---|
| A23.1 | 10/6/26 | Determinante de Stepanov | no comprobable |
| A23.2 | 10/9/26 | $D^p \equiv 0$ en una curva CM para $p$ inerte; divisibilidad de $D^a\theta(0)/\Omega^a$ | no comprobable |
| A23.3 | 10/19/26+ | $qN = M^k + R$ con la cuádrica «camino»; automorfía de $N$ | no comprobable |
| A23.4 | 10/6/26+ | $W(\mathbb{1}_S) \ge 0$ con un determinante; Stepanov con multiplicidad uno | no comprobable |
| A23.5 | 10/20/26 | Pasar a la suma de $\Lambda$; signo de Guinand-Weil; función de prueba de varianza | no comprobable |
| A23.6 | 10/8/26 | $`W(\mathbb{1}_{(0,1]} + (\sim X^\eta)\mathbb{1}_{(0,1/X]}) \ge 0`$ da $> 1 - \eta$ | no comprobable |
| A23.7 | 10/14/26 | Determinantes con periodos GGP | no comprobable |
| A23.8 | 11/15/26 | Levantamientos theta iterados; multiplicidad $m$, con $m$ del orden de $\sqrt{X}$ | no comprobable |
| A23.9 | 11/15/26 | Normas, nivel y divisibilidad vía Chowla-Selberg, Weyl y la masa de Siegel | no comprobable |
| A23.10 | 11/15/26 | Cota inferior de la divisibilidad del levantamiento iterado | no comprobable |
| A23.11 | 10/6/26 | Torre de Iwasawa por analogía con el casillero sobre $\mathbb{F}_{q^n}/\mathbb{F}_q$ | no comprobable |
| A23.12 | 11/15/26 | Balancín: periodo de Bessel independiente de los caracteres de Hecke (Rallis) | no comprobable |
| A23.13 | 10/6/26 | Desigualdad de pendientes de Bost | no comprobable |
| A23.14 | 11/15/26 | «Costo» de cada levantamiento: se pararía en 2/3 a priori | no comprobable |
| A23.15 | 11/15/26 | Estructura entera a través de los caracteres de Hecke | no comprobable |
| A23.16 | 10/14/26 | Fórmula de traza relativa; serie de Poincaré proyectada | no comprobable |
| A23.17 | 11/15/26 | Clases en $H^1$ que no se matan con torcimientos; debilitamiento de Vandiver | no comprobable |
| A23.18 | 11/15/26 | Covolúmenes, índice de las series theta, congruencias | no comprobable |
| A23.19 | 10/19/26 | Torre de Iwasawa con Behrend | no comprobable |
| A23.20 | 11/16/26 | GRH | no comprobable como fecha; el resultado es A5 |

- **Estado:** **no comprobable por nosotros.**

### A24 · «El Lean debería bastar para aclararlo todo» (nota 4)

- **¿Comprobable?** Que Lean **establezca** el resultado es A4 (medida el 3-dic). Que **aclare** el argumento a quien lo lee no se puede medir: 17 374 215 líneas (TC014) no son una explicación.
- **Estado:** **no comprobable por nosotros.**

### A25 · El debilitamiento de Vandiver sigue siendo fuerte: implicaría la anulación de varios grupos K de ℤ y quizá la ciclicidad «hasta 100 más o menos» (nota 6)

- **¿Comprobable?** Es matemática de fondo, y el autor la da con dudas («creo», «quizá»).
- **Estado:** **no comprobable por nosotros.**

## ¿Algo de la nota choca con lo medido?

**No.** Ninguna afirmación queda contradicha. Hay tres puntos para precisar:

1. **El alcance de «GRH».** La nota dice «la hipótesis de Riemann generalizada». En Lean son tres enunciados del autor sobre funciones L de Dirichlet, que Mathlib no tiene para comparar. Los mutantes de TC018 muestran que dos de sus cláusulas hacen trabajo y que `(χ ≠ 1 ∨ s ≠ 1)` sobra en matemáticas (A5); desde el 25-nov (noche, TC018-m3) eso está demostrado en Lean.
2. **«Sin suposiciones» ya está medido (30-nov) y coincide.** La búsqueda de texto daba 0 atajos, pero dejaba pasar 3 de 10 trampas, y `CutCptCopy` crea declaraciones que no están en el texto. TC017 recalculó los axiomas de todo el entorno compilado, también de esas declaraciones: solo los tres estándar (A7).
3. **La cronología no va en orden de fecha** y el autor avisa que es aproximada. Las fechas cuadran con el calendario: el domingo del anuncio interno es el 15-nov, y «GRH» el lunes 16 (A14 y A22).

## Las tres más importantes: qué se midió y qué falta

Hasta el 30-nov esta tabla se llamaba «Las tres más importantes que siguen sin comprobar». Desde el 3-dic las tres están medidas; queda lo que no cupo en war y lo que tienen que hacer personas.

| | Afirmación | Qué se midió | Qué falta |
|---|---|---|---|
| 1 | **A4 · Es una prueba:** Lean acepta los 175 187 módulos | B1-b (los 175 187, 0 errores, 29-nov) y con-leche como revisor aparte (1 468 414 declaraciones aceptadas, TC021-c2, 3-dic) | nanoda, lean4lean y Comparator, sin veredicto por memoria (TC021, TC019-b2); la caché envenenada de TC022; que otras personas lo repitan |
| 2 | **A7 · Sin suposiciones** | Solo `propext`, `Classical.choice` y `Quot.sound`, en los 5 teoremas y en todo el proyecto (TC017-c, 30-nov); TC020 mostró que una trampa en el fondo se vería con `axiomas-entorno-c` y `leanchecker` juntos (2-dic) | Nada de lo planeado |
| 3 | **A5 · GRH** | Los tres teoremas de Dirichlet: lo mismo que A4 y A7, y `Main` demuestra exactamente sus enunciados de `Statements.lean` (con-leche `--compare`, TC021-c3, 3-dic). El caso N ≥ 2 de M3 de TC018 se cerró en Lean (TC018-m3, 25-nov) | Lo mismo que A4. Y que «GRH» en la nota sea solo esto (pregunta 2 para el autor) |

## Preguntas abiertas para el autor

En inglés, por si Cristian quiere mandarlas. Ninguna supone que algo esté mal.

1. **License.** Neither `remark.pdf` nor https://alpo.ge/ states a license. Under what terms may the note and the Lean archive be mirrored, redistributed and translated? We published an unofficial Spanish translation with attribution, a link and the SHA-256 of the original, and will take it down if you prefer.
2. **Scope of "GRH".** In `Statements.lean`, GRH appears as three of your own definitions about Dirichlet L-functions (`DirichletLNonvanishingRightOfHalf`, `DirichletLZerosOnLine`, `PrimitiveDirichletLZerosOnLine`). Does "GRH" in the note mean exactly these, or something broader (Dedekind zeta functions, Hecke L-functions)?
3. **The clause `(χ ≠ 1 ∨ s ≠ 1)`.** Our mutation test found that dropping it gives a mathematically equivalent statement, because Mathlib's junk value `LFunction 1 1` is nonzero (proved in Lean for N = 1, checked numerically for N ≤ 30). Was it added to guard against that junk value?
   *Note added 2026-11-25 (TC018-m3):* this is now proved in Lean for every N, with Mathlib `0df444a` and only the standard axioms: `∀ (N : ℕ) [NeZero N], DirichletCharacter.LFunction (1 : DirichletCharacter ℂ N) 1 ≠ 0` (the junk value is (φ(N)/N)·[(γ − log 4π)/2 + log N + Σ_{p|N} log p/(p − 1)], negative for N = 1 and positive for N ≥ 2), and hence `M3.DirichletLNonvanishingRightOfHalf ↔ DirichletLNonvanishingRightOfHalf`. So the clause is harmless but not needed. The question stands: was it meant to guard against that junk value?
4. **"Without assumptions".** Did you run `#print axioms` on the five theorems of `Main.lean`, and on the declarations generated by `cpt_copy_thms` in `CutCptCopy.lean`? Could you publish that output?
5. **Build.** On what hardware, with what wall-clock time, and with or without the Mathlib cache (`lake exe cache get`) did the full build finish?
6. **Timeline.** Were the dates in Section 2 taken from version-control history or logs? Could you publish that history, or at least hashes of intermediate states?
7. **The 250,000+ page document.** Do you plan to publish it, or a hash of it, so that the "slop" summary can be traced back to it?
8. **Map of the Lean tree.** Which modules hold the key steps (the Stepanov determinant, the iterated theta lifts, the √X-length chain, the weakening of Vandiver)?
9. **Weil and Deligne.** Is the sign-only proof via `qN = M^k + R` formalized in the archive, and if so, where?
10. **Versions.** Is the 2026-11-20 PDF (SHA-256 `3fc97784…eb8d`) final? Will later versions be published with new hashes?

## Qué NO decimos

- **No decimos que la hipótesis de Riemann sea verdadera ni falsa,** ni que la prueba de Alpöge esté bien o mal. No revisamos sus matemáticas.
- «No comprobable por nosotros» **no** quiere decir «falso». Quiere decir que con lo que tenemos no se puede medir.
- «Medida» quiere decir que una cifra del repo coincide con lo que dice la nota. No quiere decir que la prueba sea correcta: A3 mide el enunciado, no la prueba.
- No juzgamos las opiniones del autor sobre OpenAI, Navier-Stokes, Vandiver ni el momento del anuncio.
- No sabemos nada de las conversaciones del autor con Claude ni con Anthropic más allá de lo que dice la nota.
- La traducción es **no oficial**, la hizo una IA y puede tener errores. Si hay diferencias, vale el original.
- Todo esto lo hizo una IA (Claude Code, Opus 5.5) a pedido de Cristian Guerra. **No es una revisión por pares ni una reproducción independiente.**
