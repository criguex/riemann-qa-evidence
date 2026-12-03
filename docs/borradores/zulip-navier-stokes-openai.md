# Borrador · reply en el hilo de la verificación de Navier-Stokes de OpenAI (Zulip de Lean)

Hilo: https://leanprover.zulipchat.com/#narrow/channel/113488-general/topic/Independent.20verification.20of.20OpenAI.20NavierStokesAndEuler · Reply al final. Lo publica Cristian desde su cuenta.

**Por qué este hilo:** ahí Sebastián Rodrigo publicó su verificación (8-sep) y Bilal preguntó justo lo que resuelve `scientific-qa-evidence`: si la condición de Clay (derivadas parciales mezcladas) es la misma que la de Lean (`iteratedFDerivWithin`). Luigi Massacci escribió una versión más literal de Clay, Mirek Olšák publicó el diff de Formal Conjectures contra OpenAI, Sébastien Gouëzel dijo que el enunciado es fiel a Clay y Palomar registra el kernel de Lean, nanoda y con-ron. Datos: `README.md`, `bridges/README.md`, `bridges/K0_REVIEW.md` y `evidence/formal/clay-lean-risk.md` de `scientific-qa-evidence` (`main`, `0cfb027`).

```
Hi all. I'm Cristian, a software tester (QA), not a mathematician. I know Sebastián, Mirek, Luigi and others checked this before me, and Palomar lists Lean's kernel, nanoda and con-ron, so I'm not bringing a new verdict.

What I'd like to share is a software-testing angle on the question Bilal raised above (does the Lean statement say what Clay's text says?), and a way to make the whole check repeatable for people outside the field. With an AI assistant (Claude Code):

- I wrote Clay's text in Lean as literally as I could (coordinates, partial derivatives along basis vectors, multi-indices as lists of directions, one-sided time derivatives) and proved in Lean that OpenAI's theorems imply Clay's (C) and (D) as written there. Of 16 clauses, 6 match directly, 9 match through standard facts (now proved as Lean lemmas), and 1 depends on interpretation: the erratum on periodic pressure in (D).
- I sabotaged the challenge statement on purpose: six one-symbol changes were all refused by Comparator, and a comment-only change passed, as it should.
- Every test was written down before it ran, every run left a sealed receipt, one command recomputes a fingerprint, and my mistakes stay in the log.

The literal Clay file has not been reviewed by anyone independent. If someone who knows the PDE side could look at it, there is a 14-point review sheet: https://github.com/criguex/scientific-qa-evidence/blob/main/bridges/K0_REVIEW.md. Luigi's alternative formalization above would be a natural one to compare it with.

https://github.com/criguex/scientific-qa-evidence
(the same method on Alpöge's RH proof: https://github.com/criguex/riemann-qa-evidence)
```
