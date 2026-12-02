# Borrador · mensaje para el hilo de la hipótesis de Riemann en el Zulip de Lean (NO publicado)

Publicar solo después de abrir los dos issues (y poner sus enlaces), y solo si Cristian lo decide. Pasarlo a su voz. Actualizado con TC020 (hallazgo 14).

```
Hi, I'm Cristian, a software QA engineer (not a mathematician). With an AI assistant (Claude Code) I've
been running negative controls around the RH verification on modest hardware (40 GB RAM). Notes that
may help others reproducing it:

- lean4export stalls at ~402M expressions with limited RAM (issue: <link>), and Comparator needs
  >55 GB for this project (issue: <link>). The con-leche .olean mode may avoid both.
- Comparator caught 8 of 8 planted cheats on a small project and accepted the honest control.
- Recomputing axioms from the proof terms (not the stored lists that #print axioms reads) gives only
  propext / Classical.choice / Quot.sound for the 5 theorems and no project axiom anywhere.
- Traps planted deep inside Main's closure (in a copy): `#print axioms` on the final theorems saw none
  of 3; an environment-wide axiom scan saw the two axioms; `leanchecker --fresh` saw the declaration
  that skipped the kernel. No single check saw all three; those two together did.

If any of these planted cases would be useful for the Kernel Arena, I can contribute them.
```
