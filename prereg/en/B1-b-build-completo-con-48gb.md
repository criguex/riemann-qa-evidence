Translation of [prereg/B1-b-build-completo-con-48gb.md](../B1-b-build-completo-con-48gb.md), registered on 2026-11-28. Translated with AI assistance after registration; the Spanish original is the registered document and prevails.

# Test B1-b · Full build of Alpöge on war, resumed with 48 GB

Registered on 2026-11-28, before restarting WSL and before relaunching.
Readable version: `@B1-b` scenarios in [`features/alpoge/08-build-completo.feature`](../../features/alpoge/08-build-completo.feature).

AI use: written by an AI assistant (Claude Code on Cristian's Mac, Opus 5.5) at the request of Cristian Guerra, who approved restarting WSL and relaunching («sí, adelante», "yes, go ahead", Nov 28). **It is not an independent reproduction.**

## What happened with B1 (declared)

- B1 (`prereg/B1-build-completo-alpoge-war.md`) started on 2026-11-25 at 21:26 UTC. The last reading with WSL responding was on 2026-11-27 at 16:44 UTC: **142,401 of 175,187 `.olean` files, 0 `error:` lines**, brake not fired.
- On 2026-11-28 around 19:45 UTC, WSL did not respond even to `/bin/echo`. `vmmemWSL` was at **30.8 GB**, the cap WSL has without `.wslconfig` (half of war's RAM), and it was still using about 6 cores. It was not possible to see whether it was progressing.
- **Most likely reading, not checked:** the last modules import almost the whole tree (`Main` imports all 175,187), and several at once do not fit in 30 GB, so the system pages to disk.
- WSL is restarted with `wsl --shutdown`. That **cuts B1**: it leaves no `B1.run.json` or `resumen.json`, and its folder `evidence/B1/B1/` stays as is, with whatever it managed to write. Lake resumes from the `.olean` files already written; only what was half compiled is lost.

## What changes in B1-b

- **WSL memory: 48 GB** (`C:\Users\criguex\.wslconfig`, approved on Nov 27 and noted in `docs/PLAN-fase-build.md`).
- **`LEAN_NUM_THREADS=6`**, so that Lake launches fewer modules at once. Lake 5.0 has no `-j` option, so it is not proven that this variable limits the parallel jobs: it is measured (simultaneous `lean` processes in `recursos.csv`).
- **A new column in `recursos.csv`:** available memory and the number of `lean` processes. If available memory drops below 2 GB, this is noted in `memoria.txt`; nothing is cut.
- Everything else is the same as B1: the same working directory (`/home/nse/alpoge_build/lean`), the `setup.json` sweeper, the 30 GB brake on C:, the Windows scheduled task and the receipt with `tools/evidencia.py`.

## Hypotheses (those of B1, now on B1-b)

| Id | Prediction |
|---|---|
| H1 | `lake build` ends with exit 0 and 0 `error:` lines |
| H2 | At the end there is one `.olean` for each of the 175,187 `.lean` files in `src/` |
| H3 | The brake does not fire |
| H4 | No module appears twice as `Built` **within B1-b** (those that B1 left half done may appear once here) |
| H5 | `oom_kill` does not change **and** available memory never drops below 2 GB (`memoria.txt` does not exist) |
| M1 | Duration, pace, peak RAM, simultaneous `lean` processes and minimum C:: published |

## What this does NOT show

- That B1 failed because of an error in Alpöge's proof: up to the last reading there were 0 errors. The cut is an infrastructure one.
- Exit 0 is not "proved": that is TC017.
