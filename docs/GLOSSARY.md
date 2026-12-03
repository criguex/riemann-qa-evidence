# Glossary

The words used in this repository. Each term starts with a sentence a 10-year-old can follow, in italics, and then gives the technical definition. [En español](GLOSSARY.es.md).

## The mathematics

**Prime number.** *A number is prime if you cannot arrange it in 2 or more equal rows, with 2 or more things in each row. With 6 cookies you can: 2 rows of 3. With 7 you can't. 1 does not count as a prime.* A whole number greater than 1 whose only divisors are 1 and itself.

**Proof, to prove (demostración, prueba).** *Here a proof is not a test at school: it is an explanation, step by step, of why something is true.* A chain of steps, each one allowed by the rules, from accepted facts to the statement. In Lean, a term whose type is the statement.

**Theorem.** *In Lean, `theorem` is the word you use to write a sentence together with its proof. When Alpöge writes the Riemann hypothesis as a theorem, it means he says he proved it. That is exactly what is being checked: writing `theorem` does not make it proved.* A declaration with a statement and its proof. `Main.lean` in Alpöge's proof has 12 lines and 5 theorems; the first is `riemannHypothesis` ([context](CONTEXTO-ALPOGE.en.md)).

**Hypothesis.** *An idea that looks true, but that nobody has proved yet.* A statement put forward without proof.

**Riemann hypothesis (RH).** *A rule about where the zeros of the zeta function are: all the important ones on the ½ line (there are other, easy zeros, at −2, −4, −6…, that don't count). Knowing where the zeros are tells you how the primes are spread out. Nobody had proved it.* The statement that every non-trivial zero of the Riemann zeta function has real part ½. In Mathlib it is the definition `RiemannHypothesis`. The official text of the problem is E. Bombieri's description for the Clay Mathematics Institute ([docs/INVENTARIO.md](INVENTARIO.md)).

**Zeta function, zeros.** *A machine that takes a number and gives back another; the zeros are the inputs where it gives back exactly 0. They are not the number 0: they are the numbers that make the answer 0.* ζ(s) = Σ n^(−s) for Re s > 1, extended to the rest of the complex plane. The "trivial" zeros are −2, −4, −6…; the others, the non-trivial ones, are the ones RH talks about. In Lean, `riemannZeta` (TC023 checks that it is the classical one).

**Generalized Riemann hypothesis (GRH), Dirichlet L-functions.** *The same rule, for other machines from the same family as the zeta function.* The analogous statement for the L-functions of Dirichlet characters. Mathlib has no definition of it; the three Dirichlet statements in Alpöge's proof are his own ([context](CONTEXTO-ALPOGE.en.md)).

**Junk value.** *What a calculator shows when you ask it something that has no answer, like dividing by zero.* The value Mathlib gives a function at a point where it is not defined in the usual sense, such as `riemannZeta 1` or `LFunction 1 1`. TC018-m3 proves in Lean that `LFunction 1 1` is never 0.

**Clay Mathematics Institute.** *The organization that published the official text of the problem and offers a prize to whoever solves it. The prize is not given by a computer: the Institute decides, with its own rules.* Its official statement of the problem is E. Bombieri's description ([docs/INVENTARIO.md](INVENTARIO.md), in Spanish). This repository claims no Millennium Prize result.

**Odlyzko's tables, FLINT.** *A famous list of zeros, and a calculator that can be trusted with many digits.* Odlyzko's published tables of zeros (`zeros1`, `zeros6`), and FLINT, a library that computes with interval arithmetic (each result comes with an error bound). TC003 and TC003C compare them.

## Lean and its tools

**Lean.** *A language where every step of a proof is written so precisely that a computer can check it.* A proof assistant and programming language. Alpöge's proof uses `leanprover/lean4:v4.33.1`.

**Mathlib.** *A huge shared library of mathematics already checked by Lean.* The community library of mathematics in Lean. Alpöge's proof depends on Mathlib commit `0df444a`; the earlier tests here used v4.36.0.

**Statement.** *The sentence you promise to prove, before you start.* The type of a theorem: what it claims. In Alpöge's proof the statements are in `Statements.lean`, which imports only Mathlib.

**Build, compile, Lake.** *Checking that the homework is complete and readable. It does not mean the answers are right.* Lake is Lean's build tool; `lake build` elaborates every file and has the kernel check every declaration. A build with exit 0 is not enough on its own: `sorry` and axioms also build.

**`.olean`.** *The checked homework, saved so nobody has to check it again.* The compiled file Lean writes for each module. It also stores data such as the list of axioms each constant uses. `.olean.private` holds the private parts and `.ilean` holds information for the editor.

**Mathlib cache (the Mathlib you download from the internet).** *The Mathlib library, already checked and ready to use. It is not copying someone else's homework: it is using the library that was already checked, like using a dictionary instead of writing one yourself. Alpöge's own 175,187 files were compiled here, piece by piece (B1).* Prebuilt Mathlib `.olean` files that Lake can download instead of building them. B1 used it, by Cristian's decision. TC022a found that its public files are identical to a build from source, but some private files are not.

**Kernel.** *The teacher who checks every step, one by one.* The small part of Lean that gives the final yes or no on each declaration. Everything else in Lean can have bugs without breaking the verdict, as long as the kernel is right.

**Axiom.** *A "trust me": something the proof uses without proving it.* A statement accepted without proof. Lean's three standard axioms are `propext`, `Classical.choice` and `Quot.sound`; a proof that uses any other has to be explained.

**`#print axioms`.** *Asking the homework which "trust me" steps it used. It only shows the ones it used: a "trust me" kept in another piece, which nothing uses, does not show up. It is like a pair of scissors forgotten in a pocket of the suitcase: someone who only checks what was used on the trip does not see them; you have to check the whole suitcase (every piece) (finding 14).* The Lean command that lists the axioms a constant depends on. Finding 1 showed that it reads a list stored when compiling and does not walk through the proof; that is why TC017 recomputed the axioms from the proofs with its own tool, `axiomas-entorno`. Finding 14 (TC020-b) showed that it does not see a false axiom compiled inside `Main`'s import closure that the theorem does not use; a walk over the whole environment (`axiomas-entorno-c`) does.

**`sorry`, `sorryAx`.** *A blank space in the homework. The name is like saying "sorry, I didn't do this part".* `sorry` is Lean's placeholder for a missing proof; it compiles, with a warning, and leaves a dependency on the axiom `sorryAx`. A proof that depends on `sorryAx` is not finished.

**`native_decide`.** *Letting a calculator answer instead of the teacher.* A tactic that trusts compiled code instead of the kernel. In Lean 4.33.1 each use leaves a new axiom named `<theorem>._native.native_decide.ax_1_1`, not `Lean.ofReduceBool` (finding 3).

**Export, lean4export.** *Copying the whole homework into one plain list that other teachers can read.* lean4export writes the constants a theorem depends on, with their types and values, to a text file that other kernels can read. Here: commit `15f6055` (tag v4.33.0). The export of `Main` passed 23 GB without finishing (finding 13).

**Closure.** *Everything a theorem uses, and everything those things use, all the way down.* The set of constants a declaration depends on, directly or indirectly. The closure of the 5 theorems of `Main` has 1,478,243 constants (TC017-c) and more than 402 million expressions (TC021).

**Comparator.** *A program that checks that the answer is to the exact question (the sentence you promised to prove, not an easier one) and calls two teachers to check it.* A Lean FRO tool that takes a fixed statement (the challenge) and a proof (the solution), exports the solution and checks it with Lean's kernel and nanoda, allowing only the permitted axioms. Here: commit `3927ad3` (tag v4.33.0). It keeps the whole export in memory, which is why it could not finish on `Main` (finding 12).

**landrun, sandbox.** *A locked room where you run a program so it cannot touch anything else.* landrun restricts what a process can read and write using Linux Landlock. Comparator asks for it; on the Mac mini TC019-a ran without it (`fake-landrun.sh`), declared.

**nanoda.** *A teacher from another school, who learned on their own. It matters because if two teachers who learned in different ways say the same thing, it is harder for both of them to get the same thing wrong.* A kernel for Lean written separately in Rust (`nanoda_lib` `0da9f98`). It reads the export. In TC019-a it refused a bad solution by crashing (`panicked … assertion failed`) instead of with an error message.

**lean4lean.** *A teacher-program written in another programming language, who learned from the same book as Lean's teacher.* A Lean kernel written in Lean (`f38a450`, branch `arena-v4.33.0`). Its README says it is derived directly from the C++ implementation, so it counts only as partly independent (TC021 pre-registration).

**con-leche, con-ron.** *Two more teachers we have not been able to invite yet.* Verified kernels that Lean FRO announced in October 2026. They come with Lean versions later than v4.33.1, and it was not checked whether they read this export. Third parties say they accept Alpöge's proof; we have not measured it.

**`leanchecker --fresh`.** *The same teacher checking the homework again from a blank page.* A Lean tool that rechecks finished `.olean` files from scratch. It uses Lean's own kernel again, so it is not an independent kernel.

## The QA method

**Guard (guardián).** *The taster who has to notice when the soup is wrong.* Any check whose job is to catch a fault: a hash list, `verificar.py`, a text scanner, an axiom allowlist, Comparator.

**Mutant, mutation testing.** *A copy with a mistake hidden on purpose, to see if the taster notices.* A copy of code, data, a statement or a proof changed on purpose (for example ½ → ⅓). If a guard detects it, the mutant is "killed". This is how we test the testers (the WAR paradigm in [PLAN.en.md](../PLAN.en.md)).

**PASS, KILLED, SURVIVED, EQUIVALENT, INFRA.** *Right, caught, missed, harmless, and "the computer could not finish (memory, time)", which does not mean it broke.* PASS: a correct version passed, as it should. KILLED: a mutant was caught. SURVIVED: a mutant got through; it is published, never hidden. EQUIVALENT: the mutant does not change the meaning. INFRA: the step could not decide because the infrastructure failed (for example, out of memory), which is not a verdict.

**Control.** *A test where you already know the right answer, to check that the test itself works.* A case with a known result that is run next to the real one. If the control fails, the test is invalid (as happened in B).

**Pre-registration (registro previo).** *Writing down your guess before you look, so you cannot change it afterwards.* A file in `prereg/` with the hypotheses, the predictions (often with a probability), the controls and the rules, committed to git before the run. `tools/evidencia.py` refuses to run if it is not committed.

**Receipt (recibo).** *The ticket that proves what was run, with what, and what came out.* A `*.run.json` file written by `tools/evidencia.py`: the command, the inputs and outputs with their SHA-256, the exit code, the machine, the times and the commit of the pre-registration. `verificar.py` checks every receipt.

**Hash, SHA-256.** *Like the fingerprint of a finger, but for a file: change one letter and almost the whole fingerprint changes.* A 256-bit digest of a file's bytes. The repository uses it to show that a file is the one that was recorded.

**Merkle manifest, Merkle root.** *One fingerprint for all the files together, built from the fingerprints of each one.* `tools/merkle.py` lists the SHA-256 of every file under `evidence/`, `experiments/`, `prereg/` and `plan-externo/` (`trazabilidad/MANIFIESTO.sha256`) and combines them into a single root (`trazabilidad/merkle.json`). The file path enters each leaf, so renaming a file changes the root.

**Data version, fingerprint (huella).** *Two short codes: which data you checked, and what you got.* `verificar.py` prints both. The data version comes from the data files; the fingerprint combines it with the result of the six checks. Two people with the same data version and the same fingerprint got exactly the same result.

**Gherkin, user story.** *Telling each test as a short story: given this, when that, then this must happen.* The scenarios in `features/` use `Dado` / `Cuando` / `Entonces` / `Pero` (Given / When / Then / But), with tags such as `@cumple` or `@falla` ([features/README.en.md](../features/README.en.md)).

**Software tester, QA.** *Someone whose job is to look for mistakes in programs before people use them. Cristian is one; he is not a mathematician.* QA (quality assurance) checks software against what it promises, with tests designed to make it fail. This repository applies that method to the evidence around the Riemann hypothesis.

**Independent review, independent reproduction.** *Someone who is not us, with their own computer, checking the same thing.* A check made by a person who is not the author and does not depend on the author's setup. Everything in this repository was run by AI assistants at Cristian Guerra's request, so none of it is independent.

## The machines

**Memory (RAM), GB.** *Memory is not the space for photos on a phone: it is the table where the computer is working right now. A GB (gigabyte) is a measure of how much fits: roughly a billion letters. On war we leave 40 of the 64 GB to Lean, because Windows, which runs the computer, needs its share too: if it runs out, the connection we use to give war orders gets cut.* RAM is the working memory of a machine; a GB is 10⁹ bytes. On war, WSL gets 40 GB of the 64 GB of RAM, plus 64 GB of swap (`experiments/TC021/RESULTADOS.md`). B1-b ran with 48 GB; with 48 GB, Windows was left with too little free memory and sshd dropped the connections, so the cap went back to 40 GB (`docs/TRASPASO.md`, FINDINGS F26).

**war.** *war and guerra are the names of two of Cristian's computers. war is the big one, where the heavy work runs.* A Windows machine with 64 GB of RAM that runs Linux through WSL. B0, B1-b, TC015, TC017-c, TC019-b2 and TC021 ran there.

**guerra.** *war and guerra are the names of two of Cristian's computers. guerra is the other one, used to try things on Linux.* A second Windows machine with WSL (Ubuntu 24.04). TC022a-L, TC024 and TC025 ran there.

**Mac mini.** *A smaller computer, for the work that only needs Mathlib.* An Apple M2 Pro with 16 GB. TC017-macmini-b, TC018, TC019-a, TC022a and TC023 ran there.

**Linux, WSL, swap, committed memory.** *Linux is another system for running computers, like Windows or the one on your phone. WSL is Linux living inside Windows. Swap is extra memory borrowed from the disk: the floor. Committed memory is memory already promised (set aside): what Windows has already promised to programs.* WSL is the Windows Subsystem for Linux; its memory cap is set in `.wslconfig`. Swap is disk space used as slow memory; a program that lives in swap can stop making progress (finding 13). Committed memory is what Windows has promised to programs; on war, sshd dropped connections when it ran low, even with free physical memory (FINDINGS F26).
