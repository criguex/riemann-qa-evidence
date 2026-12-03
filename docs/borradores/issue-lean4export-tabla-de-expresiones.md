# Borrador · issue para leanprover/lean4export (NO publicado)

Para que Cristian lo pase a su voz y lo publique él, si quiere. Datos: `experiments/TC021/RESULTADOS.md` y `experiments/TC019/RESULTADOS.md`.

**Título:** Export of a very large closure stalls at 402,653,184 expressions (visitedExprs resize) under limited RAM

```
I'm a software QA engineer auditing the Lean proof of RH by L. Alpöge. The experiments were run by an
AI assistant (Claude Code) under my supervision.

Setup: lean4export at tag v4.33.0 (15f6055) with lean-toolchain changed to v4.33.1 (the only change),
WSL2 with 40 GB RAM + 64 GB swap, running
`lake env lean4export Main -- riemannHypothesis riemannZeta_eq_zero_re LFunction_ne_zero_of_half_lt_re LFunction_eq_zero_re LFunction_eq_zero_re_of_isPrimitive`
on the fully built project (175,187 modules).

What happened: it wrote ~18 GB in the first 30 min, then stopped writing at 23,040,806,912 bytes. The last
expression id written was 402,653,120. Over 120 s afterwards: 0 bytes written, 26 s CPU, 662,282 major
page faults. A second, independent run (inside Comparator) stopped at 23,040,405,754 bytes.

Likely cause: `visitedExprs : HashMap Expr Nat := HashMap.emptyWithCapacity 10000000` (Export.lean,
line 38). 402,653,184 = 0.75 × 2^29, which is where the map would grow from 2^29 to 2^30 buckets. With
~32 GB of the process already partly in swap, the rehash becomes page-fault bound.

Not a correctness issue, only a resource one. (We worked around it for kernel checking with con-leche, which reads
the .olean files directly; other tools still need the export.) Possible mitigations: a CLI option for the initial
capacity, or documenting the RAM needed for large closures. I can share more numbers.
```
