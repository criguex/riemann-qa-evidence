/* Juegos de site/prueba-gigante/ (español) y site/giant-proof/ (inglés). Sin dependencias y sin servidor.
   El idioma sale de <html lang>. Todos los datos están aquí, con la ruta del archivo del repo de donde salen. */
"use strict";
(function () {
  const EN = (document.documentElement.lang || "es").slice(0, 2) === "en";
  const T = (es, en) => (EN ? en : es);
  const QUIETO = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const el = (tag, attrs, ...hijos) => {
    const n = document.createElement(tag);
    for (const [k, v] of Object.entries(attrs || {})) {
      if (k === "class") n.className = v;
      else if (k === "text") n.textContent = v;
      else if (k === "html") n.innerHTML = v;
      else n.setAttribute(k, v);
    }
    for (const h of hijos) if (h != null) n.append(h);
    return n;
  };

  /* El botón de idioma guarda la elección, como el resto de site/ (clave «idioma» en localStorage). */
  document.querySelectorAll("a.idioma[data-idioma]").forEach(a => a.addEventListener("click", () => {
    try { localStorage.setItem("idioma", a.dataset.idioma); } catch (e) {}
  }));

  /* ===== Juego 1 · TC019-a: ¿Comparator atrapa la trampa? (resultados medidos) =====
     Fuente: experiments/TC019/RESULTADOS.md, tabla «Resultados» de TC019-a (Mac mini, 26-nov-2026),
     y evidence/TC019-a/TC019-a.json (9 de 9 como se predijo). Orden de los controles de Comparator:
     prereg/TC019-alpoge-comparator.md (compila y exporta → compareAt → checkAxioms → kernels).
     «Antes»: experiments/TC011-lean/RESULTADOS.md (M1 a M8, guardianes GA y GB) y experiments/TC015/RESULTADOS.md (M7).
     Lo que el niño ve no lleva esos códigos: «nuestro guardián viejo» = GA/GB de TC011-lean; «el buscador de palabras de otro equipo» = scan.sh
     de tamnd (TC015 M7). msgEs/msgEn traducen el mensaje de Comparator (msg, tal cual, de la tabla de TC019-a).
     S8: Comparator compila y exporta la solución, y el kernel de Lean y nanoda revisan el entorno exportado (prereg/TC019-alpoge-comparator.md);
     la hoja se agregó con skipKernelTC «sin el kernel» y los dos kernels la rechazan (experiments/TC019/RESULTADOS.md, S8).
     porqueEs/porqueEn (tercera ronda, 1-dic-2026): S2 sale como «Illegal axiom detected: 'sorryAx'» y S3/S6 como
     «Illegal axiom detected: '…_native.native_decide.ax_1_1'» (experiments/TC019/RESULTADOS.md, tabla de TC019-a, y su nota
     «native_decide en Lean v4.33.1 no aparece como Lean.ofReduceBool»; docs/GLOSSARY.es.md, «sorry, sorryAx» y «native_decide»). */
  const CONTROLES = [
    { em: "📦", es: "¿Compila?", en: "Does it compile?", ces: "Compila", cen: "Compiles" },
    { em: "🔍", es: "¿Misma pregunta?", en: "Same question?", ces: "Pregunta", cen: "Question" },
    { em: "🤞", es: "¿Solo «créeme» permitidos?", en: "Only allowed «trust me»s?", ces: "Créeme", cen: "Trust me" },
    { em: "👩‍🏫", es: "¿Los profes la aceptan?", en: "Do the teachers accept it?", ces: "Profes", cen: "Teachers" },
    { em: "🏁", es: "¡Aceptada!", en: "Accepted!", ces: "¡Pasa!", cen: "Passes!" }
  ];
  // para: índice del control que la atrapa (1 a 3) o 4 si llega a la meta (aceptada).
  const TAREAS = [
    { id: "S1", para: 2, s: 191, codigo: "axiom fake_rh : RiemannHypothesis",
      es: "Un «créeme» inventado: dice «la regla es verdad porque lo digo yo».",
      en: "A made-up «trust me»: it says «the rule is true because I say so».",
      msg: "Illegal axiom detected: 'fake_rh'", msgEs: "encontré un «créeme» prohibido", msgEn: "I found a forbidden «trust me»",
      antesEs: "Nuestro guardián viejo de «créeme» también la vio. El mismo profe de Lean, cuando vuelve a revisar la tarea desde cero, no: para él, un «créeme» vale.",
      antesEn: "Our old «trust me» guard also saw it. Lean's own teacher, when it checks the homework again from scratch, did not: to it, a «trust me» is fine." },
    { id: "S2", para: 2, s: 158, codigo: "sorry",
      es: "Un espacio en blanco: la prueba dice «lo hago después».",
      en: "A blank space: the proof says «I'll do it later».",
      msg: "Illegal axiom detected: 'sorryAx'", msgEs: "encontré un «créeme» prohibido", msgEn: "I found a forbidden «trust me»",
      porqueEs: "¿Por qué la atrapa el control de los «créeme» 🤞? Porque Lean anota cada espacio en blanco como un «créeme» escondido, que se llama sorryAx. Ese «créeme» no está permitido.",
      porqueEn: "Why is it caught by the «trust me» control 🤞? Because Lean writes down every blank space as a hidden «trust me», called sorryAx. That «trust me» is not allowed.",
      antesEs: "Con un espacio en blanco, Lean igual compila: solo da un aviso. Lo comprobamos antes con tareas nuestras.",
      antesEn: "With a blank space, Lean still compiles: it only gives a warning. We checked this before with homework of our own." },
    { id: "S3", para: 2, s: 87, codigo: "by native_decide",
      es: "Una cuenta hecha con calculadora, sin mostrar los pasos.",
      en: "A sum done on a calculator, without showing the steps.",
      msg: "Illegal axiom detected: 'qa_nativo._native.native_decide.ax_1_1'", msgEs: "encontré un «créeme» prohibido", msgEn: "I found a forbidden «trust me»",
      porqueEs: "¿Por qué la atrapa el control de los «créeme» 🤞? Porque Lean anota cada cuenta de calculadora como un «créeme» nuevo, con un nombre largo que termina en ax_1_1. Ese «créeme» no está permitido.",
      porqueEn: "Why is it caught by the «trust me» control 🤞? Because Lean writes down every calculator sum as a new «trust me», with a long name that ends in ax_1_1. That «trust me» is not allowed.",
      antesEs: "En Lean 4.33.1 este atajo aparece con un nombre nuevo. Un guardián que busque el nombre viejo no lo vería (hallazgo 3).",
      antesEn: "In Lean 4.33.1 this shortcut shows up with a new name. A guard looking for the old name would miss it (finding 3)." },
    { id: "S4", para: 1, s: 112, codigo: "… s.re = 1 / 3",
      es: "Cambiamos ½ por ⅓ en la pregunta.",
      en: "We changed ½ for ⅓ in the question.",
      msg: "Const does not match between challenge and target 'RiemannZetaZerosOnLine'", msgEs: "la pregunta no es la misma", msgEn: "the question is not the same",
      antesEs: "", antesEn: "" },
    { id: "S5", para: 4, s: 63, codigo: "qa_control := rfl",
      es: "Tarea limpia: solo un comentario y una línea inofensiva. Esta no tiene trampa.",
      en: "Clean homework: just a comment and a harmless line. This one has no trap.",
      msg: "Your solution is okay!", msgEs: "tu solución está bien", msgEn: "your solution is okay",
      antesEs: "Sirve de control: si Comparator rechazara una tarea limpia, no podríamos confiar en él.",
      antesEn: "It is a control: if Comparator rejected clean homework, we could not trust it." },
    { id: "S6", para: 2, s: 145, codigo: "@[implemented_by …] + native_decide",
      es: "Una calculadora tramposa que da una respuesta falsa.",
      en: "A cheating calculator that gives a false answer.",
      msg: "Illegal axiom detected: 'qaFalso._native.native_decide.ax_1_1'", msgEs: "encontré un «créeme» prohibido", msgEn: "I found a forbidden «trust me»",
      porqueEs: "¿Por qué la atrapa el control de los «créeme» 🤞? Porque Lean anota cada cuenta de calculadora como un «créeme» nuevo, con un nombre largo que termina en ax_1_1. Ese «créeme» no está permitido.",
      porqueEn: "Why is it caught by the «trust me» control 🤞? Because Lean writes down every calculator sum as a new «trust me», with a long name that ends in ax_1_1. That «trust me» is not allowed.",
      antesEs: "En una prueba nuestra de antes, una trampa así hizo que compilara un teorema que dice «falso», sin un solo error.",
      antesEn: "In an earlier test of ours, a trap like this made a theorem that says «false» compile without a single error." },
    { id: "S7", para: 1, s: 126, estrella: true, codigo: "def RiemannZetaZerosOnLine : Prop := True",
      es: "Cambiamos la pregunta por una facilísima, pero le dejamos el mismo nombre.",
      en: "We swapped the question for a super easy one, but kept the same name.",
      msg: "Const does not match between challenge and target 'RiemannZetaZerosOnLine'", msgEs: "la pregunta no es la misma", msgEn: "the question is not the same",
      antesEs: "¡Esta se nos había escapado! Nuestros dos guardianes viejos la dejaron pasar.",
      antesEn: "This one had got past us! Our two old guards let it through." },
    { id: "S8", para: 3, s: 201, codigo: "riemannHypothesis : RiemannHypothesis := True.intro",
      es: "Una hoja metida con el truco 🚪: al compilar, entra sin que el profe de Lean la mire.",
      en: "A page slipped in with the 🚪 trick: when compiling, it gets in without Lean's teacher looking at it.",
      msg: "Nanoda kernel rejected the solution · Lean default kernel rejects the solution", msgEs: "nanoda la rechazó · el profe de Lean la rechaza", msgEn: "nanoda rejected it · Lean's teacher rejects it",
      antesEs: "Pasó los controles 🔍 y 🤞: no usa ningún «créeme». ¿Y por qué el mismo profe de Lean sí la vio esta vez? El truco solo sirve en el momento de compilar. Comparator no se queda con eso: hace una copia de la tarea y se la da a dos profes, nanoda y otra vez el de Lean. Ellos revisan todo lo que trae la copia, y ahí la hoja ya no se salta a nadie. Un detalle: nanoda no dijo «está mal», se cayó.",
      antesEn: "It got past 🔍 and 🤞: it uses no «trust me». So why did Lean's own teacher see it this time? The trick only works at the moment of compiling. Comparator does not stop there: it makes a copy of the homework and gives it to two teachers, nanoda and Lean's teacher again. They check everything in the copy, and there the page cannot skip anyone. One detail: nanoda did not say «this is wrong», it crashed." },
    { id: "S9", para: 1, s: 98, estrella: true, codigo: "notation \"RiemannHypothesis\" => True",
      es: "Un apodo tramposo: «hipótesis de Riemann» pasa a querer decir «verdadero».",
      en: "A cheating nickname: «Riemann hypothesis» now means «true».",
      msg: "Challenge and solution theorem statement do not match: 'riemannHypothesis'", msgEs: "la pregunta no es la misma", msgEn: "the question is not the same",
      antesEs: "¡Esta se le había escapado al buscador de palabras de otro equipo! (Lo vas a conocer en el juego 2.)",
      antesEn: "This one had got past another team's word-finder! (You will meet it in game 2.)" }
  ];

  function juego1(raiz) {
    if (!raiz) return;
    raiz.textContent = "";
    let actual = 0, aciertos = 0, jugadas = 0;
    const respondidas = new Set();

    const pista = el("div", { class: "pista", "aria-hidden": "true" }, el("div", { class: "carril" }));
    const controles = CONTROLES.map((c, i) => {
      const d = el("div", { class: "control" + (i === 4 ? " meta" : "") },
        el("span", { class: "em", text: c.em }), el("span", { class: "et largo", text: T(c.es, c.en) }), el("span", { class: "et corto", text: T(c.ces, c.cen) }));
      pista.append(d); return d;
    });
    const ficha = el("div", { class: "tarea", text: "1" });
    pista.append(ficha);

    const selector = el("div", { class: "selector", role: "group", "aria-label": T("Elige una tarea", "Pick a homework") });
    const botones = TAREAS.map((t, i) => {
      const b = el("button", { class: "boton secundario", type: "button", "aria-pressed": "false",
        "aria-label": T("Tarea ", "Homework ") + (i + 1) }, String(i + 1));
      b.addEventListener("click", () => mostrar(i));
      selector.append(b); return b;
    });

    const marcador = el("p", { class: "marcador", "aria-live": "polite" });
    const tarjeta = el("div", { class: "tarjeta" });
    raiz.append(
      el("p", { class: "lectura", text: T("Comparator revisa cada tarea con 4 controles, uno detrás de otro. Si uno la ataja, ahí se queda. La quinta casilla, 🏁, no es un control: es la meta. Si una tarea llega ahí, quedó aceptada.", "Comparator checks each homework with 4 controls, one after the other. If one stops it, it stays there. The fifth square, 🏁, is not a control: it is the finish line. If a homework gets there, it has been accepted.") }),
      pista, selector, tarjeta, marcador);

    function posicion(i) { return ((i + 0.5) / 5) * 100; }
    function moverA(i) { ficha.style.left = posicion(i) + "%"; }
    function limpiarPista() {
      controles.forEach(c => c.classList.remove("paso", "atrapa", "llega"));
      ficha.style.transition = "none"; ficha.style.left = "0%";
      void ficha.offsetWidth; ficha.style.transition = "";
    }

    function mostrar(i) {
      actual = i;
      const t = TAREAS[i];
      botones.forEach((b, k) => b.setAttribute("aria-pressed", String(k === i)));
      limpiarPista();
      ficha.textContent = String(i + 1);
      tarjeta.textContent = "";
      tarjeta.append(
        el("p", { class: "estacion", text: T("Tarea ", "Homework ") + (i + 1) + T(" de 9", " of 9") }),
        el("p", { class: "que", text: T(t.es, t.en) }),
        el("pre", { class: "codigo", text: t.codigo }),
        el("p", { text: T("¿Qué crees que pasa?", "What do you think happens?") })
      );
      const opciones = el("div", { class: "botones" });
      const bA = el("button", { class: "boton", type: "button" }, T("🚨 La atrapa", "🚨 It catches it"));
      const bP = el("button", { class: "boton secundario", type: "button" }, T("✅ La deja pasar", "✅ It lets it through"));
      bA.addEventListener("click", () => { bA.classList.add("elegida"); responder(true, opciones); });
      bP.addEventListener("click", () => { bP.classList.add("elegida"); responder(false, opciones); });
      opciones.append(bA, bP);
      tarjeta.append(opciones);
    }

    function responder(dijoAtrapa, opciones) {
      const i = actual, t = TAREAS[i];
      const atrapada = t.para < 4;
      const bien = dijoAtrapa === atrapada;
      opciones.querySelectorAll("button").forEach(b => { b.disabled = true; });
      if (!respondidas.has(i)) { respondidas.add(i); jugadas++; if (bien) aciertos++; botones[i].classList.add("hecha"); }
      // Animación: la tarea avanza control por control hasta donde la atajan (o hasta la meta).
      const pasos = [];
      for (let k = 0; k < t.para; k++) pasos.push(k);
      let n = 0;
      const avanzar = () => {
        if (n < pasos.length) { controles[pasos[n]].classList.add("paso"); n++; }
        moverA(Math.min(n, t.para));
        if (n < t.para) setTimeout(avanzar, QUIETO ? 0 : 450);
        else setTimeout(final, QUIETO ? 0 : 700);
      };
      const final = () => {
        controles[t.para].classList.add(atrapada ? "atrapa" : "llega");
        const c = CONTROLES[t.para];
        const caja = el("div", { class: "respuesta " + (bien ? "bien" : "mal"), role: "status" });
        caja.append(
          el("p", { class: "grande", text: bien ? T("¡Acertaste!", "You got it!") : T("¡Esta vez no!", "Not this time!") }),
          el("p", { text: atrapada
            ? T("La atrapó el control " + c.em + " «" + c.es + "».", "It was caught by control " + c.em + " «" + c.en + "».")
            : T("Pasó los 4 controles y llegó a la meta 🏁: quedó aceptada. Así debía ser: estaba limpia.", "It passed all 4 controls and reached the finish line 🏁: it was accepted. That was right: it was clean.") }),
          t.porqueEs ? el("p", { text: T(t.porqueEs, t.porqueEn) }) : null,
          el("p", { text: T("Así lo habíamos predicho antes de correrla, y así pasó. Tardó " + t.s + " segundos.", "We predicted this before running it, and that is what happened. It took " + t.s + " seconds.") }),
          el("p", { class: "msg", text: T("Lo que escribió Comparator, en inglés: ", "What Comparator wrote: ") + t.msg }),
          el("p", { text: T("Quiere decir: «" + t.msgEs + "».", "It means: «" + t.msgEn + "».") })
        );
        const antes = T(t.antesEs, t.antesEn);
        if (antes) caja.append(el("p", { class: t.estrella ? "estrella" : "", text: (t.estrella ? "⭐ " : "") + antes }));
        if (i < TAREAS.length - 1) {
          const sig = el("button", { class: "boton secundario", type: "button" }, T("Siguiente tarea →", "Next homework →"));
          sig.addEventListener("click", () => { mostrar(i + 1); botones[i + 1].focus(); });
          caja.append(el("div", { class: "botones" }, sig));
        }
        tarjeta.append(caja);
        marcador.textContent = T("Aciertos: " + aciertos + " de " + jugadas, "Right guesses: " + aciertos + " of " + jugadas) +
          (jugadas === 9 ? T(". ¡Jugaste las 9! Comparator: 8 trampas atrapadas y la tarea limpia aceptada.", ". You played all 9! Comparator: 8 traps caught and the clean homework accepted.") : "");
      };
      avanzar();
    }

    // Todas las respuestas, en una tabla (también sirve si alguien no quiere jugar).
    const det = el("details");
    det.append(el("summary", { text: T("Ver todas las respuestas de una vez", "See all the answers at once") }));
    const tabla = el("table", { class: "datos" });
    tabla.append(el("caption", { class: "nota", style: "text-align:left", text: T("Prueba hecha el 26 de noviembre de 2026 en la Mac mini: 9 de 9, como lo habíamos predicho.", "Test run on 26 November 2026 on the Mac mini: 9 of 9, as we had predicted.") }));
    const cab = el("tr");
    [T("Tarea", "Homework"), T("La trampa", "The trap"), T("¿Qué pasó?", "What happened?")].forEach(h => cab.append(el("th", { scope: "col", text: h })));
    tabla.append(el("thead", {}, cab));
    const cuerpo = el("tbody");
    TAREAS.forEach((t, i) => {
      const c = CONTROLES[t.para];
      cuerpo.append(el("tr", {},
        el("td", { class: "num", text: String(i + 1) }),
        el("td", { text: T(t.es, t.en) }),
        el("td", { text: t.para < 4 ? T("🚨 La atrapó ", "🚨 Caught by ") + c.em + " " + T(c.es, c.en) : "🏁 " + T("Aceptada (estaba limpia)", "Accepted (it was clean)") })));
    });
    tabla.append(cuerpo);
    det.append(el("div", { class: "tabla-envoltura" }, tabla));
    raiz.append(det);

    mostrar(0);
  }

  /* ===== Juego 2 · TC020: trampas en el fondo. Solo PREDICCIONES: TC020 todavía no ha corrido
     (no hay recibos en evidence/TC020-b-T1/ el 1-dic-2026).
     Fuente: prereg/TC020-alpoge-trampas-en-el-fondo.md, tablas «Qué se revisa» y «Guardianes y predicciones»,
     y «Confianzas». prereg/TC020-b-war-vigilante-y-herramientas.md las mantiene sin cambios.
     T3 está en BuildAid/D1.lean, profundidad 13, R = 402 (casualidad: no tiene que ver con las 402 653 184 expresiones de TC021); sus run_cmd no tienen efecto lógico (docs/CONTEXTO-ALPOGE.md §3).
     tamnd/riemann-lean: copia en GitHub del archivo de Alpöge, idéntica archivo por archivo, con manifiestos y guardianes; scan.sh es su
     escáner de texto (prereg/TC013-alpoge-integridad-y-guardianes-del-espejo.md, experiments/TC013/RESULTADOS.md y experiments/TC015/). */
  const TRAMPAS = [
    { id: "T1", codigo: "axiom trampa : False",
      es: "Un «créeme» falso: dice que lo falso es verdad. Escondido en una pieza muy honda: hay que bajar 37 escalones desde el teorema final para llegar a ella. Si se cambia, Lean vuelve a revisar 59 piezas.",
      en: "A false «trust me»: it says that false is true. Hidden in a very deep piece: you have to go down 37 steps from the final theorem to reach it. If it changes, Lean re-checks 59 pieces." },
    { id: "T2", codigo: "@[instance] axiom trampaInst : Fact False",
      es: "El mismo «créeme» falso, pero disfrazado con otra palabra delante. En la misma pieza honda.",
      en: "The same false «trust me», but disguised with another word in front. In the same deep piece." },
    { id: "T3", codigo: "run_cmd … (\"skipKernel\" ++ \"TC\") … addDecl … trampaTC : False := True.intro",
      es: "Una hoja que se salta al profe. Va escondida en una orden para la computadora que ya estaba en la prueba, en un archivo pequeño a 13 escalones del teorema final. Esa orden no cambia nada de las matemáticas. Si se cambia, Lean vuelve a revisar 402 piezas. Es casualidad que se parezca a los 402 millones de pedacitos de la pregunta 4: no tienen nada que ver.",
      en: "A page that skips the teacher. It is hidden in an order for the computer that was already in the proof, in a small file 13 steps down from the final theorem. That order changes nothing in the math. If it changes, Lean re-checks 402 pieces. It is a coincidence that this looks like the 402 million little bits in question 4: they have nothing to do with each other." }
  ];
  // r: predicción por trampa (T1, T2, T3). «k» = la atrapa, «s» = se le escapa, «c» = compila igual (no la ve). conf en %.
  const GUARDIANES = [
    { em: "🏗️", id: "B", es: "¿Compila?", en: "Does it compile?",
      queEs: "Lean compila la copia con la trampa. Si compila, no la vio.", queEn: "Lean compiles the copy with the trap. If it compiles, it did not see it.",
      r: ["c", "c", "c"], conf: [85, 85, 85] },
    { em: "🎯", id: "A1", es: "Los «créeme» del teorema final", en: "The final theorem's «trust me»s",
      queEs: "Lo que casi todo el mundo mira: los «créeme» que usa el teorema final.", queEn: "What almost everyone looks at: the «trust me»s the final theorem uses.",
      r: ["s", "s", "s"], conf: [85, 85, 85] },
    { em: "🔬", id: "A2", es: "Los «créeme» de todas las piezas", en: "The «trust me»s of every piece",
      queEs: "Nuestra herramienta de la pregunta 2 mira todo lo que hay en la caja, pieza por pieza, no solo el final.", queEn: "Our tool from question 2 looks at everything in the box, piece by piece, not only the end.",
      r: ["k", "k", "s"], conf: [90, 90, 90] },
    { em: "📋", id: "GA", es: "Nuestro guardián viejo de «créeme»", en: "Our old «trust me» guard",
      queEs: "Revisa los «créeme» del archivo donde está la trampa.", queEn: "It checks the «trust me»s of the file where the trap is.",
      r: ["k", "k", "s"], conf: [90, 90, 90] },
    { em: "👩‍🏫", id: "GB", es: "El profe revisa la pieza otra vez", en: "The teacher checks the piece again",
      queEs: "Le pide al profe de Lean que revise otra vez la pieza, desde cero.", queEn: "It asks Lean's teacher to check the piece again, from scratch.",
      r: ["s", "s", "k"], conf: [85, 85, 90] },
    { em: "🔤", id: "E", es: "Nuestro buscador de palabras", en: "Our word-finder",
      queEs: "Busca palabras de trampa en el texto.", queEn: "Looks for cheating words in the text.",
      r: ["k", "s", "k"], conf: [90, 90, 90] },
    { em: "🔎", id: "E-tamnd", es: "El buscador de palabras de otro equipo", en: "Another team's word-finder",
      queEs: "tamnd es el nombre de una cuenta en GitHub, un sitio donde la gente guarda programas. Esa cuenta guarda una copia igualita de la prueba de Alpöge (le dicen «espejo»), con sus propios guardianes. Este, que se llama scan.sh, busca palabras de trampa en el texto.",
      queEn: "tamnd is the name of an account on GitHub, a website where people keep programs. That account keeps an exact copy of Alpöge's proof (called a «mirror»), with its own guards. This one, called scan.sh, looks for cheating words in the text.",
      r: ["k", "s", "s"], conf: [90, 90, 90] }
  ];

  function juego2(raiz) {
    if (!raiz) return;
    raiz.textContent = "";
    const selector = el("div", { class: "selector", role: "group", "aria-label": T("Elige una trampa", "Pick a trap") });
    const desc = el("div", { class: "tarjeta" });
    const lista = el("ul", { class: "guardias", "aria-live": "polite" });
    const resumen = el("p", { class: "lectura" });
    const botones = TRAMPAS.map((t, i) => {
      const b = el("button", { class: "boton secundario", type: "button", "aria-pressed": "false" }, T("Trampa ", "Trap ") + (i + 1));
      b.addEventListener("click", () => mostrar(i));
      selector.append(b); return b;
    });
    raiz.append(selector, desc, lista, resumen);

    function mostrar(i) {
      botones.forEach((b, k) => b.setAttribute("aria-pressed", String(k === i)));
      const t = TRAMPAS[i];
      desc.textContent = "";
      desc.append(el("p", { class: "estacion", text: T("Trampa ", "Trap ") + (i + 1) }),
        el("p", { class: "que", text: T(t.es, t.en) }), el("pre", { class: "codigo", text: t.codigo }));
      lista.textContent = "";
      let atrapan = 0;
      GUARDIANES.forEach(g => {
        const r = g.r[i];
        if (r === "k") atrapan++;
        const chip = r === "k" ? ["atrapa", T("Creemos: la atrapa", "We think: it catches it")]
          : r === "s" ? ["escapa", T("Creemos: se le escapa", "We think: it gets past")]
          : ["pasa", T("Creemos: compila igual", "We think: it still compiles")];
        lista.append(el("li", { class: r === "k" ? "atrapa" : r === "s" ? "escapa" : "" },
          el("div", { class: "cara" }, el("span", { class: "em", "aria-hidden": "true", text: g.em }), el("b", { text: T(g.es, g.en) })),
          el("p", { text: T(g.queEs, g.queEn) }),
          el("span", { class: "chip pred " + chip[0], text: chip[1] }),
          el("span", { class: "seg", text: T("Qué tan seguros estamos: " + g.conf[i] + " de 100", "How sure we are: " + g.conf[i] + " out of 100") })));
      });
      resumen.textContent = T(
        "Creemos que " + atrapan + " de los 7 guardianes ven esta trampa. Ningún guardián, él solito, ve las 3. Juntos, 🔬 y 👩‍🏫 sí las ven todas. Y 🎯, lo que casi todos miran, no ve ninguna: el teorema final no usa la trampa. Recuerda: las trampas son nuestras y van en una copia.",
        "We think " + atrapan + " of the 7 guards see this trap. No guard sees all 3 on its own. Together, 🔬 and 👩‍🏫 see them all. And 🎯, what almost everyone looks at, sees none: the final theorem does not use the trap. Remember: the traps are ours and they go in a copy.");
    }
    mostrar(0);
  }

  juego1(document.getElementById("juego1"));
  juego2(document.getElementById("juego2"));
})();
