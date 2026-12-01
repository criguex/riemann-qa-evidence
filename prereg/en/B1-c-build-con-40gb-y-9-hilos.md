Translation of [prereg/B1-c-build-con-40gb-y-9-hilos.md](../B1-c-build-con-40gb-y-9-hilos.md), registered on 2026-11-28. Translated with AI assistance after registration; the Spanish original is the registered document and prevails.

# Test B1-c · Full build of Alpöge on war, with 40 GB, cache reclaim and 9 threads

Registered on 2026-11-28, before restarting WSL and before relaunching.
Readable version: `@B1-c` scenarios in [`features/alpoge/08-build-completo.feature`](../../features/alpoge/08-build-completo.feature).

AI use: written by an AI assistant (Claude Code on Cristian's Mac, Opus 5.5) at the request of Cristian Guerra, who approved the adjustment («adelante con todo», "go ahead with all of it", Nov 28). **It is not an independent reproduction.**

## What happened with B1-b (declared)

- B1-b (`prereg/B1-b-build-completo-con-48gb.md`) started on 2026-11-28 at 20:15 UTC with 48 GB and `LEAN_NUM_THREADS=6`.
- At 23:02 UTC it was at **164,376 of 175,187 `.olean` files, 0 `error:` lines**, with a maximum of 6 `lean` processes at once. Available memory inside WSL never dropped below 36.5 GB, but the pace was only **8 modules per minute**.
- **Effect on Windows:** `vmmemWSL` was holding 47.8 GB (WSL's page cache does not return to Windows on its own) and Windows had **4.3 GB free** of 61.7. Between 22:55 and 23:00 UTC, war's ssh server was dropping every connection (`Connection reset`), from the MacBook and from the Mac mini. It responded again at 23:02.
- WSL is restarted again with `wsl --shutdown`, which **cuts B1-b**: it leaves no final receipt and its folder stays as is. Lake resumes from the `.olean` files written.

## What changes in B1-c

- **WSL: 40 GB**, with `[experimental] autoMemoryReclaim=dropcache`, so that WSL's cache returns to Windows and Windows keeps about 20 GB.
- **`HILOS=9`** (`LEAN_NUM_THREADS=9`): with 6 there was memory to spare; with 12 and 30 GB it choked (B1).
- The build script is the same `experiments/B1/build_b.sh`, which already has a receipt from B1-b, and only the `HILOS` variable changes, from the new launcher `lanzar_c.sh`.

## Hypotheses

Those of B1-b (H1 to H5, M1), on B1-c. In addition:

| Id | Prediction |
|---|---|
| H6 | The pace of B1-c in its first hour of compilation is higher than the 8 modules per minute of B1-b (medium confidence: the remaining modules are among the heaviest) |
| H7 | Windows does not drop below 8 GB free in the readings taken over ssh, and ssh does not drop connections again (medium confidence) |

## What this does NOT show

- Nothing about Alpöge's proof: so far, 0 errors. The cuts are infrastructure ones.
