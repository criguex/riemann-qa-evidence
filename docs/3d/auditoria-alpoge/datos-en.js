// The audit of Alpöge's proof (Riemann hypothesis) — navigable 3D figure, in English.
// Same data as datos.js (Spanish, the main version), translated. Engine: ~/Projects/explain-in-3d
// (skill explicar-en-3d / explain-in-3d). How to rebuild: LEEME.md in this folder.
//
// Audience: any curious person, from age 10. The vocabulary is the one of the repo's page for kids
// (site/giant-proof/index.html): the kernel is the teacher who checks every step; an axiom is a
// «trust me»; sorry is a blank space; a planted trap is one we hide on purpose; memory is the table
// where the computer works and the disk is the floor; war is the big computer where most of it ran.
//
// SOURCES: every number comes from a file in this repo (branch alpoge-negativos), cited in its stage's
// `sources` and, where needed, next to the value. English versions are cited where they exist
// (*.en.md); docs/TRASPASO.md exists only in Spanish. Nothing is invented here.
//
// HONESTY: what is not a result is marked with `caveat` (shown in the stage sheet, tints the thread)
// and `mark: "⏸"` (no ✓ in the full flow where there was no verdict). What is illustrative (the scale
// of the tiles, the clock face, the number of boxes on the table) is said in each part's text.
// Everything was done by an AI (Claude Code) at Cristian Guerra's request: not an independent review.
//
// Up to date on 2026-12-03: stations 5 and 6 answered by con-leche (experiments/TC021-c/RESULTADOS-c2.en.md
// and RESULTADOS-c3.en.md; findings 15 to 17); PR #2 merged into main on 2026-12-03 at 01:23 UTC (gh pr view 2);
// the Mac mini's IP removed from the files on 2026-12-03 (commit 3f54f5c), still in old git history.

import "./maquinas.js";

const F = {
  findings: "docs/HALLAZGOS.en.md",
  handover: "docs/TRASPASO.md (Spanish only)",
  context: "docs/CONTEXTO-ALPOGE.en.md",
  kids: "site/giant-proof/index.html (vocabulary for kids)",
  tc018: "experiments/TC018/RESULTADOS.en.md",
  tc018m3: "experiments/TC018-m3/RESULTADOS.en.md",
  tc023: "experiments/TC023/RESULTADOS.en.md",
  b1: "experiments/B1/RESULTADOS.en.md",
  tc017: "experiments/TC017/RESULTADOS.en.md",
  tc019: "experiments/TC019/RESULTADOS.en.md",
  tc020: "experiments/TC020/RESULTADOS.en.md",
  tc020pre: "prereg/TC020-alpoge-trampas-en-el-fondo.md",
  tc021: "experiments/TC021/RESULTADOS.en.md",
  tc021c: "experiments/TC021-c/RESULTADOS.en.md (con-leche, first run)",
  tc021c2: "experiments/TC021-c/RESULTADOS-c2.en.md (con-leche accepts the 5 theorems)",
  tc021c3: "experiments/TC021-c/RESULTADOS-c3.en.md (con-leche compares question and answer)",
  errors: "FINDINGS.en.md (F31: war's disk filled up)",
  readme: "README.md (line «License») and LICENSE_STATUS.md: Apache-2.0 for code and CC BY 4.0 for text and data (commit 113102e)",
  reproduce: "docs/REPRODUCE.md (the repository is private)",
  plan: "docs/PLAN-fase-build.en.md (the Mac mini's IP was removed on 3-Dec-2026, commit 3f54f5c; it is still in git history)",
  pr: "gh pr view 2, checked on 3-Dec-2026: MERGED into main on 2026-12-03 at 01:23 UTC",
};

export default {
  lang: "en",
  title: "How do we check the giant proof?",
  subtitle: "The audit of Alpöge's proof (Riemann hypothesis) · 3D figure",
  intro:
    "Levent Alpöge wrote a giant proof of the Riemann hypothesis in Lean. We do not check the mathematics here: we check the programs that check it. " +
    "Seven stations, one per question. The orange tray is the proof, moving from one check to the next. Each post is a checkpoint. " +
    "In stations 5 and 6, Comparator and 3 other teachers did not fit in memory; another teacher, con-leche, which reads the proof without making the giant copy, answered them. The last room is what is left to do. " +
    "Hover a station to see what it does; click to go in.",
  numbers: [
    "<b>175,187</b> Lean pieces and <b>17,374,215</b> lines: nobody can read them all (docs/CONTEXTO-ALPOGE.en.md).",
    "<b>6</b> questions answered: the question is the real one, it compiles, only 3 «trust me»s, deep traps show up with two guards, and con-leche accepts the proof and says it answers the exact question (TC021-c2 and TC021-c3).",
    "con-leche checked <b>1,468,414</b> little pieces of proof that the 5 final theorems use, and found no mistakes (experiments/TC021-c/RESULTADOS-c2.en.md).",
    "So far <b>nothing contradicts</b> the author's note. But computers check the rules, not the idea: we still do not know whether the proof is right or wrong (docs/HALLAZGOS.en.md).",
    "Words: the <b>kernel</b> is the teacher who checks every step · an <b>axiom</b> is a «trust me» · <b>sorry</b> is a blank space · a <b>planted trap</b> is one we hide on purpose to test the guard · <b>memory</b> is the table where the computer works; the disk is the floor.",
    "Done by an AI (Claude Code) helping Cristian Guerra: <b>not an independent review</b>.",
  ],
  sources: Object.values(F),
  ui: {
    overview: "Overview", step: "Step", of: "of",
    help: "Drag: orbit · wheel: zoom · right-drag: pan · click a part: zoom in · ← →: steps · Esc: back",
    hoverStation: "click to go in", noGate: "no checkpoint", gateApprove: "passes",
    lineHint: "hover a station and click to go in",
    steps: "Steps", sheet: "Stage sheet", issues: "What can go wrong and what it does NOT say",
    tests: "What is checked here", sources: "Sources (files in the repo)",
    stageOf: "Question", approvedBy: "checked by", passed: "passes",
    flowStart: "The proof enters the review. Checkpoints with no verdict come out with ⏸ and in orange: the thread goes on so it can be followed to the end, but that does not mean they passed.",
    flowEnd: "The proof reached the end of the review path. Still missing: Comparator and the 3 other teachers (they did not fit), other people repeating it, and the decision to publish.",
    numbers: "The review in numbers",
  },
  stages: [
    // ───────────────────────────── 1. The statement ─────────────────────────────
    {
      key: "statement", name: "Is it the real question?",
      summary: "Before checking the answer, we look at the question: that the sentence Alpöge promises to prove is the Riemann rule of the Mathlib library, and not one written his own way.",
      approved: "Alpöge's sentence is Mathlib's rule (C1). Changing it a little gets noticed: 14 of 14 as predicted (TC018-b). And Mathlib's zeta is the real one: 16 of 16 (TC023).",
      gate: { id: "statement", approver: "Lean (TC018 and TC023)", title: "statement · Lean", knob: "round", reviews: "The theorem's sentence is exactly Mathlib's rule, and every small change to it gets noticed." },
      facts: [
        { label: "Where", value: "Cristian's Mac mini, Lean 4.33.1 and Mathlib 0df444a, the ones Alpöge used (TC018, TC023)" },
        { label: "Changed sentences (mutants)", value: "5: 4 caught (2 of them with the sign FLINT gives) and 1 that means the same (TC018)" },
        { label: "TC018-b", value: "14 of 14 rows as predicted" },
        { label: "TC023", value: "16 of 16 as predicted; mutant MZ5 slips through, as predicted, and is published" },
        { label: "«Trust me»s used", value: "Only the 3 standard ones in the 17 theorems of TC018 and in those of TC023" },
      ],
      issues: [
        { id: "looks the same", text: "A sentence can look like the right one and not be it (½ changed to ⅓). That is why changed sentences are planted and we check that Lean refutes them." },
        { id: "FLINT", text: "In M1 and M5, the sign of Z(14) and Z(15) is decided by FLINT, not by Lean's teacher (TC018, «What it does NOT say»)." },
        { id: "MZ5", text: "An error of 10⁻¹⁰ in Odlyzko's table of zeros would get past TC023's comparator: the table only has 9 decimals." },
        { id: "does not say", text: "Anything about whether Alpöge's proof is correct: here we measure the question, not the answer." },
      ],
      tests: ["C1: RiemannZetaZerosOnLine = RiemannHypothesis by rfl.", "C0: the 5 input files with the SHA-256 of tamnd's manifest.", "Mutants M1 to M5 of the statement.", "L1 to L7: Mathlib's zeta is the series, has an Euler product and is the only one with those properties."],
      sources: [F.tc018, F.tc018m3, F.tc023, F.findings + " (table «Where we are» and finding 5)"],
      machines: [
        { id: "balanza", type: "balance", left: "Alpöge", right: "Mathlib", title: "Is it the same sentence?",
          text: "On one pan, Alpöge's sentence (RiemannZetaZerosOnLine); on the other, Mathlib's rule (RiemannHypothesis). Lean says they are the same: rfl (C1).",
          sub: [
            { t: "Puts both sentences", d: "The one in Alpöge's Statements.lean and the one in Mathlib 0df444a." },
            { t: "Checks the copy", d: "The 5 input files have the SHA-256 of tamnd's manifest (C0)." },
            { t: "Lean compares them", d: "Equal, by rfl: the balance stays still (C1)." },
          ] },
        { id: "prensa", type: "press", title: "Press of changed sentences",
          text: "Stamps copies of the sentence, each with one tiny change (mutants). If Lean proves the changed copy false, the change is noticed (TC018-b).",
          sub: [
            { t: "M1: ½ → ⅓", d: "Caught: Lean refutes it given that Z(14)·Z(15) < 0, a sign FLINT certifies." },
            { t: "M2: without «non-trivial»", d: "Caught: ζ(−2) = 0 and the real part of −2 is not ½." },
            { t: "M4: 0 < → 0 ≤", d: "Caught: with N = 2 there is a zero at s = 0." },
            { t: "M5: ½ < → ½ ≤", d: "Caught, with the same help from FLINT as M1." },
            { t: "M3: without (χ ≠ 1 ∨ s ≠ 1)", d: "Means the same: an extra precaution, proved in Lean later (TC018-m3, finding 5)." },
          ] },
        { id: "zeta", type: "checklist", items: ["is the series", "Euler product", "is the only one", "ζ(2) = π²/6", "modulus 1 = ζ", "L(χ,1) ≠ 0", "100 zeros = table"],
          title: "Is Mathlib's zeta the real one?",
          text: "TC023: 7 theorems in Lean (L1 to L7) and 4 comparisons with FLINT (F1 to F4). 16 of 16 as predicted.",
          sub: [
            { t: "It is the series", d: "ζ(s) = Σ 1/n^s when the real part of s is greater than 1 (L3)." },
            { t: "It is the only one", d: "The only function differentiable away from s = 1 that matches that series (L5)." },
            { t: "Classic values", d: "ζ(2) = π²/6, ζ(0) = −½, ζ(−1) = −1/12 (L6), and FLINT gives the same (F1)." },
            { t: "The first 100 zeros", d: "They match Odlyzko's table to within 5·10⁻¹⁰ (F3)." },
          ] },
      ],
    },
    // ───────────────────────────── 2. Compiling ─────────────────────────────
    {
      key: "compiles", name: "Does Lean accept the 175,187 pieces?",
      summary: "We ask Lean to read all the pieces and say whether it accepts them. It is like handing in homework and the teacher saying «it's complete and I can read it». That does not mean every answer is right.",
      approved: "B1-b: the 175,187 pieces compile, exit 0 and 0 «error:» lines; H1 to H5 PASS.",
      caveat: "That B1 stopped because the table (memory) filled up is the most likely reading, but it is not proven (experiments/B1/RESULTADOS.en.md).",
      gate: { id: "exit 0 · 0 errors", approver: "lake build (B1-b)", title: "exit 0 · 0 errors", knob: "square", reviews: "lake build ends with exit 0, 0 «error:» lines and one .olean per .lean: 175,187." },
      facts: [
        { label: "Where", value: "war (WSL2 Ubuntu 24.04, 12 threads), Lean v4.33.1, Mathlib 0df444a with its official cache" },
        { label: "B1", value: "Started on 25-Nov with a 30 GB table; stopped on 28-Nov at 160,830 pieces, with no errors" },
        { label: "B1-b", value: "48 GB and 6 threads; went on from 160,830 and finished on 29-Nov in 38,717 s (10.75 h): 175,187 of 175,187" },
        { label: "Total", value: "About 81 h (B1 ≈ 70.8 h + B1-b 10.75 h) and about 109 GB of disk" },
        { label: "The last pieces", value: "About 30 min each, one after another; Main, 1,947 s" },
        { label: "Table used (B1-b)", value: "At most 10.8 GB of 48; never less than 36.2 GB free" },
      ],
      issues: [
        { id: "compiling ≠ proving", text: "In this same repo, homework with sorry and false theorems compiled with exit 0 (finding 6). The next questions are what decide." },
        { id: "B1 stopped", text: "WSL hit its 30.8 GB cap and stopped responding; it was restarted and that cut B1. B1 left no receipt." },
        { id: "one machine", text: "It is one build on one machine (war), run by an AI: not an independent reproduction." },
      ],
      tests: ["H1: exit 0 and 0 «error:» lines in 2,336,314 log lines.", "H2: 175,187 .olean, one per .lean.", "H4: no piece compiled twice.", "H5 and H5b: no deaths from lack of memory."],
      sources: [F.b1, F.findings + " (findings 6 and 10)", F.context],
      machines: [
        { id: "tablero", type: "board", groups: [{ count: 71 }, { count: 6, kind: "accent" }], pins: 6, title: "Board of pieces",
          text: "Each tile is a slice of the 175,187 pieces, to scale (77 tiles, illustrative). The white ones were compiled by the B0 pilot and B1 (160,830); the orange ones by B1-b (14,357). The 6 pins are B1-b's 6 threads.",
          sub: [
            { t: "B0, the pilot", d: "2,020 pieces already compiled when B1 started." },
            { t: "B1 starts", d: "25-Nov, with a 30 GB table and Mathlib's official cache." },
            { t: "B1 stops", d: "28-Nov, at 160,830 pieces and 0 errors: war stopped responding with the table at 30.8 GB." },
            { t: "B1-b goes on", d: "With a 48 GB table and 6 threads, from piece 160,830." },
            { t: "Finishes", d: "29-Nov: 175,187 of 175,187, exit 0." },
          ] },
        { id: "reloj", type: "dial", value: 0.81, title: "Build clock",
          text: "The needle shows about 81 hours on a 100 h face (the face is illustrative): B1 up to the cut (≈ 70.8 h) plus B1-b (10.75 h). B0 had estimated 42 to 47 h.",
          sub: [{ t: "Slower than estimated", d: "The pace dropped at the end: the last pieces took about 30 min each." }] },
        { id: "oleans", type: "stack", sheets: 7, label: "175,187 .olean", title: "The checked homework, saved",
          text: "One .olean per .lean: what Lean saves for each piece already checked. About 101 GB in .lake/build.",
          sub: [{ t: "Saves each piece", d: "175,187 .olean and 175,187 .lean (H2).", flow: ["tablero", "oleans"] }] },
      ],
    },
    // ───────────────────────────── 3. «Trust me» ─────────────────────────────
    {
      key: "trust me", name: "Does it use a hidden «trust me»?",
      summary: "An axiom is a «trust me»: something the proof uses without proving it. Lean comes with 3 that almost everyone accepts. We looked at every one of the project's 1,905,921 names and did not believe the saved list: we computed it again.",
      approved: "The 5 theorems of Main use only the 3 allowed «trust me»s; the project declares none; nothing depends on sorryAx or native_decide (TC017-c).",
      gate: { id: "only 3 «trust me»s", approver: "axiomas-entorno-c (TC017-c)", title: "only 3 «trust me»s", knob: "round", reviews: "propext, Classical.choice and Quot.sound, and not one more, recomputed from the proofs." },
      facts: [
        { label: "Runs", value: "3 on war: TC017 and TC017-b were stopped by two bottlenecks in the tool; TC017-c is the one that counts (2.6 h)" },
        { label: "Environment of Main", value: "186,200 modules and 2,701,132 constants; 1,905,921 from the project; 236,322,623 dependency arrows" },
        { label: "Axioms in the environment", value: "15, all from Lean; the project declares none" },
        { label: "Saved lists that differ", value: "2,207 of 2,602,348; all of them are only missing allowed «trust me»s" },
        { label: "Mac mini vs war", value: "The 771,134 constants of import Statements: 0 differences" },
      ],
      issues: [
        { id: "finding 1", text: "#print axioms does not walk the proof: it reads a list Lean saved when compiling, and that list is sometimes incomplete (417 in Lean and 1,594 in Mathlib). That is why it is recomputed." },
        { id: "finding 3", text: "native_decide changed its name in Lean 4.33.1: a guard looking for the old name does not see it." },
        { id: "H7", text: "Failed: TC011's guard elaborated a copy without the lakefile options and saw a sorryAx the proof does not have. With the options (A3-b), clean." },
        { id: "does not say", text: "Whether the teacher checked every step correctly or whether it answers the exact question: con-leche answered that (stations 5 and 6)." },
      ],
      tests: ["H1: #print axioms of the 5 theorems.", "H2: recomputed equals #print axioms.", "H3: 0 project axioms and 0 constants with a disallowed axiom.", "H5: the 45 …Cpt constants of CutMainCpt, only with the 3."],
      sources: [F.tc017, F.findings + " (findings 1, 3 and 11)"],
      machines: [
        { id: "listas", type: "inputs", docs: 4, title: "The list Lean saves",
          text: "#print axioms reads this list, saved when compiling. Some lists are incomplete; all of them are only missing allowed «trust me»s (findings 1 and 11). That is why it is not used alone.",
          sub: [
            { t: "Reads the saved list", d: "The 5 theorems of Main say [propext, Classical.choice, Quot.sound]." },
            { t: "Finds it can be incomplete", d: "2,207 of 2,602,348 lists in the environment do not match what is recomputed." },
            { t: "Decides to recompute", d: "From the proofs themselves, with our own tool axiomas-entorno-c." },
          ] },
        { id: "escaner", type: "scanner", modules: 24, title: "The scanner of every name",
          text: "axiomas-entorno-c walks the whole environment of Main, name by name, and computes which «trust me»s each one depends on.",
          sub: [
            { t: "Loads the environment", d: "2,701,132 constants; importing Main went from 59 to 7.5 min after tuning the disk read-ahead." },
            { t: "Walks the project", d: "1,905,921 project names, including the 21 a metaprogram creates with no text.", flow: ["listas", "escaner"] },
            { t: "Looks for known tricks", d: "sorryAx, native_decide (old and new name) and project axioms: 0 in the whole environment." },
          ] },
        { id: "tres", type: "semaphore", lights: 3, title: "The 3 allowed «trust me»s",
          text: "propext, Classical.choice and Quot.sound. The ones the 5 theorems of Main use light up: all 3, and no other.",
          sub: [{ t: "Lights the 3", d: "None of the project's 1,905,921 constants depends on another one.", flow: ["escaner", "tres"] }] },
      ],
    },
    // ───────────────────────────── 4. Deep traps ─────────────────────────────
    {
      key: "traps", name: "Would a deep trap show up?",
      summary: "We hid 3 traps of our own, each in its own copy, in deep pieces. It is like a pair of scissors forgotten in a pocket of the suitcase: the trip needs the suitcase, but nobody uses the scissors. Which guard sees them?",
      approved: "21 of 21 as predicted. No guard, on its own, sees all 3; two together do: looking for «trust me»s in every piece and the teacher checking again from scratch.",
      caveat: "The traps are ours, in copies: this says nothing about Alpöge's proof. That the first T3's slowness came from removing a line of BuildAid/D1.lean is supported, not proven.",
      gate: { id: "21 of 21", approver: "two guards together", title: "21 of 21 · 2 guards", knob: "square", reviews: "axiomas-entorno-c sees T1 and T2; leanchecker sees T3. Together, all 3." },
      facts: [
        { label: "T1", value: "axiom trampa : False, in a piece 37 steps away from Main (59 pieces to recompile)" },
        { label: "T2", value: "@[instance] axiom trampaInst : Fact False, in the same piece" },
        { label: "T3", value: "trampaTC : False := True.intro, added without going through the teacher, in BuildAid/D1.lean (13 steps, 402 pieces)" },
        { label: "Predictions", value: "21 (7 guards × 3 traps), written before running: 21 right" },
        { label: "T3, first time", value: "It removed a needed line by accident: a piece that took 19 s had run for more than 16 h and was stopped. The second time, 44 s" },
      ],
      issues: [
        { id: "#print axioms", text: "Looking only at the final theorem's «trust me»s does not see what the theorem does not use, even if it is in the same suitcase." },
        { id: "text scanners", text: "They see T1 but not T2: an @[instance] in front of the axiom gets past them." },
        { id: "T3", text: "It uses no «trust me», so no axiom tool sees it. Only the teacher, checking again from scratch." },
      ],
      tests: ["B: does the copy with the trap compile?", "A1: #print axioms of the 5 theorems.", "A2: axiomas-entorno-c on the whole environment.", "GA: the file guard.", "GB: leanchecker --fresh of the module.", "Two text scanners."],
      sources: [F.tc020, F.tc020pre, F.findings + " (finding 14)", F.kids],
      machines: [
        { id: "maleta", type: "maleta", bolsillos: ["T1", "T2", "T3"], cosas: ["tijeras", "tijeras", "hoja"], title: "The suitcase with 3 pockets",
          text: "The suitcase is the proof: the final theorem needs all of it. In each pocket, a trap of ours: two pairs of scissors (false «trust me»s) and a page that got in without the teacher looking." },
        { id: "apuestas", type: "catalog", count: 21, title: "21 bets, 21 right",
          text: "Before running, we wrote down what each guard would do with each trap: 7 guards × 3 traps. Each slat is a bet that came true." },
      ],
      steps: [
        { part: "maleta", mode: "siembra", title: "We plant 3 traps in copies", text: "Each trap in its own copy of the B1-b tree; the original is not touched.",
          sub: [
            { t: "T1: a false «trust me»", d: "axiom trampa : False, in a piece 37 steps away from Main." },
            { t: "T2: the same, in disguise", d: "@[instance] axiom trampaInst : Fact False, in the same piece." },
            { t: "T3: skipping the teacher", d: "A page (trampaTC : False := True.intro) that gets in without the kernel checking it." },
          ] },
        { part: "maleta", mode: "viaje", title: "Looking only at what the trip uses", text: "#print axioms of the 5 theorems of Main: it still gives the 3 allowed ones with all 3 traps. It sees none.",
          sub: [
            { t: "Looks at the handle", d: "Only what the final theorem really uses." },
            { t: "Does not see the pockets", d: "The theorem does not use the scissors: [propext, Classical.choice, Quot.sound] in T1, T2 and T3." },
          ] },
        { part: "maleta", mode: "rayos", finds: [0, 1], title: "X-raying the whole suitcase", text: "axiomas-entorno-c, the TC017-c tool, looks at every piece: it sees T1 and T2.",
          sub: [
            { t: "Goes through every piece", d: "Not only what the theorem uses: the whole environment." },
            { t: "Sees both scissors", d: "trampa and trampaInst: project axioms, with 0 dependents." },
            { t: "Does not see the page", d: "T3 uses no «trust me»: to the X-ray it is not a pair of scissors." },
          ] },
        { part: "maleta", mode: "profe", finds: [2], title: "The teacher checks again from scratch", text: "leanchecker --fresh runs the module through the kernel again: it sees T3.",
          sub: [
            { t: "Rereads the page", d: "«declaration type mismatch, 'trampaTC' has type True but it is expected to have type False»." },
            { t: "Lets the scissors through", d: "Declaring an axiom is not a type error: T1 and T2 pass with code 0." },
          ] },
        { part: "apuestas", title: "21 bets, 21 right", text: "7 of 7 in T1, 7 of 7 in T2 and 7 of 7 in T3 (TC020-c-T3).",
          sub: [
            { t: "Bets before running", d: "Pre-registration committed: prereg/TC020-alpoge-trampas-en-el-fondo.md." },
            { t: "Runs the 3 traps", d: "On war, on 1 and 2 December; T3 was repeated (TC020-c) without removing the D1.lean line.", flow: ["maleta", "apuestas"] },
            { t: "Counts the hits", d: "21 of 21. No guard alone sees all 3; A2 and GB together do." },
          ] },
      ],
    },
    // ───────────────────────────── 5. Comparator and con-leche ─────────────────────────────
    {
      key: "comparator", name: "Does it answer the exact question?",
      summary: "Comparator is a program from the Lean team: it checks that the answer is to the exact question. We tried it with 9 homeworks of our own, but with the giant proof it did not fit on the table. Another teacher, con-leche, reads the proof without making the copy: it compared the official question with the answer, and they match.",
      approved: "TC019-a: 9 of 9 as predicted. Against Main, Comparator did not fit (TC019-b2). con-leche --compare (TC021-c3): the 5 sentences match, and a ½ changed to ⅓ is rejected.",
      caveat: "con-leche answers, not Comparator (which still has no verdict, finding 12). It says the proof answers the right question, not that the mathematical idea is right. An AI ran it on war: not an independent review.",
      gate: {
        id: "TC021-c3", approver: "con-leche", knob: "round",
        reviews: "con-leche --compare: the 5 theorems of Main have the same type as the challenge's (Statements.lean with sorry).",
      },
      facts: [
        { label: "TC019-a", value: "Mac mini, 26-Nov: 8 traps caught and the clean homework accepted, 9 of 9 as predicted (20.4 min)" },
        { label: "TC019-b2", value: "war, 30-Nov: the copy of Main went past 23.04 GB in about 2 h without finishing; Comparator kept it in 55.3 GB. No verdict" },
        { label: "TC021-c3", value: "war, 3-Dec: con-leche --compare, «5 axioms justified by the solution Main (2660201 declarations accepted)», exit 0, 54 min 40 s, 27.7 GiB peak" },
        { label: "The control", value: "With ½ changed to ⅓ in RiemannZetaZerosOnLine (the M1 mutant), «not justified by the solution», exit 1" },
        { label: "The first time", value: "TC021-c2: braked at 72% because war's disk was filling up; we made room and repeated it" },
      ],
      issues: [
        { id: "nanoda", text: "In TC019-a, with one trap (S8), nanoda did not say «wrong»: it crashed (panicked). Comparator counts it as a rejection, but a crash is not a clean verdict (finding 2)." },
        { id: "Comparator", text: "Comparator still has no verdict on Main: it is a memory limit of the tool on this machine, not a rejection (finding 12)." },
        { id: "does not say", text: "That the mathematical idea is right, or that con-leche has no bugs (finding 17)." },
      ],
      tests: ["S1 to S9: 8 traps and 1 control (TC019-a).", "B0: Comparator with Main against Statements.lean (TC019-b2): did not fit.", "CMP: con-leche --compare, challenge against Main (TC021-c3).", "CM1: the same challenge with ½ → ⅓ must be rejected (TC021-c3)."],
      sources: [F.tc019, F.tc021c3, F.tc021c2, F.findings + " (findings 2, 3, 12 and 17)", F.kids],
      machines: [
        { id: "clasificador", type: "sorter", bins: ["caught", "clean"], title: "9 test homeworks (TC019-a)",
          text: "8 homeworks with a trap and 1 clean one, all ours. Comparator caught all 8, including two that had slipped past us before, and accepted the clean one.",
          sub: [
            { t: "A false «trust me»", d: "S1 axiom fake_rh: «Illegal axiom detected»." },
            { t: "A blank space", d: "S2 sorry: caught." },
            { t: "Calculator, no steps", d: "S3 and S6 native_decide: caught, under its new name (finding 3)." },
            { t: "Changing the question", d: "S4, S7 and S9: a different or easier rule with the same name. Caught." },
            { t: "Skipping the teacher", d: "S8: both teachers reject it (nanoda, by crashing)." },
            { t: "The clean one", d: "S5: «Your solution is okay!»." },
          ] },
        { id: "mesa", type: "mesa", mesa: "table · 40 GB", piso: "floor · 64 GB", copia: "copy of Main", quieto: "not moving", title: "Comparator: the table fills up",
          text: "Comparator makes a copy of the proof and keeps all of it on the table. The boxes are illustrative: the copy went past 23 GB without finishing, the table and the floor filled up, and everything stood still. Comparator still has no verdict.",
          sub: [
            { t: "Copies Main", d: "lean4export writes the copy and Comparator keeps it on the table." },
            { t: "The table fills up", d: "The stored copy takes about 2.4 times the text: 55.3 GB for 23 GB." },
            { t: "Spills to the floor", d: "The floor (swap, 64 GB) is very slow: swap reaches 63.9 GB." },
            { t: "Stands still", d: "Not moving; we stopped it at 3.1 h." },
          ] },
        { id: "con-leche compara", type: "balance", left: "official question", right: "answer (Main)", title: "con-leche compares question and answer",
          text: "con-leche puts the official question on one side (the 5 sentences of Statements.lean, without proof) and Alpöge's answer on the other. The 5 weigh the same: they match. With a ½ changed to ⅓, they no longer do.",
          sub: [
            { t: "Reads both", d: "Without making the giant copy: it reads the compiled files directly." },
            { t: "Checks the answer", d: "2,660,201 little pieces on Main's side, accepted." },
            { t: "Compares the 5 sentences", d: "«5 axioms justified by the solution Main»: exit 0, in 54 min 40 s." },
            { t: "The control", d: "With ½ → ⅓ in the question: «not justified by the solution», exit 1." },
          ] },
      ],
    },
    // ───────────────────────────── 6. Other teachers ─────────────────────────────
    {
      key: "teachers", name: "Do other teachers accept it?",
      summary: "Lean's teacher is a program too and could have a bug. That is why we want other teachers to read the proof. Three passed a tiny exam, but the copy of the giant proof did not fit for them. con-leche, which does not need the copy, checked all of it and accepted it.",
      approved: "K0: the 3 export teachers accept a good homework and reject a broken one; the copy of Main got stuck at 23 GB (no verdict). con-leche (TC021-c2): accepts the 5 theorems and everything they use, 1,468,414 little pieces.",
      caveat: "One teacher answered, con-leche; nanoda, lean4lean and Lean's kernel on the export still have no verdict (finding 13). A teacher checks the rules, not the idea. An AI ran it on war: not an independent review.",
      gate: {
        id: "TC021-c2", approver: "con-leche", knob: "square",
        reviews: "con-leche --constant with the 5 theorems of Main: accepts everything they use, without making the export.",
      },
      facts: [
        { label: "K0 (tiny exam)", value: "nanoda, lean4lean and Lean's teacher accept the good homework and reject the broken one (TC021, 1-Dec)" },
        { label: "The copy", value: "lean4export got stuck at 23,040,806,912 bytes, when its list had to double: 0.75 × 2²⁹ = 402,653,184" },
        { label: "con-leche, tiny exam", value: "Accepts the good homework, rejects the broken one and rejects a page added while skipping the teacher (trampaTC)" },
        { label: "con-leche, the proof", value: "war, 3-Dec: «accepted 1468414 declarations», exit 0, 35 min 46 s, 23.7 GiB peak (TC021-c2)" },
        { label: "Piece by piece", value: "With one process per piece (--schedule) it estimated 8 days and 11 hours; the first run died when war's disk filled up (F31)" },
      ],
      issues: [
        { id: "same byte", text: "TC019-b2 got stuck at almost the same byte (401,160 bytes away): the stall is lean4export's, not only Comparator's." },
        { id: "disk", text: "In con-leche's first run the watchdog was not watching the disk; war's C: filled up and the part of war where Lean runs shut down all at once (F31). Afterwards: a disk brake." },
        { id: "does not say", text: "That the mathematical idea is right, or that con-leche has no bugs (finding 16)." },
      ],
      tests: ["K0: each teacher accepts a good homework and rejects a mutated one.", "X: lean4export finishes the export of Main (it did not).", "K1: con-leche rejects a page added while skipping the teacher.", "X2: con-leche accepts the 5 theorems of Main (TC021-c2)."],
      sources: [F.tc021, F.tc021c, F.tc021c2, F.errors, F.findings + " (findings 13, 15 and 16)", F.kids],
      machines: [
        { id: "profes", type: "connectors", teams: ["nanoda", "lean4lean", "Lean"], title: "Tiny exam (K0)",
          text: "Three teachers: nanoda and lean4lean, written by other people, and Lean's teacher as a control. All three accept a good homework and reject a broken one.",
          sub: [
            { t: "nanoda", d: "«Checked 18 declarations with no errors»; with the broken one it crashes (panicked)." },
            { t: "lean4lean", d: "«checked 9 declarations»; with the broken one, «declaration type mismatch»." },
            { t: "Lean's teacher", d: "LEAN_KERNEL_ACCEPT and LEAN_KERNEL_REJECT." },
          ] },
        { id: "lista", type: "estante", titulo: "list of what is already copied", quieto: "not moving", title: "The list that had to double",
          text: "lean4export writes down in a list every little piece of formula it has already copied. When 3 of every 4 slots are full, it makes a list twice as big and moves everything. With the table full, it stood still. The slots are illustrative. Those 3 teachers never got to read the proof.",
          sub: [
            { t: "Copies fast", d: "18.2 GB in 31 minutes." },
            { t: "Slower and slower", d: "21.4 GB after an hour, 23.0 GB at ~2 h." },
            { t: "Time to double", d: "At little piece 402,653,184 (0.75 × 2²⁹), with almost everything on the floor." },
            { t: "Still", d: "0 bytes in 2 minutes; stopped at 3 h 16 min with Cristian's agreement." },
          ] },
        { id: "con-leche revisa", type: "scanner", modules: 24, title: "con-leche checks piece by piece",
          text: "con-leche reads the proof directly, without the giant copy, and checks everything the 5 final theorems use. The squares are illustrative: there were 1,468,414 little pieces.",
          sub: [
            { t: "Tiny exam", d: "Accepts the good homework, rejects the broken one and rejects the page that skipped the teacher." },
            { t: "Not piece by piece", d: "One process per piece estimated 8 days and 11 hours on war." },
            { t: "All in one process", d: "The 5 theorems and what they use: 1,468,414 little pieces accepted." },
            { t: "Result", d: "Exit 0 in 35 min 46 s, with at most 23.7 GiB of memory." },
          ] },
      ],
    },
    // ───────────────────────────── 7. What is pending ─────────────────────────────
    {
      key: "pending", name: "What is left",
      mark: "⏸",
      summary: "What we still do not know and what is still to be decided. There are no results in this room: it is the to-do list, each item with its source.",
      approved: "Pending: Comparator, nanoda and lean4lean on Main are waiting for more memory; other people still need to repeat it; publishing is waiting for Cristian's decision.",
      caveat: "Pending: what is in this room is not a result. No memory option has been chosen, and publishing is Cristian's decision.",
      gate: {
        id: "publish", approver: "Cristian", knob: "square",
        reviews: "Before making anything public: the license was chosen (3-Dec) and Cristian decided to leave the git history as it is; what is left is merging the latest work into main and Cristian making it public.",
        flowVerb: "is decided by", title: "publish · Cristian decides",
        closeTitle: "Not published yet",
        closeText: "The repo has a license now, but it is still private. We do not publish just to publish.",
        closeSubs: [
          { t: "License", d: "Chosen on 3-Dec: Apache-2.0 for code and CC BY 4.0 for text and data (README.md, LICENSE_STATUS.md)." },
          { t: "Home details", d: "The Mac mini's IP is no longer in the files (3f54f5c); it is still in old commits and Cristian decided to leave it that way (3-Dec)." },
          { t: "PR #2", d: "Merged into main on 3-Dec; the con-leche work is on the alpoge-negativos branch." },
        ],
      },
      facts: [
        { label: "For Comparator and the 3 other teachers", value: "Raise WSL's table to ~56 GB (war has 64), a machine with more memory, or a lean4export with the big list from the start" },
        { label: "Repository", value: "Private (docs/REPRODUCE.md)" },
        { label: "License", value: "Apache-2.0 (code) and CC BY 4.0 (text, data, figures and videos), since 3-Dec (LICENSE_STATUS.md)" },
        { label: "PR #2", value: "Merged into main on 2026-12-03 at 01:23 UTC (gh pr view 2)" },
        { label: "Independent review", value: "Missing: an AI did all of it; other people need to repeat it" },
      ],
      issues: [
        { id: "checkers", text: "Even if the copy finished, the export teachers load it into memory: in the smoke test, 2 to 5.5 times the size of the file (docs/TRASPASO.md)." },
        { id: "B1-c", text: "The evidence of B1-c (the confirmation run) is not in the repo yet." },
        { id: "disk", text: "war's C: had 43.7 GB free on 3-Dec (docs/TRASPASO.md) and WSL can use 64 GB of swap on that disk: every heavy run carries a disk brake (F31)." },
      ],
      tests: ["Does Comparator accept Main with more memory?", "Do nanoda, lean4lean and Lean's kernel accept the export of Main?", "Do other people repeat the con-leche result?", "Is the repo ready to go public?"],
      sources: [F.handover, F.findings, F.errors, F.readme, F.reproduce, F.plan, F.pr],
      machines: [
        { id: "falta", type: "candado", etiqueta: "needs memory", title: "Padlock: needs memory",
          text: "Comparator and the 3 export teachers are waiting for a bigger table. con-leche already answered both questions, but there are more teachers we want to hear from.",
          sub: [
            { t: "Comparator waits", d: "Against Main: the copy did not fit (TC019-b2)." },
            { t: "3 teachers wait", d: "nanoda, lean4lean and Lean's kernel: the copy did not finish (TC021)." },
          ] },
        { id: "caminos", type: "balance", left: "more table", right: "other copier", title: "Two paths, not chosen",
          text: "For the teachers that need the copy: more memory (raise WSL to ~56 GB or a bigger machine) or change lean4export so it makes the big list from the start (with its own pre-registration). Nobody has chosen yet.",
          sub: [
            { t: "More table", d: "Raising WSL to ~56 GB needs wsl --shutdown; or use a machine with more RAM." },
            { t: "Other copier", d: "visitedExprs with 2³⁰ or 2³¹ slots from the start: it changes the tool." },
          ] },
        { id: "semaforo", type: "semaforo", title: "Traffic light for publishing",
          items: [
            { label: "license chosen", color: "green" },
            { label: "IP in git history", color: "amber" },
            { label: "PR #2 merged", color: "green" },
            { label: "B1-c not brought in", color: "amber" },
            { label: "independent review", color: "amber" },
          ],
          text: "Red: must be fixed before publishing. Amber: missing, but does not block on its own. Green: done.",
          sub: [
            { t: "License", d: "Green: Apache-2.0 for code and CC BY 4.0 for text and data (README.md, 3-Dec)." },
            { t: "Mac mini IP", d: "Amber: removed from the files on 3-Dec (3f54f5c); still in old commits and Cristian decided to leave it that way." },
            { t: "PR #2", d: "Green: merged into main on 3-Dec." },
            { t: "B1-c", d: "Amber: its evidence is not in the repo." },
            { t: "Someone else", d: "Amber: someone else needs to repeat it." },
          ] },
      ],
    },
  ],
};
