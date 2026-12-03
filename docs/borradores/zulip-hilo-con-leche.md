# Borrador · mensaje para el hilo de con-leche en el Zulip de Lean (NO publicado)

Para los autores de con-leche: cómo se comportó en una máquina modesta. Publicar solo si Cristian lo decide, y pasarlo antes a su voz. Datos: `experiments/TC021-c/RESULTADOS.md`, `RESULTADOS-c2.md` y `RESULTADOS-c3.md`.

```
Thanks for con-leche. A field report from a modest machine (WSL2, 12 threads, 40 GB RAM + 64 GB swap),
on the RH formalization (Lean v4.33.1, Mathlib 0df444a, 175,187 modules), con-leche f619b39 built
with its own toolchain (v4.36.0). The runs were done by an AI assistant (Claude Code) under my
supervision.

- Reading v4.33.1 .olean files worked: `--olean -- Statements` accepted 750,226 declarations in 2.5 min.
- `--olean --schedule --schedule-memory=30G -- Main` reached 405 modules (0.2%) in 26 min, with 9
  workers and 16 GB RSS, and estimated 8d11h. Each worker reloads the imports of its module.
- `--olean --constant=<the 5 theorems> -- Main`, one process: accepted 1,468,414 declarations in
  36 min (parse 224 s, check 2,043 s), 23.7 GiB peak.
- `--olean --compare -- Challenge Main`: accepted in 55 min, 27.7 GiB peak; with one symbol changed
  in the challenge it refused with "its type reads RiemannZetaZerosOnLine, which the solution does
  not declare alike".
- Controls: it refused a JSON-export mutant and a declaration added with the kernel skipped
  (`trampaTC : False := True.intro`, "type mismatch in theorem trampaTC").

Possibly useful for others: on a machine like this, `--constant` in one process is the practical
mode for a closure this size, and `--compare` needs about 28 GB. Happy to run a branch or share logs.
```

## Versión final, en tono familiar y humilde (3-dic, aprobada para mandar al final, después de terminar lo pendiente)

Hilo: https://leanprover.zulipchat.com/#narrow/channel/113488-general/topic/con-leche.2C.20a.20lean.20checker.20with.20a.20proof.20of.20consistency · Lo publica Cristian desde su cuenta (Reply al final del hilo). **Ojo (3-dic):** el enlace viejo terminaba en `/near/645199579`, y ese mensaje lo movió Joachim Breitner el 1-dic al tema «con-leche-hol, a HOL proof of con-leche's consistency», que es de la prueba en HOL, no del checker. El reply va en el tema original, el de arriba.

```
Hi everyone, and thank you for con-leche! I'm Cristian, a software tester (not a mathematician),
so please take this as a small field report from someone outside the field.

With the help of an AI assistant (Claude Code), I tried con-leche on the RH formalization
(Lean v4.33.1, 175,187 modules) on a fairly modest home machine: WSL2, 12 threads, 40 GB RAM.

What happened, in case it's useful:
- It read the v4.33.1 .olean files without trouble.
- `--schedule` on all of Main estimated about 8 days on this machine, so I switched to one process
  with `--constant` for the 5 theorems: it accepted 1,468,414 declarations in about 36 minutes
  (peak ~24 GB).
- `--compare` (the 5 statements with sorry vs. Main) accepted in about 55 minutes (peak ~28 GB).
  When I changed a single symbol in the challenge (1/2 -> 1/3), it refused it, as hoped.
- It also refused a small declaration I had added while skipping the kernel.

This is not an independent review, just me checking things carefully on my own machine. I may well
have misunderstood something, so corrections are very welcome. Happy to try a branch if that helps.
Logs, commands and receipts (findings 15 to 17):
https://github.com/criguex/riemann-qa-evidence/blob/main/docs/HALLAZGOS.en.md
```

## Versión 2: el método, no un veredicto (3-dic, tarde)

**Por qué cambió:** antes de publicar se buscó en Zulip y la comunidad ya había verificado la prueba entre el 20 y el 24-nov, con muchos más revisores (con-leche y `--compare` en 3,5 min con 64 núcleos, Szymon Teżewski; declaración conjunta del 21-nov; resumen en math.mit.edu/~drew/grh). La versión 1 de arriba repetía eso sin saberlo y **no se publica**. Lo que aporta Cristian es el método de pruebas de software, legible para quien no es del área.

**Dónde:** un tema nuevo en el canal «Riemann Hypothesis» (https://leanprover.zulipchat.com/#narrow/channel/658556-Riemann-Hypothesis), no dentro del hilo de con-leche (es del checker) ni del hilo de discusión de la prueba (ya muy largo). Título propuesto: «A software-testing audit of Alpöge's proof: pre-registered tests and planted traps». Lo publica Cristian desde su cuenta.

```
Hi everyone. I'm Cristian, a software tester (QA), not a mathematician. I know the community
verified Alpöge's proof on Nov 20-24 (thanks to everyone involved; the joint statement and
Drew's page are great), and I'm not bringing a new verdict.

What I'd like to share is a different angle: how methods from software testing can make an
audit like this readable and repeatable for people outside the field. With an AI assistant
(Claude Code), I treated the proof as a system under test:

- Every test was written down and committed before it ran, with a prediction and a probability.
- Planted traps (mutants) test the guards themselves. For example: text scanners missed 3 of 10
  traps; an `axiom : False` planted deep in the import closure is invisible to `#print axioms`
  of the final theorem (it does not use it) but caught by a walk over the whole environment;
  a declaration added while skipping the kernel was caught only by re-checking (`leanchecker`,
  and later con-leche). No single guard caught all three.
- Sealed receipts (SHA-256 and a Merkle root) and one command that prints a fingerprint, so anyone
  can check they got exactly the same thing.
- Our own mistakes are logged (31 so far), and the results are also explained for a 10-year-old.

On one home machine (12 threads, 40 GB) we got the same answers as the community: the full build
passes, only the 3 standard axioms, con-leche accepts and `--compare` justifies the 5 statements.

https://github.com/criguex/riemann-qa-evidence
(the same method on the Navier-Stokes formalization: https://github.com/criguex/scientific-qa-evidence)

If anyone finds this approach useful, or sees something wrong in it, I'd be grateful for a look.
```
