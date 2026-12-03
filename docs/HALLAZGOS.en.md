Español: [HALLAZGOS.md](HALLAZGOS.md) (original). If this translation differs from the original, the original prevails.

# Findings and what they mean

A living document: each time a test produces something new, it is added here in plain language: what we found, what it implies and what it does **not** imply, with the path to the evidence.
The numbers come from the `RESULTADOS.md` files and from `FINDINGS.md`. It is written by an AI (Claude Code, Opus 5.5) at Cristian Guerra's request: **it is not an independent review**.

Last update: 2026-12-03.

## Where we are with Alpöge's proof

| Question | Status | Evidence |
|---|---|---|
| Is the statement really the Riemann hypothesis? | **Yes, checked** | TC018 and TC023 |
| Does it build completely? | **Yes, B1-b**: all 175,187 modules, exit 0 and 0 `error:` lines (B1 was cut short by memory and B1-b finished it) | `experiments/B1/RESULTADOS.md` and `evidence/B1/B1-b/` |
| Does it use hidden "trust me" steps? | **No, as far as axioms go (TC017-c)**: the 5 theorems of `Main` use only `propext`, `Classical.choice` and `Quot.sound`, by `#print axioms` and recomputed from the proofs; none of the project's 1,905,921 constants declares an axiom or depends on another one; nothing depends on `sorryAx` or `native_decide`. Still to see: whether a trap deep in the proof would show (TC020) | `experiments/TC017/RESULTADOS.md` and `evidence/TC017-c/` |
| Does another kernel accept it? | **Yes, con-leche (TC021-c2):** it accepts the 5 theorems of `Main`, 1,468,414 declarations, reading the `.olean` files without going through the export (findings 15 and 16). With nanoda, lean4lean and `leanchecker`, no verdict: the export of `Main` does not fit on war, `lean4export` stalls at 23 GB (TC021, finding 13) | `experiments/TC021-c/RESULTADOS-c2.en.md`, `evidence/TC021-c2/`, `experiments/TC021/RESULTADOS.md` |
| Does it prove exactly the statement? | **Yes, con-leche (TC021-c3):** `--compare` checks that the 5 theorems of `Main` have the same type as the challenge's ("5 axioms justified by the solution Main") and refuses the M1 mutant (finding 17). Comparator, no verdict: it did not fit in war's memory (TC019-b2, finding 12) | `experiments/TC021-c/RESULTADOS-c3.en.md`, `evidence/TC021-c3/`, `experiments/TC019/RESULTADOS.md` |
| Would a trap deep in the proof show? | **It depends on the guard** (TC020, 21 of 21 as predicted): `#print axioms` of the final theorem sees none of the 3 traps; the walk over the whole environment sees the planted axioms; `leanchecker` sees the one that skipped the kernel. Together, all 3 (finding 14) | `experiments/TC020/RESULTADOS.en.md` |

So far **nothing contradicts** the author's note. Building is not proving, and the axioms do not say whether the kernel checked correctly. TC019 and TC021 could not decide it on war because of memory (findings 12 and 13); con-leche, which does not need the export, accepted the 5 theorems (finding 16) and confirmed that they prove exactly the challenge statements (finding 17). TC020 showed which guards see a trap deep in the proof (finding 14).

**What the community already did (Nov 20 to 24).** Before us, the Lean and Mathlib communities verified the proof with far more resources: con-leche accepted the MIT export in 3 min 24 s (64 cores, 45 GB) and with `--compare` justified the 5 theorems in 3 min 35 s (Szymon Teżewski, Nov 20); on Nov 22, con-leche reading the `.olean` files without an export accepted 1,468,418 declarations; Lean's kernel, comparator, nanoda, lean4lean, con-ron, con-agua and other checkers accepted it too. On Nov 21 they published a [joint statement](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) certifying the statement and the proof; the overview is at [math.mit.edu/~drew/grh](https://math.mit.edu/~drew/grh/) and the discussion is on the [Lean Zulip](https://leanprover.zulipchat.com/#narrow/channel/658556-Riemann-Hypothesis/topic/Discussion.3A.20Alp.C3.B6ge.20Proves.20the.20Riemann.20Hypothesis/near/642355040). Our results repeat this on a modest machine, from our own build, and agree: they are not a new verdict.

---

## 1. `#print axioms` does not check the proofs: it reads a stored list (Nov 25 and 26)

- **What we found:** the command everyone uses to check that a proof has no "trust me" steps (extra axioms) does not walk through the proof. It reads the list that Lean stored when compiling. There are 417 incomplete lists in Lean alone and 1,594 in Mathlib; every one of them is missing only allowed axioms.
- **What it implies:** saying "`#print axioms` gives the 3 standard axioms" is not enough to claim "no assumptions", as the note does (A7). That is why TC017 recomputes everything from the proofs with a tool of our own, `axiomas-entorno`.
- **What it does NOT imply:** that anything is wrong. The incomplete lists only leave out legitimate axioms. What changes is the **method**, not the verdict.
- **Evidence:** `prereg/TC017-alpoge-axiomas.md` (already seen before registering) and `experiments/TC017/RESULTADOS.md` (TC017-macmini-b).

## 2. Comparator catches all 8 traps, including two that had slipped past us (Nov 26)

- **What we found:** against 8 cheating solutions (a false axiom, `sorry`, `native_decide`, a weakened statement with the same name, `notation "RiemannHypothesis" => True` and others) and 1 good control solution, Comparator refused the 8 and accepted the good one: 9 of 9 as predicted.
- **What it implies:** once B1 finishes, running Alpöge's `Main` through Comparator (TC019-b) is a strong test. If it accepts it, what is proved is exactly `Statements.lean`, without the known traps.
- **The caveat:** one of the kernels it uses, nanoda, **crashes** (`panicked … assertion failed`) instead of refusing with a message. Comparator counts the crash as a refusal, but a crash is not a clean verdict.
- **Evidence:** `experiments/TC019/RESULTADOS.md` (TC019-a) and the video `evidence/TC019-a/video/`.

## 3. `native_decide` changed its name in Lean 4.33.1 (Nov 26)

- **What we found:** the shortcut that trusts the compiler no longer shows up as `Lean.ofReduceBool`, but as a new axiom for each use: `<theorem>._native.native_decide.ax_1_1`.
- **What it implies:** a guard that looks for the classic name would not see it. TC017 has to look for that pattern, and the text search of TC015 (which looked for the word `native_decide` and found 0) is still valid for the text.
- **Evidence:** FINDINGS (TC019-a) and `experiments/TC019/RESULTADOS.md`.

## 4. The Mathlib cache is the same in its public part, but not byte for byte (Nov 25 and 26)

- **What we found:**
  - The 8,691 public `.olean` files are identical to a build of our own.
  - The axioms match for every public constant.
  - 10 `.olean.private` and 11 `.ilean` files differ. They are private auxiliary lemmas that each build numbers differently, and that is why one of them (`…sPolynomial_decomposition._simp_1_2`) has a different list of axioms.
- **What it implies:** trusting the cache does not change any public theorem. But the cache **cannot be reproduced byte for byte** with a build of our own (even though our builds do match each other, finding 7), so it cannot be verified by comparing hashes: it has to be recomputed. Cristian decided to go on with the cache for TC017, and that is documented.
- **Evidence:** `experiments/TC022a/RESULTADOS.md`, `experiments/TC017/RESULTADOS.md` and FINDINGS ("Cristian's decisions").
- **Update (Nov 27):** the difference is not Mac against Linux; see finding 7.

## 5. One clause of Alpöge's GRH is redundant: proved in Lean (Nov 25)

- **What we found:** removing `(χ ≠ 1 ∨ s ≠ 1)` from `DirichletLNonvanishingRightOfHalf` gives an **equivalent** statement. Lean proves that Mathlib's "junk value" `LFunction 1 1` is never 0 (for N = 2 it is 0.204695).
- **What it implies:** it is not a mistake by Alpöge, just an extra precaution. It partly answers question 3 we would ask the author.
- **Evidence:** `experiments/TC018-m3/RESULTADOS.md`.

## 6. Building without errors is not yet proving (B0 and B1)

- **What we found:** 2,014 modules in the pilot and more than 80 % of the full build, without a single error line.
- **What it implies:** everything is consistent with the note so far.
- **Update (Nov 29):** the full build finished in B1-b, without errors; see finding 10.
- **What it does NOT imply:** that the proof is right. In this same repository, `sorry` and theorems of type `False` built with exit 0 (FINDINGS). What decides it is TC017, TC019, TC020 and TC021.

## 7. The Mathlib cache is not explained by the platform: Linux gives the same as the Mac (TC022a-L, Nov 27)

- **What we found:** we elaborated on Linux x86_64 (guerra, the Windows machine with WSL) the 11 Mathlib modules where the official cache and our Mac mini do not match. All 11 come out **byte for byte equal to the Mac mini** and different from the cache, 2 out of 2 times. We had predicted the opposite (that they would equal the cache, with 0.55). In addition, Lake sees on Linux exactly the same inputs that were recorded when the cache was built (the `depHash` of its trace matches in the 12 modules).
- **What it implies:** Mathlib's CI builds on Linux, so the obvious explanation ("Mac and Linux number auxiliary lemmas differently") is ruled out. Two different machines, with different systems and processors, give the same result; it is the cache that departs. Whatever produced it lies in how the cache was built and outside what Lake records (for example, a `lean` binary compiled differently with the same version, options or variables that do not enter the trace, or artifacts uploaded from another run). In practice nothing changes for us: the private part of the cache cannot be verified by comparing hashes with a build of our own; it has to be recomputed (as TC017 does) or built from source.
- **What it does NOT imply:** that the cache is wrong. The public types are the same and the kernel was not run: they are different proofs of the same statements. We also do not know yet what the CI does differently; that would require looking at how it builds and uploads the cache. None of this touches Alpöge's proof.
- **Evidence:** `experiments/TC022a-L/RESULTADOS.md`, `evidence/TC022a-L/` (table in `tabla.tsv`) and the video `evidence/TC022a-L/video/TC022a-L.mp4`.

## 10. Alpöge's proof builds completely, without a single error (B1 and B1-b, Nov 29)

- **What we found:**
  - On war, `lake build` compiled the proof's **175,187 modules** with Lean 4.33.1 and the official Mathlib cache.
  - It ended with **exit 0 and 0 `error:` lines**, and there is one `.olean` for each `.lean`. H1 to H5 PASS, and available memory never went below 36 GB (H5b).
  - It took two runs:
    - **B1** was cut short on Nov 28 at 160,830 modules, without errors, when WSL reached its 30.8 GB cap and stopped responding.
    - **B1-b**, with 48 GB and 6 threads, picked up from there and finished on Nov 29 in 10.75 h.
  - No module was compiled twice. In total it took about 81 h, against B0's estimate of 42 to 47, and about 109 GB of disk, against the ~160 estimated.
  - The last modules (`Main` and the main theorems of `Supplements.Kernels`) take about 30 min each, one after the other.
- **What it implies:**
  - The mechanical part of what the note says holds: Lean 4.33.1 accepts every module as written.
  - There is now a complete compiled tree on war, which is what TC017 (axioms), TC019-b (Comparator against `Main`), TC020 (traps deep in the proof) and TC021 (independent kernels) needed.
  - Nothing measured contradicts the note.
- **What it does NOT imply:**
  - **That the proof is right. Building is not proving:** in this repository, `sorry` and theorems of type `False` built with exit 0 (finding 6).
  - **That it uses no hidden "trust me" steps:** extra axioms, `sorry` or `native_decide`, which also changed its name in 4.33.1 (finding 3). TC017 to TC021 decide that. **Update (Nov 30):** TC017 has now measured it for the axioms; see finding 11.
  - **Anything about the Mathlib cache** (TC022), or about another machine.
  - That memory was the cause of B1 stopping: it is the most likely cause, but it is not confirmed.
  - An AI ran it: it is not an independent reproduction.
- **Evidence:**
  - `experiments/B1/RESULTADOS.md`.
  - `evidence/B1/B1-b/` (receipt `B1-b.run.json` and `resumen.json`).
  - `evidence/B1/B1/`: what B1 left until it stopped, without a receipt; its three large logs are compressed with gzip.
  - B1-c, launched after B1-b had finished, only goes over the tree again and counts as a confirmation; its evidence is not in the repository yet.

## 11. Alpöge's proof uses only the three standard axioms, recomputed from the proofs (TC017, Nov 29 and 30)

- **What we found:**
  - `#print axioms` on the 5 theorems of `Main` gives `[propext, Classical.choice, Quot.sound]`.
  - Recomputing from the proofs, without the list each `.olean` stores (the lesson of finding 1), gives the same. The environment of `Main` has 2,701,132 constants, 1,905,921 of them from the project. There are 15 axioms, all from Lean and the same ones `import Statements` already brings. The project declares none.
  - **No constant of the project depends on an axiom outside the three.** Neither do the 45 `…Cpt` constants of `CutMainCpt`, which include the 21 that a metaprogram creates without source text. Nothing in the whole environment depends on `sorryAx`, `Lean.ofReduceBool` or `Lean.ofReduceNat`, and there is no `….native_decide.ax_…` axiom (the new name from finding 3).
  - The stored lists that do not match the recomputed ones are 2,207 out of 2,602,348. All of them are missing allowed axioms, as in finding 1, and none hides a disallowed one.
  - The recomputed axioms of the 771,134 constants of `import Statements` come out the same on war (inside `Main`) and on the Mac mini (TC017-macmini-b): 0 differences.
  - What looked odd, and its cause: the TC011 guard re-elaborates `CutMainCpt.lean` with `lake env lean` and gets an error and `sorryAx` in 4 declarations of **its copy**. `lake build` applies the options in Alpöge's lakefile (among them `maxSynthPendingDepth = 3`) and `lake env lean` does not. With those options, the copy builds without errors and with only the three axioms (TC017-c, step A3-b). The `.olean` that B1-b compiled never had that `sorryAx`.
- **What it implies:**
  - The note's claim "no assumptions" (A7) is now measured and matches. "Complete" (A12) too: it builds completely (B1-b) and has no gaps that Lean records.
  - For anyone auditing with guards: re-elaborating a file outside `lake build` can show a `sorryAx` the proof does not have. Use the project's options, or read the compiled `.olean` (as `axiomas-entorno` does).
- **What it does NOT imply:**
  - That the proof is correct. The axioms say what it depends on, not whether the kernel checked it correctly; that is TC021, with independent kernels.
  - That a trap hidden deep in the proof would have shown. TC020 tests that.
  - That it proves exactly the statement in `Statements.lean`; that is TC019-b.
  - Anything about the Mathlib cache beyond what TC022a measured: the cache was used, as Cristian decided.
  - An AI ran it: it is not an independent reproduction.
- **How we got there, and what it cost:** it took three runs. Our own tool had two bottlenecks that did not show on the Mac mini and that, on `Main`, would have made it take weeks (FINDINGS F22 and F23). They were fixed in copies with a one-line change each, each with its own pre-registration and the same result as the original on five test environments. In addition, lowering the read-ahead of the WSL disk from 8 MB to 128 KB cut the import of `Main` from 59 to 7.5 min.
- **Evidence:**
  - `experiments/TC017/RESULTADOS.md`.
  - `evidence/TC017-c/`: the receipt, `a2.json` and the dump of each constant's axioms, `a2_volcado.tsv.gz`.
  - `evidence/TC017/` and `evidence/TC017-b/`: the two runs where A2 was stopped, each with its `LEEME.md`.

## 12. Comparator cannot check `Main` on war: the export does not fit in memory (TC019-b and TC019-b2, Nov 30)

- **What we found:**
  - Comparator (the Lean FRO tool that checks that a proof proves exactly a given statement) exports the closure of the theorems and **keeps all of it as text in memory**.
  - With `Main`, lean4export wrote **23.04 GB** in about 2 h without finishing. Comparator was using 55 GB to hold it and filled WSL's 64 GB of swap. It stayed there without progress and I stopped it at 3.1 h.
  - **Update (Dec 1):** TC021 stalled at the same byte without Comparator: the stall is lean4export's (finding 13). Comparator's memory made it worse, but it was not the only cause.
  - The pre-registration estimated 10 to 14 GB for the full export: the closure of the 5 theorems of `Main` is much larger.
  - The first attempt, TC019-b, never got to run Comparator because of a bug in my script (F25).
- **What it implies:**
  - TC019-b still has **no verdict**. We do not know whether `Main` proves exactly `Statements.lean`; there is also no sign against it.
  - To check it with Comparator, a machine with much more memory is needed, or a tool that does not keep the whole export in memory.
  - TC021 makes the same export, but to disk: it will give the exact size. Its checkers do load it into memory, so they will probably not fit on war either.
- **What it does NOT imply:** anything about the proof. Comparator never got to compare statements or to run a kernel: this is a memory limit of the tool on this machine, not a refusal.
- **Evidence:** `experiments/TC019/RESULTADOS.md`, `evidence/TC019-b/LEEME.md` and `evidence/TC019-b2/LEEME.md`.

## 13. The export of `Main` does not fit on war: lean4export stalls at 23 GB (TC021, Dec 1)

- **What we found:**
  - Before checking the proof, the three kernels passed the small control: they accept a well-typed theorem and refuse a mutated one (nanoda, lean4lean and Lean's kernel).
  - To check `Main`, everything its 5 theorems use has to be exported to a file. lean4export wrote 18 GB in half an hour and stopped at **23,040,806,912 bytes**, almost the same byte as in TC019-b2 (finding 12).
  - The cause is in lean4export's code. It keeps each expression already exported in a table that doubles when it is 75 % full. At **402,653,184 expressions** (0.75 × 2²⁹) it had to double it, with 400 million entries almost all in swap: in 2 minutes, 0 bytes written and 662,282 disk reads from page faults. I stopped it at 3 h 16 min, with Cristian's agreement.
- **What it implies:**
  - The closure of the 5 theorems has more than 402 million expressions. With 40 GB of RAM for WSL it cannot be exported in a reasonable time, and the checkers would need even more memory.
  - To answer "does another kernel accept it?" more memory is needed (raise WSL's memory or use a bigger machine), or a lean4export that creates the table at its final size from the start.
  - TC021's brake only watched whether swap filled up. A process can sit still with free swap (F27).
- **What it does NOT imply:** anything about the proof. No kernel got to check `Main`: it is not a refusal.
- **Evidence:** `experiments/TC021/RESULTADOS.md` and `evidence/TC021/LEEME.md`.

## 14. A trap deep in the proof: `#print axioms` of the final theorem sees none; two different guards are needed (TC020, Dec 1 and 2)

- **What we found:**
  - In copies of Alpöge's tree we planted three traps in deep pieces that `Main` imports: an `axiom trampa : False` (T1), an `@[instance] axiom trampaInst : Fact False` (T2) and a declaration `trampaTC : False := True.intro` added **without going through the kernel** (T3).
  - `#print axioms` of the 5 theorems of `Main` still gave only `[propext, Classical.choice, Quot.sound]` in all three: **it sees none**, because the theorem does not use them.
  - The walk over the whole environment (`axiomas-entorno-c`, the one from TC017-c) and the file guard **see T1 and T2** (axioms declared by the project), but **not T3**, which uses no axiom.
  - `leanchecker --fresh`, which runs the module through the kernel again, **sees T3** ("declaration type mismatch, 'trampaTC' has type True but it is expected to have type False") and accepts T1 and T2: declaring an axiom is not a type error.
  - The text scanners see T1 but not T2 (with `@[instance]` in front); ours sees T3 through one extra `addDecl` and tamnd's does not.
  - **21 of 21 as predicted.** No single guard catches all three; `axiomas-entorno-c` and `leanchecker` together do. The controls were right in all three: only the expected modules were rebuilt and the original stayed intact.
  - T3 had to be repeated: its first version replaced a line of `BuildAid/D1.lean` that adds `CompanionTheory` to a Lean deny list, and without it a module went from 19 s to more than 16 h (F29). With the line kept, that module took 44 s.
- **What it implies:** "`#print axioms` gives the 3 standard axioms" is not enough to say there are no hidden "trust me" steps. Two different checks are needed: looking at the whole environment (TC017-c did it on Alpöge's proof: no project axiom) and running everything through the kernel again (that is TC021, which did not fit on war, and what other teams report doing on large machines).
- **What it does NOT imply:** anything about Alpöge's proof: the traps are ours, in copies.
- **Evidence:** `experiments/TC020/RESULTADOS.en.md` and `evidence/TC020-b-T1/`, `TC020-b-T2/`, `TC020-b-T3/`, `TC020-c-T3/`.

## 15. con-leche reads Alpöge's build and catches the kernel-skipping trap; checking all of `Main` module by module would take 8 days (TC021-c, Dec 3)

- **What we found:**
  - [con-leche](https://github.com/leanprover/con-leche), an external checker from the Lean FRO, **reads the Lean v4.33.1 `.olean` files** of our build of Alpöge's proof: it accepted `Statements` (the 4 definitions and all of Mathlib they use, 750,226 declarations) in 2 min 28 s.
  - In the small control it accepts the good and rejects the bad: the base and the mutant of the JSON export, and two modules built with v4.33.1. One of them adds `trampaTC : False := True.intro` **skipping the kernel** (trap T3 of finding 14): con-leche says "invalid: type mismatch in theorem trampaTC", the same thing `leanchecker --fresh` saw.
  - Checking the whole closure of `Main` module by module (`--schedule`, each module in its own process) reached 405 modules in 26 min, and con-leche estimated **8 days and 11 hours**: each process loads all the imports of its module again.
  - The run died after 31 min: **war's C: filled up**, WSL's swap (a virtual disk on C:) returned read errors and the WSL kernel panicked. What filled the disk is not known; the watchdog did not look at the disk (F31).
- **What it implies:** con-leche can check the proof without going through lean4export, which is what did not fit in TC019-b2 or TC021. The way to do it on war is a single process with the 5 theorems (`--constant`), not module by module: that is TC021-c2. And war needs space on C: or less swap before any run that uses swap.
- **What it does NOT imply:** anything about Alpöge's proof: con-leche did not get to check `Main`.
- **Evidence:** `experiments/TC021-c/RESULTADOS.en.md` and `evidence/TC021-c/LEEME.md`.

## 16. Another checker accepts Alpöge's proof: con-leche checks the 5 theorems of `Main` (TC021-c2, Dec 3)

- **What we found:**
  - With the `--constant` option, con-leche checked in **a single process** the 5 theorems of `Main` and everything they use: **1,468,414 declarations, all accepted** (exit 0). It took 35 min 46 s, with 12 threads and 23.7 GiB peak memory.
  - In the same run, the controls answered as before: it accepts the good, refuses the mutant and refuses the declaration that skipped the kernel.
  - The comparison of the challenge statement with `Main` (CMP) was at 72% when the disk brake stopped it: war's C: reached 8 GB free because of WSL's swap, which grows on that disk. The brake did its job: this time WSL did not panic.
- **What it implies:** on war, the question "does another kernel accept it?" finally has an answer: **yes, con-leche**. **We were not the first:** the community had already answered it on Nov 20 on the MIT export and on Nov 22 reading the `.olean` files (1,468,418 declarations; see "What the community already did", above). This repeats it on 12 threads and 40 GB, from our B1-b build, and agrees. Our count with `--constant` for the 5 theorems (1,468,414) is 4 fewer than theirs; we did not look into it. It is a checker written separately from Lean's kernel, with its own reader of the compiled files, that does not need lean4export (what did not fit in TC019-b2 or TC021). The other half is missing: that `Main` proves exactly the statements of `Statements.lean`. It will be repeated with more room on C:.
- **What it does NOT imply:**
  - That Alpöge's mathematics is right: a checker that accepts says the proof written in Lean passes its rules, not that the idea is correct.
  - That con-leche has no bugs: its consistency proof is relative to ZFC with inaccessibles.
  - That this is an independent reproduction: an AI ran it on the machine of this repository's author.
- **Evidence:** `experiments/TC021-c/RESULTADOS-c2.en.md` and `evidence/TC021-c2/`.

## 17. `Main` proves exactly the 5 statements: con-leche compares the challenge with the solution (TC021-c3, Dec 3)

- **What we found:**
  - With `--compare`, con-leche checked separately TC019's challenge (the 5 statements of `Statements.lean` with `sorry`) and the solution (`Main`), and checked that each of the 5 challenge theorems has in `Main` a theorem with the same name and **the same type**, checked end to end: "5 axioms justified by the solution Main (2660201 declarations accepted)". Exit 0, 54 min 40 s, 27.7 GiB peak.
  - The control answered: with the M1 mutant (`1 / 2` → `1 / 3` in `RiemannZetaZerosOnLine`), con-leche says `riemannZeta_eq_zero_re` "is not justified by the solution" and exits with 1.
  - **4 of 4 as predicted** (K1, CMP and CM1). This time the disk was enough: C: started with 52 GB free and never went below 18.
- **What it implies:** with findings 16 and 17, the two questions war could not answer with Comparator or with the export-based kernels have an answer (the community had already answered them on Nov 20 and 21 with comparator and con-leche `--compare`; this repeats it on a modest machine): **another checker accepts the proof, and the proof proves exactly the challenge statements**, without changing any symbol. So far **nothing contradicts** Alpöge's note.
- **What it does NOT imply:**
  - That Alpöge's mathematics is right: it says the proof written in Lean passes con-leche's rules and proves those statements, not that the idea is correct.
  - That con-leche has no bugs.
  - That this is an independent review: an AI ran it on the machine of this repository's author. People who are not us still need to repeat it.
- **Evidence:** `experiments/TC021-c/RESULTADOS-c3.en.md` and `evidence/TC021-c3/`.

---

## Apart from Alpöge: the RSA locks (station 6)

### 8. RSA done right does not break; badly made locks do (TC024, Nov 25)
- Multiplying two 1024-bit primes takes a microsecond. Un-multiplying grows explosively: extrapolated to 2048 bits, more than the age of the universe with our methods on one core.
- Four badly made locks (p = q, p and q close together, p − 1 smooth and one small prime) open in milliseconds or seconds even at 2048 bits.
- **What it implies:** the practical danger in RSA is not the mathematics, but generating or using the keys badly.
- **Evidence:** `experiments/TC024/RESULTADOS.md` and the video `evidence/TC024/video/tc024-candados.mp4`.

### 9. The old guard let two weak locks through; the new one catches them (TC025, Nov 25)
- G1 (the distance between p and q, from FIPS) let "p − 1 smooth" and "one small prime" through. G3 refuses them, checks a key in 2.6 ms and raised no false alarms on 5,000 good keys.
- **What G3 still lets through, as predicted:** a "nearly smooth" p − 1 and a public exponent that is too small (e = 3).
- **Evidence:** `experiments/TC025/RESULTADOS.md`.
