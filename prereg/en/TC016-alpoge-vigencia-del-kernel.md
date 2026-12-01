Translation of [prereg/TC016-alpoge-vigencia-del-kernel.md](../TC016-alpoge-vigencia-del-kernel.md), registered on 2026-11-25. Translated with AI assistance after registration; the Spanish original is the registered document and prevails.

# Test TC016 · Alpöge's proof: does the Lean v4.33.1 kernel have the soundness patches?

Registered on 2026-11-25, before running `experiments/TC016/`.

AI use: written by an AI assistant (Claude Code on Cristian's Mac, Opus 5.5) at the request of Cristian Guerra.

## What is checked

The proof was compiled with `leanprover/lean4:v4.33.1`. In 2026 several soundness bugs in the Lean 4 kernel were fixed (postmortems of #14576 and of the search that followed; patches #14806, #14807 and #14808 in v4.33.1). If the kernel that accepted the proof had a known hole, the acceptance would be worth less. The method of `scientific-qa-evidence/evidence/formal/kernel-currency.es.md` is repeated: compare the SHA of the git tree of `src/kernel` between the tags.

## Hypotheses

| | Prediction | Rule |
|---|---|---|
| **H1** | The `src/kernel` tree of `v4.33.1` starts with `636837af`, as the SQE table says (verified on 2026-10-21) | PASS if it matches |
| **H2** | `v4.34.0` and `v4.34.1` have the same kernel tree as `v4.33.1` | PASS if they match |
| **H3** · exploratory | List of tags after v4.34.1 that **change** `src/kernel`, with the commits that touch that folder. There is no firm prediction: if any fixes soundness, it is noted as a risk (the proof was checked with a kernel older than that patch) and goes to the build phase: replay with the new kernel | Measurement |

## Control

C1: the `src/kernel` tree of `v4.33.0` must be **different** from that of `v4.33.1` (the SQE table says `2de8c537…`). If it comes out equal, the method does not see the patches and the test is INVALID.

## What this does NOT show

- That the v4.33.1 kernel has no bugs: only whether it has the known patches.
- Nothing about the independent kernels (nanoda, con-leche, con-ron).
