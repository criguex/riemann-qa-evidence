# Borrador · issue para leanprover/comparator (NO publicado)

Para que Cristian lo pase a su voz y lo publique él, si quiere. Datos: `experiments/TC019/RESULTADOS.md` y, para la comparación con con-leche, `experiments/TC021-c/RESULTADOS-c3.md`.

**Título:** Memory: solution export is held in memory as text; ~55 GB for a partial 23 GB export

```
Same audit and setup as the lean4export issue (comparator 3927ad3 at tag v4.33.0, toolchain changed to
v4.33.1, landrun + systemd-run). On the RH project, Comparator held ~55 GB (RSS + swap) when lean4export
had written 23 GB of the solution export, filled the 64 GB swap, and stopped making progress; I stopped
it after 3.1 h. On small projects it worked well for us, including 9 of 9 negative controls (axiom,
sorry, native_decide, a weakened statement with the same name, `notation "RiemannHypothesis" => True`,
skipKernelTC, ...).

For comparison, on the same machine con-leche (f619b39) did the statement comparison from the .olean
files (`--olean --compare`) in 55 min with a 27.7 GiB peak, without an export.

Would streaming the export, or keeping it on disk, be feasible? Happy to test a branch.
```
