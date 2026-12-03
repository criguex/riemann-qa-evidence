<h1 align="center">Riemann QA Evidence</h1>

<p align="center"><b>A software-QA audit of the evidence around the Riemann hypothesis, and above all of Levent Alpöge's Lean proof (November 2026).</b><br>The mathematics is not ours. This repository checks the statements, the builds and the checkers, and records every step so that anyone can repeat it.</p>

<p align="center"><img src="docs/assets/escenas/cocinero.gif" width="600" alt="Cartoon: a cook hides salt in 10 cookies on purpose and two tasters try them; 3 of the 10 get past both"></p>

<p align="center"><sub><b>We check the checkers.</b> The cook hides salt in 10 cookies on purpose, and two tasters try them. In test <a href="experiments/TC015/RESULTADOS.md">TC015</a>, the two text scanners let the same 3 of 10 planted traps through. That is why we use several different checkers. Scene 5 of 6 for children, drawn by an AI (Claude) at Cristian Guerra's request; its text is in Spanish (<a href="site/escenas/en/cocinero.html">English page</a>). It does not say whether Alpöge's proof is right or wrong.</sub></p>

<table>
<tr>
<td width="50%" valign="top"><a href="site/giant-proof/index.html"><img src="docs/assets/portada/giant-proof.png" width="360" alt="Screenshot of the page How did we check the giant proof?"></a><br><b><a href="site/giant-proof/index.html">How did we check the giant proof?</a></b><br>One page for curious people aged 10 and up: each step, what we know and what is still missing. <sub><a href="site/prueba-gigante/index.html">En español</a></sub></td>
<td width="50%" valign="top"><a href="docs/3d/auditoria-alpoge/alpoge-audit.html"><img src="docs/assets/portada/audit-3d-en.png" width="360" alt="Screenshot of the 3D figure: seven stations on a line, one per question"></a><br><b><a href="docs/3d/auditoria-alpoge/alpoge-audit.html">The audit in 3D</a></b><br>Seven stations, one per question, each with its own machine. The two checks that did not fit in memory were answered by con-leche, another teacher that reads the proof without making the giant copy; what is left is marked ⏸, not ✓. <sub><a href="docs/3d/auditoria-alpoge/auditoria-alpoge.html">En español</a> · <a href="docs/3d/auditoria-alpoge/LEEME.md">how it was made</a></sub></td>
</tr>
</table>

<sub>Screenshots of the pages. On GitHub, a link to an <code>.html</code> file opens its code: download the repository and open the file in a browser. The 3D figure is one file that opens from disk; the children's pages are served as explained in <a href="#for-children-the-stations">the stations</a>.</sub>

<p align="center"><a href="README.es.md">Leer en español</a> · <a href="docs/HALLAZGOS.en.md">Findings in plain language</a> · <a href="CLAIMS.en.md">Every claim with its limit</a> · <a href="docs/GLOSSARY.md">Glossary</a> · <a href="docs/REPRODUCE.md">How to reproduce</a> · <a href="docs/README.md">Documentation map</a></p>

By **Cristian Guerra Gómez**, QA automation engineer, Medellín, Colombia · [ORCID 0009-0001-7189-5214](https://orcid.org/0009-0001-7189-5214) · [@criguex](https://github.com/criguex)

## In one minute

On 20 November 2026 Levent Alpöge (Anthropic), working with Claude, published a 4-page note and a Lean 4 archive with what the note presents as a proof of the Riemann hypothesis and of the generalized Riemann hypothesis for Dirichlet L-functions ([context](docs/CONTEXTO-ALPOGE.en.md)). The archive has 175,187 `.lean` files and 17,374,215 lines, built with Lean v4.33.1 and Mathlib `0df444a`.

I am a software tester, not a mathematician. I checked that proof the way I would check an important software release:

- make sure the statement in Lean is the real Riemann hypothesis, and that every symbol in it does work;
- build the whole proof from the published archive;
- recompute which axioms it uses, without trusting the lists Lean stores;
- hide traps on purpose and see which checkers catch them;
- register each prediction before running it (pre-registration), and keep every command, version, hash and exit code, including my own mistakes.

Before Alpöge's proof, the project had already checked the formal statement against the Clay Institute's text and recomputed the first million zeros of the zeta function ([all tests](#every-test-so-far)).

**At a glance, on 2026-12-03** (details in [What was checked](#what-was-checked)):

| Measured, and it matches | Still missing |
| --- | --- |
| The statement is the real Riemann hypothesis (TC018, TC023) | Comparator, nanoda and lean4lean on `Main`, on our machine: no verdict, they did not fit in memory (TC019-b2, TC021) |
| The whole proof builds: 175,187 modules, exit 0 (B1-b) | People who are not us repeating *our* runs (the proof itself was already verified by the community: see the note below) |
| Only the three standard axioms (TC017-c) | |
| Comparator kills 8 of 8 planted traps (TC019-a) | |
| A deep trap shows up to two guards together (TC020) | |
| Another checker, con-leche, accepts the 5 theorems of `Main`: 1,468,414 declarations (TC021-c2) | |
| con-leche confirms that `Main` proves exactly the 5 statements, and refuses a changed statement (TC021-c3) | |

> [!NOTE]
> **The Lean community verified this proof first.** Between 20 and 24 November 2026, the Lean and Mathlib communities checked Alpöge's proof with far more machines and checkers than we have: Lean's kernel, comparator, nanoda, lean4lean, con-leche and con-ron with `--compare`, con-agua and several independent checkers, plus equivalent forms of RH and GRH. On 21 November they published a [joint statement](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) certifying the statement and the proof. The overview is at [math.mit.edu/~drew/grh](https://math.mit.edu/~drew/grh/) and the discussion is on the [Lean Zulip](https://leanprover.zulipchat.com/#narrow/channel/658556-Riemann-Hypothesis/topic/Discussion.3A.20Alp.C3.B6ge.20Proves.20the.20Riemann.20Hypothesis/near/642355040).
> Our runs came later, on one home machine (12 threads, 40 GB of RAM), from our own build, and they agree. What this repository adds is not a new verdict but a **method from software testing**: tests registered before running them, with predictions; planted traps that test the guards; sealed receipts anyone can recompute; and our own mistakes written down.

> [!IMPORTANT]
> **What this is not.**
>
> - **It does not prove or refute the Riemann hypothesis**, and it claims no Millennium Prize result. It does not judge the mathematics of Alpöge's note; it only separates what we measured, what is still missing and what we cannot check ([review of the note](docs/alpoge/REVISION-remark.md), in Spanish).
> - **It is not an independent review.** AI assistants (Claude Code, from Anthropic) designed, wrote and ran the tests at Cristian Guerra's request. No mathematician has reviewed this work.
> - **Building is not proving.** In this same repository, `sorry` and theorems of type `False` built with exit 0.

## Explained for a 10-year-old

### Who does this

Cristian Guerra Gómez, with an AI assistant. Cristian is a software tester: his job is to look for mistakes in programs before people use them. He is not a mathematician.

The AI is Claude, the same one that helped Levent Alpöge, the mathematician who wrote the proof (more about him below). That is why this is not an independent review: other people need to repeat it.

### The rule

A number is prime if you cannot arrange it in 2 or more equal rows, with 2 or more things in each row. With 6 cookies you can: 2 rows of 3. With 7 you can't. 1 does not count as a prime. The first primes are 2, 3, 5, 7, 11… In 1859, the mathematician Bernhard Riemann wrote a rule that says how the primes are spread out. Computers have checked trillions of cases and the rule holds in every one.

But checking many cases is not proving: a rule can be right 40 times in a row and fail the next time. That is why the rule is still called a *hypothesis*: an idea that looks true, but that nobody has proved.

### The zeros

Riemann's rule is about the zeta function. The zeta function is like a machine: you give it a number and it gives you back another one. The "zeros" are the numbers for which the machine answers 0. They are not the number 0. The numbers you give this machine are special: each one is made of two numbers, like the *calle* (street) and the *carrera* (avenue) of an address in Medellín, Colombia. That is why they can be drawn as points on a map.

Riemann's rule says where the zeros are: all the important ones, on the same line, the ½ line (there are other, easy zeros, at −2, −4, −6…, that don't count). The ½ line is all the points on "calle ½". And knowing where the zeros are tells you how the primes are spread out. You can see it in the stations [The music of the primes](site/musica.html) and [The zeta landscape](site/paisaje.html), where the ½ line is a red string.

### What Alpöge did

In November 2026 the mathematician Levent Alpöge, with help from an AI, wrote a giant proof of the rule in Lean. Here a "proof" is not a test at school: it is an explanation, step by step, of why something is true. Lean is a language that a computer can check one step at a time. The proof has 175,187 files and more than 17 million lines.

Nobody can read that much, so we have to trust the computer that checks it. The final file, `Main.lean`, has 12 lines and 5 theorems. In Lean, `theorem` is the word you use to write a sentence together with its proof. The first of the 5 is the Riemann hypothesis. Alpöge writing it as a theorem means that he says he proved it. That is exactly what is being checked.

### What we did

We check the checkers. We hide mistakes on purpose and see whether they notice, like a cook who adds too much salt on purpose to see if the taster spots it. The mistakes are ours and they go in copies or in homework of our own: it is not that we suspect Alpöge. We also ask: is the rule the computer checked really the same rule Riemann wrote?

### Four ideas that help

| Word | What it is like |
| --- | --- |
| **Compiling** | is like checking that your homework is complete and readable. It does not mean the answers are right. |
| **The kernel** | is the teacher who checks every step, one by one. If the teacher says yes, each step follows from the one before. |
| **An axiom** | is a "trust me": something the proof uses without proving it. A few are allowed. A hidden extra one would be cheating. |
| **`sorry`** | is a blank space in the homework. The name is like saying "sorry, I didn't do this part". A proof with a `sorry` is not finished. |

**So far:** the statement (the exact sentence the proof promises to prove) is the real rule. The proof compiles completely and uses only the three allowed "trust me" steps.

### What is missing

Two checks are missing. One is Comparator, a program that checks that the answer is to the exact question. Comparator calls two teachers: Lean's own and nanoda. The other check gives the proof directly to 3 teachers: nanoda, lean4lean and Lean's own. Both need more memory than our computer has.

Why, if Lean's teacher already said yes when compiling? Because Lean's teacher is a program too, and it could have a mistake. Or someone could slip a page in without it looking (a trick that in Lean is called `skipKernelTC`). If other teachers, who learned in different ways, say the same thing, it is harder for all of them to get the same thing wrong. Neither of the two missing checks fit in memory.

### Memory

Memory is not the space for photos on a phone: it is the table where the computer is working right now. Our big computer, war, has 64 GB of memory (a GB is a measure of how much fits). We leave 40 GB to the part where Lean runs: that is the table. Why not all 64? Because Windows, which runs the computer, needs its share too. If it runs out, the connection we use to give war orders from another computer gets cut. If the table fills up, it keeps things on the floor (the disk, where things like photos are kept), and everything gets very slow. On war, the floor lends another 64 GB.

### In short

Everything we could measure matches what Alpöge says. But important checks are still missing. So we still don't know whether the proof is right, or whether it is wrong.

More questions, with short answers: [Questions a 10-year-old would ask](site/giant-proof/index.html#preguntas). An AI asked them, pretending to be a child; not a real child.

## Scenes for children

Six 12-second cartoons, looping, for primary-school children. Each one answers a child's question and states the idea in one sentence at the end. The pages are in [`site/escenas/en/`](site/escenas/en/index.html) (English) and [`site/escenas/`](site/escenas/index.html) (Spanish); they work offline and respect dark mode and "reduced motion". The numbers come from files in this repository, with the path in a comment in each page. They do not say whether Alpöge's proof is right or wrong: it is still being checked. The drawings were made by an AI (Claude) at Cristian Guerra's request; they do not replace real mathematicians. The GIFs and MP4s below were recorded from the Spanish pages, so their text is in Spanish.

<table>
<tr>
<td width="50%" valign="top"><img src="docs/assets/escenas/galletas.gif" width="360" alt="The cookies that will not be shared out"><br><b>1. "What is a prime number?"</b> The cookies that will not be shared out.<br><sub><a href="site/escenas/en/galletas.html">Page</a> · <a href="site/escenas/galletas.html">Spanish page</a> · <a href="docs/assets/escenas/galletas.mp4">MP4</a></sub></td>
<td width="50%" valign="top"><img src="docs/assets/escenas/monedas.gif" width="360" alt="The well-balanced coin (a simulation, not data about primes)"><br><b>2. "What does Riemann's rule say?"</b> The well-balanced coin (a simulation, not data about primes).<br><sub><a href="site/escenas/en/monedas.html">Page</a> · <a href="site/escenas/monedas.html">Spanish page</a> · <a href="docs/assets/escenas/monedas.mp4">MP4</a></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="docs/assets/escenas/equilibristas.gif" width="360" alt="The tightrope walkers on the ½ rope"><br><b>3. "What are the zeros, and why at ½?"</b> The tightrope walkers on the ½ rope.<br><sub><a href="site/escenas/en/equilibristas.html">Page</a> · <a href="site/escenas/equilibristas.html">Spanish page</a> · <a href="docs/assets/escenas/equilibristas.mp4">MP4</a></sub></td>
<td width="50%" valign="top"><img src="docs/assets/escenas/dominos.gif" width="360" alt="Lean's row of dominoes"><br><b>4. "How does the computer check a proof?"</b> Lean's row of dominoes.<br><sub><a href="site/escenas/en/dominos.html">Page</a> · <a href="site/escenas/dominos.html">Spanish page</a> · <a href="docs/assets/escenas/dominos.mp4">MP4</a></sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="docs/assets/escenas/cocinero.gif" width="360" alt="The cook who adds salt on purpose (TC015: 3 of 10 traps got through)"><br><b>5. "How do we know the checkers do not fall asleep?"</b> The cook who adds salt on purpose (TC015: 3 of 10 traps got through).<br><sub><a href="site/escenas/en/cocinero.html">Page</a> · <a href="site/escenas/cocinero.html">Spanish page</a> · <a href="docs/assets/escenas/cocinero.mp4">MP4</a></sub></td>
<td width="50%" valign="top"><img src="docs/assets/escenas/demostrado.gif" width="360" alt="The traffic light of the giant proof: the question and the 175,187 pieces, checked; the deep idea, for people"><br><b>6. "So is it proved now?"</b> The traffic light of the giant proof: the question is written right; the 175,187 pieces build without errors (B1-b); it only uses the usual 3 «trust me»s (TC017-c); and another checker, con-leche, accepted it (TC021-c2 and TC021-c3). Whether the deep idea is right, mathematicians say. Up to date on Dec 3.<br><sub><a href="site/escenas/en/demostrado.html">Page</a> · <a href="site/escenas/demostrado.html">Spanish page</a> · <a href="docs/assets/escenas/demostrado.mp4">MP4</a></sub></td>
</tr>
</table>

## For children: the stations

Nine pages for primary-school children, in Spanish and English, in [`site/`](site/). Each GIF shows the page working. On GitHub, the link to an `.html` file opens its code, not the page: to play with it, download the repository and serve `site/` (`cd site && python3 -m http.server`), because the pages read their data from `site/datos/`.

<table>
<tr>
<td width="50%" valign="top"><img src="docs/assets/ninos/index.gif" width="300" alt="Home: the page in motion"><br><b><a href="site/index.html">Home</a></b><br>The zeros, as yellow dots in a row on a red string, and the map of the 8 stations.</td>
<td width="50%" valign="top"><img src="docs/assets/ninos/primos.gif" width="300" alt="The primes: the page in motion"><br><b><a href="site/primos.html">1 · The primes</a></b><br>You cross out the numbers that can be arranged in 2 or more equal rows, and the primes are left.</td>
</tr>
<tr>
<td width="50%" valign="top"><img src="docs/assets/ninos/musica.gif" width="300" alt="The music of the primes: the page in motion"><br><b><a href="site/musica.html">2 · The music of the primes</a></b><br>You add waves, one for each zero, and a ramp turns into a staircase.</td>
<td width="50%" valign="top"><img src="docs/assets/ninos/paisaje.gif" width="300" alt="The zeta landscape: the page in motion"><br><b><a href="site/paisaje.html">3 · The zeta landscape in 3D</a></b><br>You turn a landscape of mountains and wells. The wells sit on the red string.</td>
</tr>
<tr>
<td width="50%" valign="top"><img src="docs/assets/ninos/guardianes.gif" width="300" alt="The guards: the page in motion"><br><b><a href="site/guardianes.html">4 · The guards</a></b><br>We break the counter on purpose, and you watch whether the guard shouts or falls asleep.</td>
<td width="50%" valign="top"><img src="docs/assets/ninos/huella.gif" width="300" alt="The fingerprint: the page in motion"><br><b><a href="site/huella.html">5 · The digital fingerprint</a></b><br>You type a sentence, change one letter and almost all of the fingerprint changes.</td>
</tr>
<tr>
<td width="50%" valign="top"><img src="docs/assets/ninos/candados.gif" width="300" alt="The locks: the page in motion"><br><b><a href="site/candados.html">6 · Prime locks</a></b><br>You lock a message with two primes, and a spy opens the lock if the primes are too alike.</td>
<td width="50%" valign="top"><img src="docs/assets/ninos/demostrado.gif" width="300" alt="Is it proved?: the page in motion"><br><b><a href="site/demostrado.html">7 · Is it proved?</a></b><br>A rule is right 40 times in a row and wrong the next time. Checking many times is not proving.</td>
</tr>
<tr>
<td width="50%" valign="top"><img src="docs/assets/ninos/revisores.gif" width="300" alt="The giant proof: the page in motion"><br><b><a href="site/revisores.html">8 · The giant proof</a></b><br>You change ½ to ⅓ in Alpöge's proof: one guard stays quiet and the other shouts.</td>
<td width="50%" valign="top"><b>The giant proof, explained for children:</b> <a href="site/giant-proof/index.html"><code>site/giant-proof/</code></a> (English) and <a href="site/prueba-gigante/index.html"><code>site/prueba-gigante/</code></a> (Spanish), with <a href="site/giant-proof/index.html#preguntas">the questions a 10-year-old would ask</a> (asked by an AI pretending to be a child).</td>
</tr>
</table>

## What was checked

Status on 2026-12-02. The details are in [docs/HALLAZGOS.en.md](docs/HALLAZGOS.en.md).

| Question | Answer |
| --- | --- |
| Is Alpöge's statement really the Riemann hypothesis? | Yes. The rule the computer checked is the real rule.<br><br>**Technical:** **Yes.** TC018: 14 of 14 as predicted; every symbol of the statement does work, except one clause that is redundant (proved in Lean, TC018-m3). TC023: 16 of 16 as predicted; Mathlib's `riemannZeta` is the only differentiable continuation of the series (proved in Lean).<br>→ [TC018](experiments/TC018/RESULTADOS.md), [TC018-m3](experiments/TC018-m3/RESULTADOS.md), [TC023](experiments/TC023/RESULTADOS.md) |
| Does the proof build completely? | Yes: the homework is complete and readable, but that does not mean it is right. The first time it stopped; the second time, with a bigger table (48 GB of memory), it finished, but with 48 Windows had very little left and the connection to war got cut now and then; that is why we went back to 40.<br><br>**Technical:** **Yes, in B1-b.** All 175,187 modules, exit 0 and 0 `error:` lines, Lean 4.33.1 with the official Mathlib cache. B1 stopped on Nov 28, most likely because WSL hit its memory cap, and B1-b finished it in 10.75 h. About 81 h and 109 GB in total.<br>→ [B1](experiments/B1/RESULTADOS.md) |
| Does it use only the standard axioms? | Yes. It uses only the three allowed "trust me" steps, and no blank spaces.<br><br>**Technical:** **Yes (TC017-c).** The 5 theorems of `Main` use only `propext`, `Classical.choice` and `Quot.sound`, by `#print axioms` and recomputed from the proofs. None of the project's 1,905,921 constants declares an axiom or depends on another; nothing depends on `sorryAx`.<br>→ [TC017](experiments/TC017/RESULTADOS.md) |
| Does Comparator catch the traps we planted? | Yes. It caught all 8 hidden mistakes and let the honest answer through.<br><br>**Technical:** **Yes (TC019-a).** 9 of 9 as predicted, on the Mac mini without a sandbox: it killed the 8 traps, including a weakened statement with the same name and `notation "RiemannHypothesis" => True`, and accepted the control.<br>→ [TC019](experiments/TC019/RESULTADOS.md) |
| Does `Main` prove exactly the statement? | **Yes, according to con-leche.** We compared the official question with Alpöge's answer, word by word, and they match; when we changed one number in the question, con-leche noticed. Comparator, which does the same, ran out of memory before answering.<br><br>**Technical:** **con-leche `--compare` accepts (TC021-c3):** "5 axioms justified by the solution Main (2660201 declarations accepted)", and refuses the M1 mutant (`1 / 2` → `1 / 3`). → [TC021-c3](experiments/TC021-c/RESULTADOS-c3.en.md), [finding 17](docs/HALLAZGOS.en.md#17-main-proves-exactly-the-5-statements-con-leche-compares-the-challenge-with-the-solution-tc021-c3-dec-3). **Comparator: no verdict (TC019-b2).** Comparator keeps the export as text in memory; with 23.04 GB exported and not finished it filled 64 GB of swap, and the run was stopped at 3.1 h. This is a memory limit, not a refusal.<br>→ [TC019](experiments/TC019/RESULTADOS.md), [finding 12](docs/HALLAZGOS.en.md#12-comparator-cannot-check-main-on-war-the-export-does-not-fit-in-memory-tc019-b-and-tc019-b2-nov-30) |
| Do independent kernels accept it? | **One does.** Another teacher, con-leche, which reads the proof without making the giant copy, checked all of it and accepted it. The other three teachers passed a tiny test, but the copy of the giant proof did not fit in their memory.<br><br>**Technical:** **con-leche accepts the 5 theorems of `Main` (TC021-c2):** exit 0, 1,468,414 declarations, 35 min 46 s; before that, in the controls, it refused a mutant and a declaration that skipped the kernel. → [TC021-c2](experiments/TC021-c/RESULTADOS-c2.en.md), [finding 16](docs/HALLAZGOS.en.md#16-another-checker-accepts-alpöges-proof-con-leche-checks-the-5-theorems-of-main-tc021-c2-dec-3). **No verdict with the other three (TC021).** K0 holds: nanoda, lean4lean and Lean's kernel accept a well-typed theorem and refuse a mutated one. The export of `Main` stalls at 23,040,806,912 bytes, when lean4export's table has to double at 402,653,184 expressions.<br>→ [TC021](experiments/TC021/RESULTADOS.md), [finding 13](docs/HALLAZGOS.en.md#13-the-export-of-main-does-not-fit-on-war-lean4export-stalls-at-23-gb-tc021-dec-1) |
| Would a trap hidden deep in the proof show? | We hid traps of our own in a copy, in a deep piece. The final theorem needs that piece, but it does not use the trap ([the suitcase](site/giant-proof/index.html#paso-5)). Looking only at the final theorem's "trust me"s sees none of them. Two checks are needed: looking for "trust me"s in every piece, and having the teacher check everything again from scratch.<br><br>**Technical:** **TC020: 21 of 21 as predicted.** `#print axioms` of the 5 theorems sees none of the 3 traps; `axiomas-entorno-c` (the whole environment) sees the two planted axioms (T1, T2); `leanchecker` sees the declaration that skipped the kernel (T3). No single guard sees all 3; those two together do. T3 was repeated as TC020-c (its first version removed a line of `BuildAid/D1.lean` the build needs).<br>→ [TC020](experiments/TC020/RESULTADOS.en.md) |
| What does Alpöge's note claim that we can check? | We sorted his sentences into "measured", "missing" and "we cannot check".<br><br>**Technical:** 25 claims: 6 measured and they match, 0 contradicted, 2 pending, 17 we cannot check.<br>→ [Review of the note](docs/alpoge/REVISION-remark.md) |
| Is Mathlib's `RiemannHypothesis` the Clay Institute's statement? | Yes. Two ways of writing the rule say the same thing.<br><br>**Technical:** **Yes (TC001).** The plan's formula and sentence 5 of Clay's text are equivalent to `RiemannHypothesis` in Mathlib v4.36.0, with only the standard axioms. Nobody independent has reviewed the transcription.<br>→ [TC001](experiments/TC001/RESULTADOS.md) |
| Do the first million zeros match Odlyzko's table? | Yes. Two calculators, one of them our own, found the same zeros as the published table.<br><br>**Technical:** **Yes.** Zeros 1 to 10⁶ with FLINT: 0 failures, maximum difference 3.03·10⁻⁹ (TC003, TC003C). An engine of our own without FLINT: 999,351 zeros from t = 1000 to zero 10⁶, within 5·10⁻⁹ (TC003B, TC003D).<br>→ [TC003C](experiments/TC003C/RESULTADOS.md), [TC003D](experiments/TC003D/RESULTADOS.md) |

So far **nothing contradicts** Alpöge's note. To finish the checks of `Main` we need more memory (more for WSL or a bigger machine) or a lean4export that sizes its table from the start.

## Check it yourself

1. Install [Python](https://www.python.org/downloads/) 3.9 or newer. No other packages are needed.
2. Clone this repository with git (without git, 4 receipts of TC009 give FALLA, see [REPRODUCE](docs/REPRODUCE.md)).
3. From the repository folder, run:

   ```sh
   python3 verificar.py
   ```

   It runs six checks (SHA-256 lists, receipts, the Merkle root, σ(5040), Robin's 27 failures up to 5040, and the Lehmer pair), prints OK or FALLA (fail) for each one and gives a short **fingerprint**. If your fingerprint matches someone else's for the same data version, you both got exactly the same result. Its messages are in Spanish.

What each check does, which results are only verified by hash, how the heavy runs were made on war and the current state of the checks on this branch are in [docs/REPRODUCE.md](docs/REPRODUCE.md).

## Every test so far

On Nov 25 the [external plan v1.0](plan-externo/v1.0/riemann_hypothesis_test_suite.md) was executed, after correcting it with its [review](plan-externo/v1.0/REVISION.md). Seven AI agents did it in parallel, each with a pre-registration, controls, mutants and receipts. After that came the tests on Alpöge's proof. The requirement-by-requirement matrix is in [TRAZABILIDAD.en.md](TRAZABILIDAD.en.md); each claim with its limit, in [CLAIMS.en.md](CLAIMS.en.md); the mistakes, in [FINDINGS.en.md](FINDINGS.en.md). The linked results are in Spanish.

| Test | What it answers | Result |
|---|---|---|
| Phase 0 | What exists, and what can really be audited? | Done: [docs/INVENTARIO.md](docs/INVENTARIO.md) (in Spanish) |
| [A](experiments/A/RESULTADOS.md) | Do Odlyzko's 100,000 zeros match FLINT? | Yes, to ≤ 3·10⁻⁹; the 3 controls failed as they should |
| [B](experiments/B/RESULTADOS.md) | How much error does the table have? (floating point) | **Invalid**: its control failed, because of a design mistake of ours |
| [B2](experiments/B2/RESULTADOS.md) | The same, with exact decimals | Valid: no bias; in 23 % of the zeros the error is larger than the rounding |
| [C](experiments/C/RESULTADOS.md) | Do the guards detect faults planted in a zero counter? | 4 of 5 mutants killed; the survivor is equivalent, as predicted |
| [R0](experiments/R0/RESULTADOS.md) | Are the numbers in external plan v1.0 correct? | 3 of 4 are wrong or badly posed; the plan has 17 defects according to the review, plus DEF-18, found in TC002 ([review](plan-externo/v1.0/REVISION.md)) |
| [TC001](experiments/TC001/RESULTADOS.md) | Are the plan's statement and Clay's sentence Mathlib's RH? | Yes, proved in Lean with only the standard axioms; removing "non-trivial" gives a false statement; the moved line is refuted by a sign change that FLINT certifies |
| [TC002](experiments/TC002/RESULTADOS.md) | Do the boundaries hold (trivial zeros, pole, Re s = 0 and Re s = 1)? | Yes, proved in Lean; σ(5040) = 19,344 without `native_decide`; 3 of 3 mutants killed |
| [TC003](experiments/TC003/RESULTADOS.md) and [TC003C](experiments/TC003C/RESULTADOS.md) | Do FLINT's million zeros match Odlyzko's `zeros6` table? | Yes: zeros 1 to 10⁶, 0 failures (maximum 3.03·10⁻⁹); N(600,269.677) = 999,999 confirms DEF-09 |
| [TC003B](experiments/TC003B/RESULTADOS.md) and [TC003D](experiments/TC003D/RESULTADOS.md) | Does an engine of our own, without FLINT, find the same zeros? | Yes: 999,351 zeros from t = 1000 to zero 10⁶, within ≤ 5·10⁻⁹ of Odlyzko; 7 of 7 mutants killed |
| [TC004](experiments/TC004/RESULTADOS.md) | Does a coarse grid miss Lehmer's pair, and does anyone notice? | It misses it depending on the offset (with the plan's step of 0.05, in 5 of 20); the exact count caught it 51 of 51 times |
| [TC005](experiments/TC005/RESULTADOS.md) | Does the validator refuse the plan's false zero? | Yes; 9 of 9 faults planted in the certificate detected |
| [TC006](experiments/TC006/RESULTADOS.md) | Does π(x) respect Schoenfeld's bound? | Yes, at 96 points up to 10¹² and at every integer from 2657 to 10⁶; two algorithms agree |
| [TC007](experiments/TC007/RESULTADOS.md) | Does Robin's inequality hold beyond 5040? | Yes, from 5041 to 10⁹: evidence, not proof (for all n it is equivalent to RH) |
| [TC008](experiments/TC008/RESULTADOS.md) | Can O(x^0.49) be refuted? | **Blocked**: it needs Littlewood's theorem, which is not formalized; only the table is published |
| [TC009](experiments/TC009/RESULTADOS.md) | Do the density of RSA-size primes and its monitors behave as expected? | Density within 3σ; the monitor and the \|p − q\| rule catch their traps; smooth p − 1 gets through (blind spot) |
| [TC010](experiments/TC010/RESULTADOS.md) | Does Bach's bound for Miller–Rabin hold? | Yes for the odd composites below 2³²: the smallest witness is never above 11 |
| [TC011-datos](experiments/TC011-datos/RESULTADOS.md) and [TC011-lean](experiments/TC011-lean/RESULTADOS.md) | Is a flipped bit or a false axiom detected? | 10 of 10 data changes; 6 of 7 traps in Lean (a weakened statement with the same name gets through) |
| [TC012](experiments/TC012/RESULTADOS.md) | Is the fingerprint the same in other environments? | Yes with Python 3.13, 3.12 and 3.9 and in 9 environments; on GitHub, the same with all three versions |
| [G1](experiments/G1/RESULTADOS.md) | Does the receipt guard still catch changes with its new rule? | Yes: 9 of 9 cases as predicted. A changed script whose version is in git becomes a warning in check 2, but the Merkle manifest catches it |
| [F1](experiments/F1/RESULTADOS.md) | Is what came from memory about the primes in the source? | Confirmed in OEIS, FIPS 186-5 and arXiv: π(10^k), π(2³²), A014233, FIPS 186-5 A.1.3 and the range 2657 ≤ x ≤ 1.101·10²⁶ |
| [F2](experiments/F2/RESULTADOS.md) | Do Schoenfeld 1976 and Bach 1990 say what TC006 and TC010 cite? | Yes, read from the page images because OCR loses the exponents; Bach with caveats (ERH; the natural logarithm is inferred) |
| [G2](experiments/G2/RESULTADOS.md) | Does the guard accept other repositories' hash lists and repeated runs without letting traps through? | Yes, in G2-c: 7 of 7 cases as predicted. G2 and G2-b crashed and stay on record. `verificar.py` gave 6 of 6 |
| [TC013](experiments/TC013/RESULTADOS.md) | Do the guards of the tamnd mirror see changes to Alpöge's proof? | Each lets 2 of 6 mutants through (½ → ⅓ gets past `verify-source.sh`); ours kills all 6; 21 of 21 predictions |
| [TC014](experiments/TC014/RESULTADOS.md) | Do the published numbers add up, and is any module left over? | 175,187 files, 17,374,215 lines and 1,061,425 declarations; no module is left over: that prediction failed |
| [TC015](experiments/TC015/RESULTADOS.md) | Do the text scanners see the planted shortcuts? | Both let the same 3 of 10 traps through, and tamnd's one more; 22 of 22 predictions |
| [TC016](experiments/TC016/RESULTADOS.md) | Does the Lean 4.33.1 kernel include the soundness fixes? | Yes: the same fingerprint as 4.34.x. The later changes are not soundness fixes, judging by their titles (not confirmed) |
| [TC018](experiments/TC018/RESULTADOS.md) | Does every symbol in Alpöge's statement do work? | 14 of 14 as predicted, in TC018-b (TC018 crashed in the summary: F10). `(χ ≠ 1 ∨ s ≠ 1)` is redundant: the junk value `LFunction 1 1` is never 0, proved in Lean for every N in [TC018-m3](experiments/TC018-m3/RESULTADOS.md) |
| [TC023](experiments/TC023/RESULTADOS.md) | Is the Mathlib `riemannZeta` that Alpöge uses the classical zeta? | 16 of 16 as predicted: it is the only differentiable continuation of the series (proved in Lean). An error of 10⁻¹⁰ in the table survives, as predicted |
| [TC022a](experiments/TC022a/RESULTADOS.md) | Is the official Mathlib cache the same as building Mathlib from source? | The 8,691 public `.olean` files are identical byte for byte and `#print axioms` gives the same; 10 `.olean.private` and 11 `.ilean` differ (private auxiliary lemmas with different numbering). The local build is deterministic and the difference comes from the cache side: it is not the platform (see TC022a-L) |
| [TC022a-L](experiments/TC022a-L/RESULTADOS.md) | Do those 11 modules, elaborated on Linux x86_64, come out equal to the cache or to the Mac mini? | **Equal to the Mac mini**, byte for byte and 2 of 2 times, and different from the cache (the opposite was predicted, with 0.55). The difference is not the platform: it is something in how the cache was built, outside what Lake records. [Video](evidence/TC022a-L/video/TC022a-L.mp4) |
| [TC017](experiments/TC017/RESULTADOS.md) | Does Alpöge's proof use only the three standard axioms? | **Yes (TC017-c, war, on B1-b):** the 5 theorems of `Main` use only `propext`, `Classical.choice` and `Quot.sound`, by `#print axioms` and recomputed from the proofs; none of the project's 1,905,921 constants declares an axiom or depends on another, and nothing depends on `sorryAx`. H1 to H5 as predicted; H7 fails: the TC011 guard, without the lakefile options, cannot build its copy of `CutMainCpt.lean` and sees a `sorryAx` the proof does not have (with the options, clean). It took three runs because of two bottlenecks in the tool (F22, F23). On the Mac mini, H6 fails because of the rule (a private auxiliary). [Mac mini video](evidence/TC017-macmini-b/video/TC017-macmini-b.mp4) |
| [TC019](experiments/TC019/RESULTADOS.md) | Does Comparator catch the traps that slipped past us, and does it accept `Main`? | TC019-a: 9 of 9 as predicted, without a sandbox: it kills the 8 traps (including the weakened statement with the same name and `notation "RiemannHypothesis" => True`) and accepts the control. [Video](evidence/TC019-a/video/TC019-a.mp4). Against `Main`, **no verdict**: TC019-b did not run Comparator (F25) and in TC019-b2 the export passed 23.04 GB without finishing and filled the swap |
| [TC021](experiments/TC021/RESULTADOS.md) | Do kernels that did not build the proof accept it? | K0 holds (the three kernels respond). **No verdict on `Main`**: lean4export stalls at 23,040,806,912 bytes, when its table has to double at 402,653,184 expressions with everything in swap; stopped at 3 h 16 min with Cristian's agreement |
| [TC021-c3](experiments/TC021-c/RESULTADOS-c3.en.md) | Does `Main` prove exactly the challenge statements? (TC019-c) | **Yes: con-leche `--compare` accepts** (5 of 5 theorems justified, 2,660,201 solution declarations) and **refuses the M1 mutant**. 4 of 4 as predicted |
| [TC021-c2](experiments/TC021-c/RESULTADOS-c2.en.md) | Does another checker, reading the `.olean` files without an export, accept it? | **Yes: con-leche accepts the 5 theorems of `Main`** (1,468,414 declarations, exit 0) and in the controls refuses the mutant and the kernel-skipping trap. The comparison with the statement (CMP) was braked at 72% for disk: no verdict |
| [TC020](experiments/TC020/RESULTADOS.en.md) | Would a trap planted deep in the closure of `Main` show? | 21 of 21 across the three traps. `#print axioms` of the final theorem sees none; `axiomas-entorno-c` and `leanchecker` together see all 3 |
| [TC024](experiments/TC024/RESULTADOS.md) | How hard is it to un-multiply an RSA lock? | Multiplying 1024-bit p × q takes a few microseconds; un-multiplying grows explosively (trial division up to 60 bits, ρ up to 108, FLINT up to 250 at the limits). Extrapolated to 2048 bits: more than the age of the universe with our methods on one core. Badly made locks (p = q, p and q close, smooth p − 1, a small prime) open in seconds; the G1 guard of TC009 lets two through. The page's lock does not fail with what the interface allows; with inputs it does not allow it used to fail, and since TC024-d it refuses them with a warning (69 of 69 as predicted). [Video](evidence/TC024/video/tc024-candados.mp4) |
| [TC025](experiments/TC025/RESULTADOS.md) | Does a key guard see the weak locks that G1 lets through? | Yes: the G3 guard (size of p and q, \|p − q\| and gcd(p − 1, e) from FIPS 186-5, plus smoothness of p − 1, which goes beyond FIPS) refuses the four badly made locks of TC024 and accepts 5,000 good keys, 0 false alarms, in 2.6 ms per key. As predicted, it lets through a nearly smooth p − 1 and e = 3; 178 of 178 cells as predicted |
| [B0](experiments/B0/RESULTADOS.md) | How much does it cost to build Alpöge's proof? | 2,014 modules in 28 min without errors, with 10.2 GB of RAM. The limit is the disk: ~160 GB if the `setup.json` files are deleted |
| [B1](experiments/B1/RESULTADOS.md) | Does Alpöge's proof build completely? | **Yes, in B1-b:** all 175,187 modules, exit 0 and 0 `error:` lines; H1 to H5 PASS. B1 stopped on Nov 28 at 160,830 modules (without errors), most likely because WSL hit its memory cap, and B1-b finished it with 48 GB in 10.75 h. In total, about 81 h and about 109 GB. Building is not proving: TC017 to TC021 look for hidden "trust me" steps |
| [Alpöge's note](docs/alpoge/REVISION-remark.md) | What does his note claim, and what can we check? | 25 claims: 6 measured and they match (A7 "no assumptions" and A12 "complete" since Nov 30), 0 contradicted, 2 pending and 17 we cannot check. [Unofficial Spanish translation](docs/alpoge/remark.es.md) |
| [Gherkin scenarios](features/README.en.md) | Can each result be read as a user story? | 232 scenarios in 26 files: 140 met, 17 survived, 26 failed, 3 blocked, 21 pending, 8 measurement and 17 not checkable (counts from `features/README.md`, which still shows TC019-b, TC020 and TC021 as pending) |
| [Pages for children](site/index.html) | Can it be explained to a primary-school child? | 9 pages (home and 8 stations) in Spanish and English, with the zeta landscape in 3D; 64 of 64 tests in Chromium ([review of Nov 25](site/pruebas/REVISION-2026-11-25.md)) |

**Receipt guard, change G1 (Nov 25):** things that by design are not versioned (Rust binaries, large tables and outputs) become warnings with their SHA-256. The 4 receipts of TC009 whose script changed after running are checked against the version git keeps; without git, as in a ZIP downloaded from GitHub, those 4 give FALLA. Cristian decided this, and the change was made with a pre-registration and traps: [G1](experiments/G1/RESULTADOS.md). See also [FINDINGS.en.md](FINDINGS.en.md).

Correction: until Nov 25 the Spanish README said "Nothing has been run yet", even though A, B, B2 and C had results since Oct 28.

## What is audited

1. **The statement.** That the formal definition in Lean (Mathlib) says the same as the official text of the Clay Institute, with a Lean proof that the two statements are equivalent. The hypothesis is not proved; what is proved is that the two statements are the same problem.
2. **The verified zeros.** Recompute part of the already verified zeros with independent tools and interval arithmetic, and compare them with the published tables.
3. **The checkers.** Plant faults in the code that counts zeros, and in the proofs, and check whether the verification detects them (WAR Paradigm: test the tester).

The original plan is in [PLAN.en.md](PLAN.en.md). The method is the same as in the sister repository [scientific-qa-evidence](https://github.com/criguex/scientific-qa-evidence): hypotheses registered before running, controls, attempts to refute, full reproducibility and our own mistakes published.

## Learn more

| If you want to… | Read |
|---|---|
| Understand a term (kernel, axiom, Comparator, receipt, mutant…) | [Glossary](docs/GLOSSARY.md) |
| Read what we found, in plain language | [docs/HALLAZGOS.en.md](docs/HALLAZGOS.en.md) |
| Check one claim against its evidence | [CLAIMS.en.md](CLAIMS.en.md) |
| See our own mistakes and failed predictions | [FINDINGS.en.md](FINDINGS.en.md) |
| Follow each requirement to its test and receipt | [TRAZABILIDAD.en.md](TRAZABILIDAD.en.md) |
| Know what Alpöge published and where it could fail | [docs/CONTEXTO-ALPOGE.en.md](docs/CONTEXTO-ALPOGE.en.md) |
| Read the tests as user stories | [features/README.en.md](features/README.en.md) |
| Repeat the checks | [docs/REPRODUCE.md](docs/REPRODUCE.md) |
| Change this repository | [CONTRIBUTING.md](CONTRIBUTING.md) |
| Find any file | [Documentation map](docs/README.md) |

**English and Spanish.** This project was written in Spanish. Each Spanish document that matters to a reader has an English version next to it as `*.en.md`; documents written first in English have a Spanish version as `*.es.md`. If a translation differs from its original, the original prevails. The test results (`experiments/*/RESULTADOS.md`), pre-registrations (`prereg/`) and Gherkin scenarios (`features/`) are in Spanish only.

## Author, AI use and citation

- **Author:** Cristian Guerra Gómez, Medellín, Colombia · [ORCID 0009-0001-7189-5214](https://orcid.org/0009-0001-7189-5214). He asked for this work and made the decisions recorded in [FINDINGS.en.md](FINDINGS.en.md#cristians-decisions-on-the-guards-nov-25).
- **AI use:** AI assistants (Claude Code, from Anthropic) designed, wrote and ran the tests, wrote the documents and made the children's pages, at Cristian's request. Each result says so. That is why none of this is an independent review or reproduction.
- **Original work:** Levent Alpöge, [remark.pdf](https://alpo.ge/remark.pdf) and the Lean archive at alpo.ge (hashes in [docs/CONTEXTO-ALPOGE.en.md](docs/CONTEXTO-ALPOGE.en.md)). Problem statement: E. Bombieri, [Problems of the Millennium: the Riemann Hypothesis](https://www.claymath.org/wp-content/uploads/2022/05/riemann.pdf), Clay Mathematics Institute.
- **Cite:** see [CITATION.cff](CITATION.cff). There is no DOI yet.
- **License:** code (Python, Lean, shell, JavaScript and the GitHub workflows) is under [Apache-2.0](LICENSE); text, data, figures, pages, animations and videos are under [CC BY 4.0](LICENSE-CC-BY-4.0.txt). Third-party material (Alpöge's proof, Odlyzko's table, the Clay statement and the cited tools) keeps its own terms: see [LICENSE_STATUS.md](LICENSE_STATUS.md).
