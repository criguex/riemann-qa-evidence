// La auditoría de la prueba de Alpöge (hipótesis de Riemann) — figura 3D navegable, en español.
// Motor: ~/Projects/explain-in-3d (skill explicar-en-3d). Cómo reconstruir: LEEME.md de esta carpeta.
// Versión en inglés: datos-en.js (mismos datos, traducidos).
//
// Público: cualquier persona curiosa, desde los 10 años. El vocabulario es el de la página para niños
// del repo (site/prueba-gigante/index.html): el kernel es el profe que revisa paso a paso; un axioma es
// un «créeme»; sorry es un espacio en blanco; una trampa sembrada es una trampa que escondemos a
// propósito; la memoria es la mesa donde trabaja la computadora y el disco es el piso; war es la
// computadora grande donde corrió casi todo.
//
// FUENTES: cada cifra sale de un archivo de este repo (rama alpoge-negativos), citado en el campo
// `sources` de su etapa y, cuando hace falta, al lado del dato. Nada se inventa aquí:
//   docs/HALLAZGOS.md (hallazgos 1 a 14 y la tabla «Dónde vamos»), docs/TRASPASO.md,
//   docs/CONTEXTO-ALPOGE.md, experiments/{TC018,TC018-m3,TC023,B1,TC017,TC019,TC020,TC021}/RESULTADOS.md,
//   prereg/TC020-alpoge-trampas-en-el-fondo.md, README.es.md (licencia), docs/REPRODUCE.es.md (repo
//   privado), docs/PLAN-fase-build.md (IP de la Mac mini) y `gh pr view 2` (PR #2 abierto, 2-dic-2026).
//
// HONESTIDAD: lo que no es un resultado se marca con `caveat` (sale en la ficha de la etapa y tiñe el
// hilo del flujo completo) y con `mark: "⏸"` (el sello del flujo completo no pone ✓ donde no hubo
// veredicto). Lo ilustrativo (la escala de los cuadritos, la esfera del reloj, el número de cajas en
// la mesa) lo dice el texto de cada pieza. Todo lo hizo una IA (Claude Code) a pedido de Cristian
// Guerra: no es una revisión independiente.

import "./maquinas.js";

const F = {
  hallazgos: "docs/HALLAZGOS.md",
  traspaso: "docs/TRASPASO.md",
  contexto: "docs/CONTEXTO-ALPOGE.md",
  ninos: "site/prueba-gigante/index.html (vocabulario para niños)",
  tc018: "experiments/TC018/RESULTADOS.md",
  tc018m3: "experiments/TC018-m3/RESULTADOS.md",
  tc023: "experiments/TC023/RESULTADOS.md",
  b1: "experiments/B1/RESULTADOS.md",
  tc017: "experiments/TC017/RESULTADOS.md",
  tc019: "experiments/TC019/RESULTADOS.md",
  tc020: "experiments/TC020/RESULTADOS.md",
  tc020pre: "prereg/TC020-alpoge-trampas-en-el-fondo.md",
  tc021: "experiments/TC021/RESULTADOS.md",
  readme: "README.es.md (línea «Licencia»)",
  reproduce: "docs/REPRODUCE.es.md (el repositorio es privado)",
  plan: "docs/PLAN-fase-build.md (§1, comando ssh con la IP de la Mac mini)",
  pr: "gh pr view 2, consultado el 2-dic-2026: abierto (OPEN), sin fusionar, hacia main",
};

export default {
  lang: "es",
  title: "¿Cómo revisamos la prueba gigante?",
  subtitle: "La auditoría de la prueba de Alpöge (hipótesis de Riemann) · figura 3D",
  intro:
    "Levent Alpöge escribió en Lean una prueba gigante de la hipótesis de Riemann. Aquí no revisamos las matemáticas: revisamos a los programas que la revisan. " +
    "Siete estaciones, una por pregunta. La bandeja naranja es la prueba, que pasa de una revisión a la siguiente. Cada poste es un punto de control. " +
    "Dos estaciones tienen la respuesta en pausa (⏸): se intentaron y no cupieron en la memoria. Eso es «no cupo», no «está mal». La última sala es lo que falta. " +
    "Pasa el puntero por una estación para ver qué hace; haz clic para entrar.",
  numbers: [
    "<b>175 187</b> piezas de Lean y <b>17 374 215</b> líneas: nadie puede leerlas todas (docs/CONTEXTO-ALPOGE.md).",
    "<b>4</b> preguntas con respuesta (la pregunta es la de verdad, compila, solo 3 «créeme», las trampas hondas se ven con dos guardianes) y <b>2</b> en pausa porque no cupieron en la memoria (TC019-b, TC021).",
    "Hasta ahora <b>nada contradice</b> la nota del autor. Pero compilar no es demostrar, y todavía no sabemos si la prueba está bien ni si está mal (docs/HALLAZGOS.md).",
    "Palabras: el <b>kernel</b> es el profe que revisa cada paso · un <b>axioma</b> es un «créeme» · <b>sorry</b> es un espacio en blanco · una <b>trampa sembrada</b> la escondemos a propósito para probar al guardián · la <b>memoria</b> es la mesa donde trabaja la computadora; el disco es el piso.",
    "Lo hizo una IA (Claude Code) ayudando a Cristian Guerra: <b>no es una revisión independiente</b>.",
  ],
  sources: Object.values(F),
  ui: {
    overview: "Resumen", step: "Paso", of: "de",
    topView: "Vista superior (T)", isoView: "Isométrica (I)", guided: "Cámara guiada (G)",
    pause: "Pausa", play: "Reproducir",
    help: "Arrastra: gira · rueda: acerca/aleja · clic derecho: desplaza · clic en una pieza: acerca · ← →: pasos · Esc: volver",
    hoverStation: "clic para entrar", noGate: "sin punto de control", gateApprove: "pasa",
    leaves: "Sigue sin punto de control", leavesText: "Va directo a la siguiente estación.",
    lineHint: "pasa el puntero por una estación y haz clic para entrar",
    steps: "Pasos", sheet: "Ficha de la etapa", issues: "Qué puede fallar y qué NO dice",
    tests: "Qué se revisa aquí", sources: "Fuentes (archivos del repo)",
    skipped: "Esta etapa no ocurrió.", socket: "Historia",
    stageOf: "Pregunta", flow: "▶ Flujo completo (F)", stopFlow: "Detener flujo (F)", thread: "Hilo",
    approvedBy: "revisado por", passed: "pasa", done: "Hecho", noGateDone: "Sin punto de control",
    next: "Siguiente", end: "Fin del hilo",
    flowStart: "La prueba entra a la revisión. Los puntos de control que no tienen veredicto salen con ⏸ y en naranja: el hilo sigue para poder verlo hasta el final, pero eso no quiere decir que hayan pasado.",
    flowEnd: "La prueba llegó al final del camino de revisión. Faltan las dos revisiones en pausa y la decisión de publicar.",
    speed: "Velocidad", numbers: "La revisión en números",
  },
  stages: [
    // ───────────────────────────── 1. El enunciado ─────────────────────────────
    {
      key: "enunciado", name: "¿Es la pregunta de verdad?",
      summary: "Antes de revisar la respuesta, miramos la pregunta: que la frase que Alpöge promete demostrar sea la regla de Riemann de la biblioteca Mathlib, y no una escrita a su manera.",
      approved: "La frase de Alpöge es la regla de Mathlib (C1). Cambiarla un poquito se nota: 14 de 14 como se predijo (TC018-b). Y la zeta de Mathlib es la de verdad: 16 de 16 (TC023).",
      gate: { id: "enunciado", approver: "Lean (TC018 y TC023)", title: "enunciado · Lean", knob: "round", reviews: "La frase del teorema es exactamente la regla de Mathlib, y cada cambio pequeño a la frase se nota." },
      facts: [
        { label: "Dónde", value: "Mac mini de Cristian, Lean 4.33.1 y Mathlib 0df444a, los de Alpöge (TC018, TC023)" },
        { label: "Frases cambiadas (mutantes)", value: "5: 4 atrapadas (2 de ellas con el signo que da FLINT) y 1 que da lo mismo (TC018)" },
        { label: "TC018-b", value: "14 de 14 filas como se predijo" },
        { label: "TC023", value: "16 de 16 como se predijo; el mutante MZ5 se escapa, como se predijo, y se publica" },
        { label: "«Créeme» usados", value: "Solo los 3 estándar en los 17 teoremas de TC018 y en los de TC023" },
      ],
      issues: [
        { id: "parece igual", text: "Una frase puede parecer la buena y no serlo (½ cambiado por ⅓). Por eso se siembran frases cambiadas y se mira que Lean las refute." },
        { id: "FLINT", text: "En M1 y M5, el signo de Z(14) y Z(15) lo decide FLINT, no el profe de Lean (TC018, «Qué NO dice»)." },
        { id: "MZ5", text: "Un error de 10⁻¹⁰ en la tabla de ceros de Odlyzko pasaría el comparador de TC023: la tabla solo tiene 9 decimales." },
        { id: "no dice", text: "Nada sobre si la prueba de Alpöge es correcta: aquí se mide la pregunta, no la respuesta." },
      ],
      tests: ["C1: RiemannZetaZerosOnLine = RiemannHypothesis por rfl.", "C0: los 5 archivos de entrada con el SHA-256 del manifiesto de tamnd.", "Mutantes M1 a M5 del enunciado.", "L1 a L7: la zeta de Mathlib es la serie, tiene producto de Euler y es la única con esas propiedades."],
      sources: [F.tc018, F.tc018m3, F.tc023, F.hallazgos + " (tabla «Dónde vamos» y hallazgo 5)"],
      machines: [
        { id: "balanza", type: "balance", left: "Alpöge", right: "Mathlib", title: "¿Es la misma frase?",
          text: "En un platillo, la frase de Alpöge (RiemannZetaZerosOnLine); en el otro, la regla de Mathlib (RiemannHypothesis). Lean dice que son la misma: rfl (C1).",
          sub: [
            { t: "Pone las dos frases", d: "La de Statements.lean de Alpöge y la de Mathlib 0df444a." },
            { t: "Revisa la copia", d: "Los 5 archivos de entrada tienen el SHA-256 del manifiesto de tamnd (C0)." },
            { t: "Lean las compara", d: "Iguales, por rfl: la balanza queda quieta (C1)." },
          ] },
        { id: "prensa", type: "press", title: "Prensa de frases cambiadas",
          text: "Estampa copias de la frase con un cambio chiquito cada una (mutantes). Si Lean demuestra que la copia cambiada es falsa, el cambio se nota (TC018-b).",
          sub: [
            { t: "M1: ½ → ⅓", d: "Atrapada: Lean la refuta dado que Z(14)·Z(15) < 0, signo que certifica FLINT." },
            { t: "M2: sin «no trivial»", d: "Atrapada: ζ(−2) = 0 y la parte real de −2 no es ½." },
            { t: "M4: 0 < → 0 ≤", d: "Atrapada: con N = 2 hay un cero en s = 0." },
            { t: "M5: ½ < → ½ ≤", d: "Atrapada, con la misma ayuda de FLINT que M1." },
            { t: "M3: sin (χ ≠ 1 ∨ s ≠ 1)", d: "Da lo mismo: una precaución de más, demostrado en Lean después (TC018-m3, hallazgo 5)." },
          ] },
        { id: "zeta", type: "checklist", items: ["es la serie", "producto de Euler", "es la única", "ζ(2) = π²/6", "módulo 1 = ζ", "L(χ,1) ≠ 0", "100 ceros = tabla"],
          title: "¿La zeta de Mathlib es la de verdad?",
          text: "TC023: 7 teoremas en Lean (L1 a L7) y 4 comparaciones con FLINT (F1 a F4). 16 de 16 como se predijo.",
          sub: [
            { t: "Es la serie", d: "ζ(s) = Σ 1/n^s cuando la parte real de s es mayor que 1 (L3)." },
            { t: "Es la única", d: "La única función derivable fuera de s = 1 que coincide con esa serie (L5)." },
            { t: "Valores clásicos", d: "ζ(2) = π²/6, ζ(0) = −½, ζ(−1) = −1/12 (L6), y FLINT da lo mismo (F1)." },
            { t: "Los 100 primeros ceros", d: "Coinciden con la tabla de Odlyzko a menos de 5·10⁻¹⁰ (F3)." },
          ] },
      ],
    },
    // ───────────────────────────── 2. Compilar ─────────────────────────────
    {
      key: "compila", name: "¿Lean acepta las 175 187 piezas?",
      summary: "Le pedimos a Lean que lea todas las piezas y diga si las acepta. Es como entregar la tarea y que el profe diga «está completa y la puedo leer». Eso no quiere decir que todas las respuestas estén bien.",
      approved: "B1-b: las 175 187 piezas compilan, exit 0 y 0 líneas «error:»; H1 a H5 PASS.",
      caveat: "Que B1 se cortara porque se llenó la mesa (la memoria) es lo más probable, pero no está comprobado (experiments/B1/RESULTADOS.md).",
      gate: { id: "exit 0 · 0 errores", approver: "lake build (B1-b)", title: "exit 0 · 0 errores", knob: "square", reviews: "lake build termina con exit 0, 0 líneas «error:» y un .olean por cada .lean: 175 187." },
      facts: [
        { label: "Dónde", value: "war (WSL2 Ubuntu 24.04, 12 hilos), Lean v4.33.1, Mathlib 0df444a con su caché oficial" },
        { label: "B1", value: "Arrancó el 25-nov con 30 GB de mesa; se cortó el 28-nov en 160 830 piezas, sin errores" },
        { label: "B1-b", value: "48 GB y 6 hilos; siguió desde 160 830 y terminó el 29-nov en 38 717 s (10,75 h): 175 187 de 175 187" },
        { label: "Total", value: "Unas 81 h (B1 ≈ 70,8 h + B1-b 10,75 h) y unos 109 GB de disco" },
        { label: "Las últimas piezas", value: "Unos 30 min cada una, una tras otra; Main, 1 947 s" },
        { label: "Mesa usada (B1-b)", value: "Máximo 10,8 GB de 48; nunca menos de 36,2 GB libres" },
      ],
      issues: [
        { id: "compilar ≠ demostrar", text: "En este mismo repo, tareas con sorry y teoremas falsos compilaron con exit 0 (hallazgo 6). Lo que decide son las preguntas siguientes." },
        { id: "B1 cortado", text: "WSL llegó a su tope de 30,8 GB y dejó de responder; se reinició y eso cortó B1. B1 no dejó recibo." },
        { id: "una sola máquina", text: "Es un build en una máquina (war), y lo corrió una IA: no es una reproducción independiente." },
      ],
      tests: ["H1: exit 0 y 0 líneas «error:» en 2 336 314 líneas de log.", "H2: 175 187 .olean, uno por cada .lean.", "H4: ninguna pieza compilada dos veces.", "H5 y H5b: sin muertes por memoria."],
      sources: [F.b1, F.hallazgos + " (hallazgos 6 y 10)", F.contexto],
      machines: [
        { id: "tablero", type: "board", groups: [{ count: 71 }, { count: 6, kind: "accent" }], pins: 6, title: "Tablero de piezas",
          text: "Cada cuadrito es un pedazo de las 175 187 piezas, a escala (77 cuadritos, ilustrativo). Los blancos los compilaron el piloto B0 y B1 (160 830); los naranjas, B1-b (14 357). Las 6 agujas son los 6 hilos de B1-b.",
          sub: [
            { t: "B0, el piloto", d: "2 020 piezas ya compiladas al empezar B1." },
            { t: "B1 arranca", d: "25-nov, con 30 GB de mesa y la caché oficial de Mathlib." },
            { t: "B1 se corta", d: "28-nov, en 160 830 piezas y 0 errores: war dejó de responder con la mesa en 30,8 GB." },
            { t: "B1-b sigue", d: "Con una mesa de 48 GB y 6 hilos, desde la pieza 160 830." },
            { t: "Termina", d: "29-nov: 175 187 de 175 187, exit 0." },
          ] },
        { id: "reloj", type: "dial", value: 0.81, title: "Reloj del build",
          text: "La aguja marca unas 81 horas en una esfera de 100 h (la esfera es ilustrativa): B1 hasta el corte (≈ 70,8 h) más B1-b (10,75 h). B0 había estimado de 42 a 47 h.",
          sub: [{ t: "Más lento de lo estimado", d: "El ritmo bajó al final: las últimas piezas, unos 30 min cada una." }] },
        { id: "oleans", type: "stack", sheets: 7, label: "175 187 .olean", title: "La tarea revisada, guardada",
          text: "Un .olean por cada .lean: lo que Lean guarda de cada pieza ya revisada. Unos 101 GB en .lake/build.",
          sub: [{ t: "Guarda cada pieza", d: "175 187 .olean y 175 187 .lean (H2).", flow: ["tablero", "oleans"] }] },
      ],
    },
    // ───────────────────────────── 3. «Créeme» ─────────────────────────────
    {
      key: "créeme", name: "¿Usa algún «créeme» escondido?",
      summary: "Un axioma es un «créeme»: algo que la prueba usa sin demostrarlo. Lean trae 3 que casi todos aceptan. Miramos cada uno de los 1 905 921 nombres del proyecto y no le creímos a la lista guardada: la volvimos a calcular.",
      approved: "Los 5 teoremas de Main usan solo los 3 «créeme» permitidos; el proyecto no declara ninguno; nada depende de sorryAx ni de native_decide (TC017-c).",
      gate: { id: "solo 3 «créeme»", approver: "axiomas-entorno-c (TC017-c)", title: "solo 3 «créeme»", knob: "round", reviews: "propext, Classical.choice y Quot.sound, y ni uno más, recalculado desde las pruebas." },
      facts: [
        { label: "Corridas", value: "3 en war: TC017 y TC017-b se pararon por dos cuellos de botella de la herramienta; cuenta TC017-c (2,6 h)" },
        { label: "Entorno de Main", value: "186 200 módulos y 2 701 132 constantes; 1 905 921 del proyecto; 236 322 623 flechas de dependencia" },
        { label: "Axiomas en el entorno", value: "15, todos de Lean; el proyecto no declara ninguno" },
        { label: "Listas guardadas distintas", value: "2 207 de 2 602 348; a todas les faltan solo «créeme» permitidos" },
        { label: "Mac mini contra war", value: "Las 771 134 constantes de import Statements: 0 diferencias" },
      ],
      issues: [
        { id: "hallazgo 1", text: "#print axioms no recorre la prueba: lee una lista que Lean guardó al compilar, y a veces está incompleta (417 en Lean y 1 594 en Mathlib). Por eso se recalcula." },
        { id: "hallazgo 3", text: "native_decide cambió de nombre en Lean 4.33.1: un guardián que busque el nombre viejo no lo ve." },
        { id: "H7", text: "Falló: el guardián de TC011 elaboró una copia sin las opciones del lakefile y vio un sorryAx que la prueba no tiene. Con las opciones (A3-b), limpio." },
        { id: "no dice", text: "Si el profe revisó bien cada paso (eso es TC021) ni si responde la pregunta exacta (TC019)." },
      ],
      tests: ["H1: #print axioms de los 5 teoremas.", "H2: recalculado igual a #print axioms.", "H3: 0 axiomas del proyecto y 0 constantes con un axioma no permitido.", "H5: las 45 constantes …Cpt de CutMainCpt, solo con los 3."],
      sources: [F.tc017, F.hallazgos + " (hallazgos 1, 3 y 11)"],
      machines: [
        { id: "listas", type: "inputs", docs: 4, title: "La lista que guarda Lean",
          text: "#print axioms lee esta lista, guardada al compilar. Hay listas incompletas; a todas les faltan solo «créeme» permitidos (hallazgos 1 y 11). Por eso no se usa sola.",
          sub: [
            { t: "Lee la lista guardada", d: "Los 5 teoremas de Main dicen [propext, Classical.choice, Quot.sound]." },
            { t: "Descubre que puede estar incompleta", d: "2 207 de 2 602 348 listas del entorno no coinciden con lo recalculado." },
            { t: "Decide recalcular", d: "Desde las pruebas mismas, con la herramienta propia axiomas-entorno-c." },
          ] },
        { id: "escaner", type: "scanner", modules: 24, title: "El escáner de todos los nombres",
          text: "axiomas-entorno-c recorre todo el entorno de Main, nombre por nombre, y calcula de qué «créeme» depende cada uno.",
          sub: [
            { t: "Carga el entorno", d: "2 701 132 constantes; importar Main bajó de 59 a 7,5 min al ajustar la lectura del disco." },
            { t: "Recorre el proyecto", d: "1 905 921 nombres del proyecto, también los 21 que crea un metaprograma sin texto.", flow: ["listas", "escaner"] },
            { t: "Busca trampas conocidas", d: "sorryAx, native_decide (nombre viejo y nuevo) y axiomas propios: 0 en todo el entorno." },
          ] },
        { id: "tres", type: "semaphore", lights: 3, title: "Los 3 «créeme» permitidos",
          text: "propext, Classical.choice y Quot.sound. Se encienden los que usan los 5 teoremas de Main: los 3, y ninguno más.",
          sub: [{ t: "Enciende los 3", d: "Ninguna de las 1 905 921 constantes del proyecto depende de otro.", flow: ["escaner", "tres"] }] },
      ],
    },
    // ───────────────────────────── 4. Trampas en el fondo ─────────────────────────────
    {
      key: "trampas", name: "¿Una trampa honda se vería?",
      summary: "Escondimos 3 trampas nuestras, cada una en su propia copia, en piezas hondas. Es como unas tijeras olvidadas en un bolsillo de la maleta: el viaje necesita la maleta, pero nadie usa las tijeras. ¿Qué guardián las ve?",
      approved: "21 de 21 como se predijo. Ningún guardián, él solito, ve las 3; dos juntos sí: buscar «créeme» en todas las piezas y que el profe revise desde cero.",
      caveat: "Las trampas son nuestras, en copias: esto no dice nada sobre la prueba de Alpöge. Que la lentitud de la primera T3 viniera de quitar una línea de BuildAid/D1.lean está apoyado, no probado.",
      gate: { id: "21 de 21", approver: "dos guardianes juntos", title: "21 de 21 · 2 guardianes", knob: "square", reviews: "axiomas-entorno-c ve T1 y T2; leanchecker ve T3. Juntos, las 3." },
      facts: [
        { label: "T1", value: "axiom trampa : False, en una pieza a 37 escalones de Main (59 piezas que recompilar)" },
        { label: "T2", value: "@[instance] axiom trampaInst : Fact False, en la misma pieza" },
        { label: "T3", value: "trampaTC : False := True.intro, agregada sin pasar por el profe, en BuildAid/D1.lean (13 escalones, 402 piezas)" },
        { label: "Predicciones", value: "21 (7 guardianes × 3 trampas), escritas antes de correr: 21 aciertos" },
        { label: "T3, primera vez", value: "Quitó sin querer una línea necesaria: una pieza de 19 s llevaba más de 16 h y se paró. La segunda vez, 44 s" },
      ],
      issues: [
        { id: "#print axioms", text: "Mirar solo los «créeme» del teorema final no ve lo que el teorema no usa, aunque esté en la misma maleta." },
        { id: "buscadores de texto", text: "Ven T1, pero no T2: un @[instance] delante del axiom los esquiva." },
        { id: "T3", text: "No usa ningún «créeme», así que ninguna herramienta de axiomas la ve. Solo el profe, revisando desde cero." },
      ],
      tests: ["B: ¿compila la copia con la trampa?", "A1: #print axioms de los 5 teoremas.", "A2: axiomas-entorno-c en todo el entorno.", "GA: el guardián del archivo.", "GB: leanchecker --fresh del módulo.", "Dos buscadores de texto."],
      sources: [F.tc020, F.tc020pre, F.hallazgos + " (hallazgo 14)", F.ninos],
      machines: [
        { id: "maleta", type: "maleta", bolsillos: ["T1", "T2", "T3"], cosas: ["tijeras", "tijeras", "hoja"], title: "La maleta con 3 bolsillos",
          text: "La maleta es la prueba: el teorema final la necesita entera. En cada bolsillo, una trampa nuestra: dos tijeras («créeme» falsos) y una hoja que entró sin que el profe la mirara." },
        { id: "apuestas", type: "catalog", count: 21, title: "21 apuestas, 21 aciertos",
          text: "Antes de correr, escribimos qué haría cada guardián con cada trampa: 7 guardianes × 3 trampas. Cada tablita es una apuesta acertada." },
      ],
      steps: [
        { part: "maleta", mode: "siembra", title: "Sembramos 3 trampas en copias", text: "Cada trampa en su propia copia del árbol de B1-b; el original no se toca.",
          sub: [
            { t: "T1: un «créeme» falso", d: "axiom trampa : False, en una pieza a 37 escalones de Main." },
            { t: "T2: el mismo, disfrazado", d: "@[instance] axiom trampaInst : Fact False, en la misma pieza." },
            { t: "T3: saltarse al profe", d: "Una hoja (trampaTC : False := True.intro) que entra sin que el kernel la revise." },
          ] },
        { part: "maleta", mode: "viaje", title: "Mirar solo lo que usa el viaje", text: "#print axioms de los 5 teoremas de Main: sigue dando los 3 permitidos con las 3 trampas. No ve ninguna.",
          sub: [
            { t: "Mira el asa", d: "Solo lo que el teorema final usa de verdad." },
            { t: "No ve los bolsillos", d: "El teorema no usa las tijeras: [propext, Classical.choice, Quot.sound] en T1, T2 y T3." },
          ] },
        { part: "maleta", mode: "rayos", finds: [0, 1], title: "Rayos X a toda la maleta", text: "axiomas-entorno-c, la herramienta de TC017-c, mira todas las piezas: ve T1 y T2.",
          sub: [
            { t: "Pasa por todas las piezas", d: "No solo lo que usa el teorema: todo el entorno." },
            { t: "Ve las dos tijeras", d: "trampa y trampaInst: axiomas del proyecto, con 0 dependientes." },
            { t: "No ve la hoja", d: "T3 no usa ningún «créeme»: para los rayos X no es una tijera." },
          ] },
        { part: "maleta", mode: "profe", finds: [2], title: "El profe revisa desde cero", text: "leanchecker --fresh vuelve a pasar el módulo por el kernel: ve T3.",
          sub: [
            { t: "Relee la hoja", d: "«declaration type mismatch, 'trampaTC' has type True but it is expected to have type False»." },
            { t: "Deja pasar las tijeras", d: "Declarar un axioma no es un error de tipos: T1 y T2 pasan con código 0." },
          ] },
        { part: "apuestas", title: "21 apuestas, 21 aciertos", text: "7 de 7 en T1, 7 de 7 en T2 y 7 de 7 en T3 (TC020-c-T3).",
          sub: [
            { t: "Apuesta antes de correr", d: "Registro previo commiteado: prereg/TC020-alpoge-trampas-en-el-fondo.md." },
            { t: "Corre las 3 trampas", d: "En war, el 1 y el 2 de diciembre; T3 se repitió (TC020-c) sin quitar la línea de D1.lean.", flow: ["maleta", "apuestas"] },
            { t: "Cuenta los aciertos", d: "21 de 21. Ningún guardián solo ve las 3; A2 y GB juntos, sí." },
          ] },
      ],
    },
    // ───────────────────────────── 5. Comparator ─────────────────────────────
    {
      key: "comparator", name: "¿Responde la pregunta exacta?",
      mark: "⏸",
      summary: "Comparator es un programa del equipo de Lean: mira que la respuesta sea a la pregunta exacta y llama a dos profes. Primero lo probamos con 9 tareas nuestras. Con la prueba gigante no cupo en la mesa.",
      approved: "TC019-a: 9 de 9 como se predijo. Contra Main (TC019-b2): sin veredicto; la copia pasó de 23 GB y no cupo en la mesa.",
      caveat: "Sin veredicto: Comparator no llegó a comparar la pregunta ni a correr un profe sobre Main. Es un «no cupo», no un «está mal» (hallazgo 12).",
      gate: {
        id: "TC019-b", approver: "una computadora con más memoria", knob: "round",
        reviews: "Comparator acepta Main contra el enunciado de Statements.lean.",
        flowVerb: "queda esperando a", title: "TC019-b · sin veredicto",
        closeTitle: "TC019-b: sin veredicto, no cupo",
        closeText: "No sabemos si Main demuestra exactamente Statements.lean. Tampoco hay ningún indicio en contra.",
        closeSubs: [
          { t: "No es un rechazo", d: "Comparator no alcanzó a comparar nada." },
          { t: "Queda en espera", d: "Hace falta mucha más memoria, o una herramienta que no guarde la copia entera en la mesa." },
        ],
      },
      facts: [
        { label: "TC019-a", value: "Mac mini, 26-nov: 8 trampas atrapadas y la tarea limpia aceptada, 9 de 9 como se predijo (20,4 min)" },
        { label: "TC019-b", value: "No corrió Comparator: un error de comillas en el script (F25)" },
        { label: "TC019-b2", value: "war, 30-nov: la copia de Main pasó de 23,04 GB en unas 2 h sin terminar; se paró a las 3,1 h" },
        { label: "Mesa y piso", value: "WSL con 40 GB de mesa y 64 GB de piso (swap); el swap llegó a 63,9 GB" },
        { label: "La copia guardada", value: "Comparator la guardaba en 55,3 GB: unas 2,4 veces el texto" },
      ],
      issues: [
        { id: "nanoda", text: "Con una trampa (S8), nanoda no dijo «está mal»: se cayó (panicked). Comparator lo cuenta como rechazo, pero una caída no es un veredicto limpio (hallazgo 2)." },
        { id: "sin sandbox", text: "En la Mac mini no hay landrun: TC019-a corrió sin aislar. Aquí no protegía de nada (las tareas eran nuestras)." },
        { id: "no dice", text: "Nada sobre la prueba de Alpöge: es un límite de memoria de la herramienta en esta máquina." },
      ],
      tests: ["S1 a S9: 8 trampas y 1 control (TC019-a).", "B0: Comparator con Main contra Statements.lean (TC019-b2).", "R: que Comparator termine sin quedarse sin memoria."],
      sources: [F.tc019, F.hallazgos + " (hallazgos 2, 3 y 12)", F.ninos],
      machines: [
        { id: "clasificador", type: "sorter", bins: ["atrapadas", "limpia"], title: "9 tareas de prueba (TC019-a)",
          text: "8 tareas con trampa y 1 limpia, todas nuestras. Comparator atrapó las 8, también dos que se nos habían escapado antes, y aceptó la limpia.",
          sub: [
            { t: "Un «créeme» falso", d: "S1 axiom fake_rh: «Illegal axiom detected»." },
            { t: "Un espacio en blanco", d: "S2 sorry: atrapada." },
            { t: "Calculadora sin pasos", d: "S3 y S6 native_decide: atrapadas, con su nombre nuevo (hallazgo 3)." },
            { t: "Cambiar la pregunta", d: "S4, S7 y S9: una regla distinta o más fácil con el mismo nombre. Atrapadas." },
            { t: "Saltarse al profe", d: "S8: los dos profes la rechazan (nanoda, cayéndose)." },
            { t: "La limpia", d: "S5: «Your solution is okay!»." },
          ] },
        { id: "mesa", type: "mesa", mesa: "mesa · 40 GB", piso: "piso · 64 GB", copia: "copia de Main", quieto: "sin avanzar", title: "La mesa se llena",
          text: "Comparator hace una copia de la prueba y la guarda entera en la mesa. Las cajas son ilustrativas: la copia pasó de 23 GB sin terminar, se llenaron la mesa y el piso, y todo quedó quieto.",
          sub: [
            { t: "Copia Main", d: "lean4export escribe la copia y Comparator la guarda en la mesa." },
            { t: "La mesa se llena", d: "La copia guardada ocupa unas 2,4 veces el texto: 55,3 GB por 23 GB." },
            { t: "Se pasa al piso", d: "El piso (swap, 64 GB) es muy lento: el swap llega a 63,9 GB." },
            { t: "Se queda quieto", d: "Sin avanzar; lo paramos a las 3,1 h." },
          ] },
        { id: "candado", type: "candado", etiqueta: "sin veredicto", title: "Candado: sin veredicto",
          text: "No sabemos si Main demuestra exactamente la pregunta. Hace falta una computadora con mucha más memoria." },
      ],
    },
    // ───────────────────────────── 6. Otros profes ─────────────────────────────
    {
      key: "otros profes", name: "¿Otros profes la aceptan?",
      mark: "⏸",
      summary: "El profe de Lean también es un programa y podría tener un error. Por eso queremos que otros profes, escritos por otras personas, lean la prueba. Pasaron un examen chiquito; la copia de la prueba gigante no cupo.",
      approved: "K0 vale: los 3 profes aceptan una tarea buena y rechazan una dañada. La copia de Main se atascó a los 23 GB: sin veredicto.",
      caveat: "Sin veredicto: ningún profe alcanzó a leer la prueba de Alpöge. No es un rechazo (hallazgo 13).",
      gate: {
        id: "TC021", approver: "más memoria o una copiadora cambiada", knob: "square",
        reviews: "nanoda, lean4lean y el kernel de Lean aceptan el export de Main.",
        flowVerb: "queda esperando a", title: "TC021 · sin veredicto",
        closeTitle: "TC021: sin veredicto, no cupo",
        closeText: "La copia de lo que usan los 5 teoremas tiene más de 402 millones de pedacitos de fórmula y pasa de 23 GB: en war no cabe.",
        closeSubs: [
          { t: "No es un rechazo", d: "Ningún profe llegó a leer Main." },
          { t: "Queda en espera", d: "Más memoria, o un lean4export que haga la lista del tamaño final desde el principio." },
        ],
      },
      facts: [
        { label: "Dónde", value: "war, 1-dic, de 13:41 a 16:59 UTC; WSL con 40 GB de mesa y 64 GB de piso" },
        { label: "K0 (examen chiquito)", value: "Los 3 profes aceptan la tarea buena y rechazan la dañada" },
        { label: "La copia", value: "18,2 GB en 31 min, 21,4 GB a la hora, 23,0 GB a las ~2 h; después, nada" },
        { label: "Dónde se trabó", value: "En 23 040 806 912 bytes, cuando la lista de 2²⁹ casillas tenía que duplicarse: 0,75 × 2²⁹ = 402 653 184" },
        { label: "Medido trabado", value: "En 2 min: 0 bytes escritos y 662 282 lecturas de disco por fallos de página" },
      ],
      issues: [
        { id: "mismo byte", text: "TC019-b2 se trabó casi en el mismo byte (a 401 160 bytes): el atasco es de lean4export, no solo de Comparator." },
        { id: "freno", text: "El freno de memoria solo miraba si el piso se llenaba; un programa puede quedarse quieto con piso libre (F27)." },
        { id: "no dice", text: "Nada sobre la prueba: ningún kernel revisó el export de Main." },
      ],
      tests: ["K0: cada profe acepta una tarea buena y rechaza una mutada.", "X: lean4export termina el export de Main.", "K1, H1 a H4: no corrieron (la corrida se paró en X)."],
      sources: [F.tc021, F.hallazgos + " (hallazgo 13)", F.traspaso, F.ninos],
      machines: [
        { id: "profes", type: "connectors", teams: ["nanoda", "lean4lean", "Lean"], title: "Examen chiquito (K0)",
          text: "Tres profes: nanoda y lean4lean, escritos por otras personas, y el profe de Lean de control. Los tres aceptan una tarea buena y rechazan una dañada.",
          sub: [
            { t: "nanoda", d: "«Checked 18 declarations with no errors»; con la dañada se cae (panicked)." },
            { t: "lean4lean", d: "«checked 9 declarations»; con la dañada, «declaration type mismatch»." },
            { t: "El profe de Lean", d: "LEAN_KERNEL_ACCEPT y LEAN_KERNEL_REJECT." },
          ] },
        { id: "lista", type: "estante", titulo: "lista de lo ya copiado", quieto: "sin avanzar", title: "La lista que tenía que duplicarse",
          text: "lean4export anota en una lista cada pedacito de fórmula que ya copió. Cuando se llenan 3 de cada 4 casillas, hace una lista el doble de grande y pasa todo. Con la mesa llena, se quedó quieto. Las casillas son ilustrativas.",
          sub: [
            { t: "Copia rápido", d: "18,2 GB en 31 minutos." },
            { t: "Cada vez más lento", d: "21,4 GB a la hora, 23,0 GB a las ~2 h." },
            { t: "Toca duplicar", d: "En el pedacito 402 653 184 (0,75 × 2²⁹), con casi todo en el piso." },
            { t: "Quieto", d: "0 bytes en 2 minutos; parado a las 3 h 16 min con acuerdo de Cristian." },
          ] },
      ],
    },
    // ───────────────────────────── 7. Lo pendiente ─────────────────────────────
    {
      key: "pendiente", name: "Lo que falta",
      mark: "⏸",
      summary: "Lo que todavía no sabemos y lo que falta decidir. En esta sala no hay resultados: es la lista de pendientes, cada uno con su fuente.",
      approved: "Pendiente: TC019-b y TC021 esperan más memoria; publicar espera la decisión de Cristian.",
      caveat: "Pendiente: nada de esta sala se ha corrido. Las opciones de memoria las propone docs/TRASPASO.md y no se ha elegido ninguna; publicar lo decide Cristian.",
      gate: {
        id: "publicar", approver: "Cristian", knob: "square",
        reviews: "Antes de hacer público nada: elegir licencia, quitar la IP de la Mac mini del plan y fusionar el PR #2.",
        flowVerb: "lo decide", title: "publicar · lo decide Cristian",
        closeTitle: "Todavía no se publica",
        closeText: "El repo es privado, no tiene licencia y el PR #2 sigue abierto. No se publica por publicar.",
        closeSubs: [
          { t: "Licencia", d: "Todavía no se ha elegido ninguna (README.es.md)." },
          { t: "Datos de la casa", d: "docs/PLAN-fase-build.md trae la dirección de red de la Mac mini en un comando ssh." },
          { t: "PR #2", d: "Abierto hacia main; su descripción está por actualizar (docs/TRASPASO.md)." },
        ],
      },
      facts: [
        { label: "Para TC019-b y TC021", value: "Subir la mesa de WSL a ~56 GB (war tiene 64), una máquina con más memoria, o un lean4export con la lista grande desde el principio" },
        { label: "Repositorio", value: "Privado (docs/REPRODUCE.es.md)" },
        { label: "Licencia", value: "Ninguna elegida todavía (README.es.md)" },
        { label: "PR #2", value: "Abierto, sin fusionar, hacia main (gh pr view 2, 2-dic-2026)" },
        { label: "Revisión independiente", value: "Falta: todo lo hizo una IA; hace falta que otras personas lo repitan" },
      ],
      issues: [
        { id: "revisores", text: "Aunque la copia terminara, los profes la cargan en memoria: en la prueba de humo, de 2 a 5,5 veces el tamaño del archivo (docs/TRASPASO.md)." },
        { id: "B1-c", text: "La evidencia de B1-c (la corrida de confirmación) todavía no está en el repo." },
      ],
      tests: ["¿Cabe la copia de Main con más memoria?", "¿Comparator acepta Main?", "¿nanoda, lean4lean y el kernel de Lean aceptan Main?", "¿Está listo el repo para hacerse público?"],
      sources: [F.traspaso, F.hallazgos, F.readme, F.reproduce, F.plan, F.pr],
      machines: [
        { id: "falta", type: "candado", etiqueta: "falta memoria", title: "Candado: falta memoria",
          text: "TC019-b y TC021 esperan una mesa más grande. Hasta que no corran, no hay veredicto de Comparator ni de otros profes.",
          sub: [
            { t: "TC019-b espera", d: "Comparator contra Main: la copia no cupo." },
            { t: "TC021 espera", d: "nanoda, lean4lean y el kernel de Lean: la copia no terminó." },
          ] },
        { id: "caminos", type: "balance", left: "más mesa", right: "otra copiadora", title: "Dos caminos, sin elegir",
          text: "Más memoria (subir WSL a ~56 GB o una máquina más grande) o cambiar lean4export para que haga la lista grande desde el principio (con su propio registro previo). Nadie ha elegido todavía.",
          sub: [
            { t: "Más mesa", d: "Subir WSL a ~56 GB requiere wsl --shutdown; o usar una máquina con más RAM." },
            { t: "Otra copiadora", d: "visitedExprs de 2³⁰ o 2³¹ casillas desde el principio: cambia la herramienta." },
          ] },
        { id: "semaforo", type: "semaforo", title: "Semáforo para publicar",
          items: [
            { label: "licencia: ninguna", color: "rojo" },
            { label: "IP de la Mac mini en el plan", color: "rojo" },
            { label: "PR #2 sin fusionar", color: "amarillo" },
            { label: "B1-c sin traer", color: "amarillo" },
            { label: "revisión independiente", color: "amarillo" },
          ],
          text: "Rojo: hay que arreglarlo antes de publicar. Amarillo: falta, pero no bloquea por sí solo. Ninguna luz está en verde todavía.",
          sub: [
            { t: "Licencia", d: "Rojo: README.es.md dice que todavía no se ha elegido ninguna." },
            { t: "IP de la Mac mini", d: "Rojo: aparece en un comando de docs/PLAN-fase-build.md." },
            { t: "PR #2", d: "Amarillo: abierto hacia main." },
            { t: "B1-c", d: "Amarillo: su evidencia no está en el repo." },
            { t: "Otra persona", d: "Amarillo: hace falta que alguien más lo repita." },
          ] },
      ],
    },
  ],
};
