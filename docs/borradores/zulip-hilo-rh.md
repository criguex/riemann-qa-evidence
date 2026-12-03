# Borrador · mensaje para el hilo de la hipótesis de Riemann en el Zulip de Lean (NO publicado)

Publicar solo si Cristian lo decide, y pasarlo antes a su voz. Los enlaces a los issues van solo si se abren antes (si no, quitar esas dos menciones). Actualizado el 2026-12-03 con TC021-c2 y TC021-c3 (hallazgos 16 y 17). Cada número sale de `experiments/TC021-c/RESULTADOS-c2.md`, `RESULTADOS-c3.md`, `experiments/TC020/RESULTADOS.md` y `experiments/TC019/RESULTADOS.md`.

```
Hi, I'm Cristian, a software QA engineer (not a mathematician). With an AI assistant (Claude Code)
I've been checking the RH formalization and running negative controls on modest hardware
(WSL2, 12 threads, 40 GB RAM + 64 GB swap). This is not an independent review: the AI ran it on my
machine. Results, in case they help others reproducing it:

- con-leche (f619b39) on the full build (Lean v4.33.1, 175,187 modules), reading .olean files:
  - `--constant` with the 5 theorems of Main, in a single process: accepted 1,468,414 declarations,
    exit 0, 36 min, 23.7 GiB peak.
  - `--compare` with a challenge file (the 5 statements of Statements.lean with sorry) against Main:
    "5 axioms justified by the solution Main (2660201 declarations accepted)", exit 0, 55 min,
    27.7 GiB peak. The same compare with one symbol changed in RiemannZetaZerosOnLine (1/2 -> 1/3)
    was refused ("not justified by the solution").
  - Controls in the same runs: it accepts a well-typed theorem and refuses a mutated one, and it
    refuses a declaration added with the kernel skipped (`trampaTC : False := True.intro`).
- What did not fit on this machine: lean4export stalls at ~402M expressions with limited RAM
  (issue: <link>), and Comparator needs >55 GB here (issue: <link>). con-leche avoids the export.
  `--schedule` (one process per module) estimated 8 days on 12 threads; one process was the way.
- Recomputing axioms from the proof terms (not the stored lists that #print axioms reads) gives only
  propext / Classical.choice / Quot.sound for the 5 theorems, and no project axiom anywhere.
- Traps planted deep inside Main's closure (in a copy): `#print axioms` on the final theorems saw none
  of 3; an environment-wide axiom scan saw the two axioms; `leanchecker --fresh` saw the declaration
  that skipped the kernel. No single check saw all three; those two together did.

Everything (pre-registered predictions, commands, hashes, logs) is in <link to the repo, if public>.
If any of the planted cases would be useful for the Kernel Arena, I can contribute them.
```
