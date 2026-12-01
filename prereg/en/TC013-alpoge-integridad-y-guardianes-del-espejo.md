Translation of [prereg/TC013-alpoge-integridad-y-guardianes-del-espejo.md](../TC013-alpoge-integridad-y-guardianes-del-espejo.md), registered on 2026-11-25. Translated with AI assistance after registration; the Spanish original is the registered document and prevails.

# Test TC013 · Alpöge's proof: integrity of the archive and the guards of the tamnd mirror

Registered on 2026-11-25, before writing `experiments/TC013/` and before running any mutant.

AI use: this pre-registration, the predictions and the code are written by an AI assistant (Claude Code on Cristian's Mac, Opus 5.5) at the request of Cristian Guerra. The predictions come from the assistant's reasoning, not from a run.

## Context

On Nov 20, 2026, Levent Alpöge (Anthropic) published a Lean proof of RH and of GRH for Dirichlet L-functions, made with Claude. He did not publish a paper: only the archive `https://alpo.ge/lean.tar.gz.part01` to `part14` and the note `https://alpo.ge/remark.pdf`. Several copies on GitHub reproduce it. The one that carries manifests and guards is `tamnd/riemann-lean` (HEAD `54f24d40f22dda515b978dfacfb3164991d30317`, 2026-11-25T07:30:17Z). This case **tests those guards** (WAR: test the tester). It says nothing about whether the mathematical proof is correct.

## Guards under test

| Guard | What it does (read from its code) |
|---|---|
| G-tamnd-verify | tamnd's `scripts/verify-source.sh`. It checks the parts against `manifests/parts.sha256`, the `.tar.gz` against `release.sha256` and the **downloaded** tree against `files.sha256`. Then it compares **only the list of names** of its local `lean/` with that of the archive |
| G-tamnd-ci | What its `source` workflow does according to `SOURCE.md`: `sha256sum -c manifests/files.sha256` on the repo's `lean/` |
| G-nuestro | Ours: a manifest in both directions (hash per file plus list of files). It uses the **original** from alpo.ge as the reference, not a manifest that lives in the same repo |

## Fixed inputs

- Parts downloaded from alpo.ge on 2026-11-25. `lean.tar.gz`: 239,275,554 bytes, SHA-256 `9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc`.
- tamnd's manifests and scripts at `54f24d40`. They are copied to the evidence with their hash.
- macOS 26.6.2 arm64, Python 3.14.7, the system's `shasum` (there is no `sha256sum`: `verify-source.sh` uses `shasum -a 256`).
- The mutants are applied to an **APFS copy-on-write clone** (`cp -cR`) of a replica of tamnd's layout (`lean/`, `manifests/` and `scripts/`). The original is not touched.

## Hypotheses

| | Prediction | Rule |
|---|---|---|
| **H1** · baseline | The three guards give OK on the unchanged replica: exit 0, 175,190 files and 0 differences. If any fails, the test is **INVALID** | PASS only with exit 0 in all three |
| **H2** · local content changed | G-tamnd-verify does **not** see it, because it does not hash the local `lean/` | SURVIVED if exit 0 |

## Mutants (one at a time, on the clone)

| Mutant | Change | G-tamnd-verify | G-tamnd-ci | G-nuestro |
|---|---|---|---|---|
| M1 | 1 byte in `lean/src/Statements.lean` (`1 / 2` → `1 / 3` in `RiemannZetaZerosOnLine`) | **SURVIVED** (blind spot) | KILLED | KILLED |
| M2 | M1 plus the `Statements.lean` line in `files.sha256` updated with the new hash | KILLED (the original ≠ manifest) | **SURVIVED** | KILLED |
| M3 | Intruder file `lean/src/Intruso.lean` | KILLED (list of names) | **SURVIVED** (`-c` only checks what it lists) | KILLED |
| M4 | `lean/src/Main.lean` renamed to `Main2.lean` | KILLED | KILLED | KILLED |
| M5 | `lean/src/Main.lean` deleted | KILLED | KILLED | KILLED |
| M6 | CRLF in `lean/src/Main.lean` | **SURVIVED** (same as M1) | KILLED | KILLED |
| M7 | Only the modification date of all of `lean/` changes | PASS | PASS | PASS (no false alarm) |

## What is done with the result

- PASS, KILLED or SURVIVED per mutant and per guard is published.
- A SURVIVED is classified as a **blind spot** of the guard (it is not a bug in Alpöge's proof) and is reported in `FINDINGS.md`.
- The predictions are not changed after seeing data.

## Seen before registering (declared)

- The 14 parts and the `.tar.gz` already match tamnd's `parts.sha256` and the SHA-256 in its `SOURCE.md` (exploration of Nov 25). `remark.pdf`: `3fc97784…eb8d`, the same as tamnd's.
- The code of `verify-source.sh` has already been read: H2 comes from that reading, not from a run.
- The count of 175,190 files (175,187 `.lean` plus 3 configuration files) is that of the extracted tree.

## What this does NOT show

- Nothing about the truth of RH or about the correctness of the Lean proof.
- That the original on alpo.ge is the one Alpöge meant to publish: only that it is the one alpo.ge serves today.
- tamnd's guards are tested outside their GitHub CI. The command from `SOURCE.md` is reproduced, not the YAML.
