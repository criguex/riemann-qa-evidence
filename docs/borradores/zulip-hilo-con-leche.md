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
