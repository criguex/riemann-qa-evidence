Translation of [prereg/TC022a-y-hilos.md](../TC022a-y-hilos.md), registered on 2026-11-25. Translated with AI assistance after registration; the Spanish original is the registered document and prevails.

# Test TC022a-y · Exploratory: does the number of `lean` threads explain the TC022a differences?

Registered on 2026-11-25, after seeing TC022a and TC022a-x, before running this. Exploratory.

AI use: designed and run by an AI assistant (Claude Code, Opus 5.5, as a subagent) at the request of Cristian Guerra. **It is not an independent reproduction.**

## What I already saw (declared)

- TC022a: 10 `.olean.private` files (and 11 `.ilean`) from the cache differ from those the Mac mini compiles. The private auxiliary lemmas (`_simp_1_N`, `_abel_1_N`) come out with different numbering and B has 6 extra.
- TC022a-x and TC022a-x-b: on the Mac mini, 6 repetitions of each of the 11 modules always give the same as B, never A's. The build is deterministic **on this machine** with the default threads (10).

## What is done

The same 11 modules, once each, with `LEAN_NUM_THREADS` = 1, 2, 4, 16 and 64 (`experiments/TC022a/reelaborar_hilos.py`, a copy of `reelaborar.py` that only adds that variable). Each output is compared with A (cache) and with B.

## Predictions

| Id | What | Prediction | Confidence |
|---|---|---|---|
| Y1 | Does any number of threads change the `.olean.private` of any module with respect to B? | Yes | 0.55 |
| Y2 | Does any number of threads reproduce A's (the cache's) `.olean.private` in any module? | Yes | 0.45 |
| Y3 | Public `.olean` | Equal to A and B in every case | 0.9 |

## What this does NOT show

- If Y2 comes out, it says that the difference **may** come from the threads, not that Mathlib's CI used that number. If it does not come out, it does not rule out the platform (Linux x86_64) or something else in the CI.
- Nothing about Alpöge's proof.
