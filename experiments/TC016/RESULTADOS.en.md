Spanish original: [RESULTADOS.md](RESULTADOS.md). Translated with AI assistance; if they differ, the Spanish original prevails.

# Test TC016 · Results

Pre-registration: [prereg/TC016-alpoge-vigencia-del-kernel.md](../../prereg/TC016-alpoge-vigencia-del-kernel.md), commit `be3942f`.
Run on 2026-11-25 (16:48 UTC, 12.5 s) on Cristian's MacBook Pro with `gh` against GitHub's public API (`leanprover/lean4`). An AI assistant (Claude Code, Opus 5.5) ran it at Cristian Guerra's request. Receipt: `evidence/TC016/TC016.run.json` (commit `9efdf60`, `cambios_sin_commit: true` because of TC013's uncommitted evidence; `correr.sh` was committed).

## Observed

| Tag | Commit | `src/kernel` tree |
|---|---|---|
| v4.33.0 | `d8b18978` | `2de8c5378faa02dd2d5564100ea02cd0dcaed455` |
| **v4.33.1 (Alpöge's)** | `819816b2` | `636837af92156cf17226e56106f08eb553bfb961` |
| v4.34.0 | `293d5d0c` | `636837af…` |
| v4.34.1 | `5045d005` | `636837af…` |
| v4.35.0 | `eb6cafb7` | `68ab7b95…` |
| v4.36.0 | `611c117b` | `0f94940e…` |

Commits touching `src/kernel` from v4.33.1 (2026-08-21) to v4.36.0:

| Commit | Date | Title |
|---|---|---|
| `8af42c4e` | 2026-08-25 | fix: correct lean_kernel_diag_is_enabled declaration to match generated C (#14886) |
| `2a7175c7` | 2026-08-28 | feat: remove deprecated in-kernel native reduction (#14953) |
| `f03441b0` | 2026-09-22 | chore: remove unreachable C++ code (#15268) |

## Verdicts

| | Prediction | Observed | Verdict |
|---|---|---|---|
| H1 | v4.33.1 → `636837af…` | `636837af…` | **PASS** |
| H2 | v4.34.0 and v4.34.1 = v4.33.1 | Equal | **PASS** |
| H3 · exploratory | Later changes, whether any is a soundness fix | 3 commits. By their title, **none is a soundness patch**: a C declaration, removing native reduction inside the kernel and removing dead code | Measurement |
| C1 · control | v4.33.0 ≠ v4.33.1 | `2de8c537…` ≠ `636837af…` | responds |

## What we learn

- The kernel that accepted Alpöge's proof (v4.33.1) **already includes** the 2026 soundness patches (#14806, #14807 and #14808) and is the same source as v4.34.x. It matches the table in `scientific-qa-evidence` from Oct 21.
- **A risk for the build phase:** v4.33.1 still has native reduction inside the kernel, which was removed in v4.35 (#14953). A proof that used it would depend on the axiom `Lean.ofReduceBool`. The text search (exploration and TC015) found **0** occurrences of `ofReduceBool`, `reduceBool` and `native_decide`, but only `#print axioms` on the compiled environment confirms that.
- The H3 classification comes from each commit's **title**, not from reading the diff: it remains **unconfirmed**.

## What this does NOT show

- That kernel v4.33.1 has no bugs: only that it has the known patches up to v4.36.0.
- Anything about the independent kernels (nanoda, con-leche, con-ron).
