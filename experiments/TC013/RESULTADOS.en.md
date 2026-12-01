Spanish original: [RESULTADOS.md](RESULTADOS.md). Translated with AI assistance; if they differ, the Spanish original prevails.

# Test TC013 · Results

Pre-registration: [prereg/TC013-alpoge-integridad-y-guardianes-del-espejo.md](../../prereg/TC013-alpoge-integridad-y-guardianes-del-espejo.md), commit `20c2c4e`, made before writing and running the script.
Run on 2026-11-25 on Cristian's MacBook Pro (macOS 26.6.2 arm64, Python 3.14.7, the system's `shasum`). An AI assistant (Claude Code, Opus 5.5) ran it at Cristian Guerra's request. Receipt: `evidence/TC013/TC013.run.json` (commit `c53909d`, `cambios_sin_commit: false`, 2496 s, exit 0). Outputs: `TC013.out`, `.err` and `.json`.

Inputs: the 14 parts from alpo.ge (hashes in the JSON); the scripts and manifests of `tamnd/riemann-lean` at `54f24d40`, copied into `tamnd/`. tamnd's `files.sha256` (SHA-256 `380706b2…0d0a6`, 29.9 MB) was kept outside the repo because of its size; its hash is in the receipt.

## Baseline (H1)

The three guards gave OK (exit 0) on the unchanged replica. The reference (the tree extracted from alpo.ge's `.tar.gz`) has 175,190 files and **matches tamnd's manifest file by file**: 0 modified, 0 missing, 0 added. **PASS.**

## Mutants

| Mutant | Change | tamnd's `verify-source.sh` | tamnd's CI (`shasum -c`) | Our guard | Matches the prediction? |
|---|---|---|---|---|---|
| M1 | `1 / 2` → `1 / 3` in `Statements.lean` | **SURVIVED** | KILLED | KILLED | yes (3 of 3) |
| M2 | M1 + the `files.sha256` line rewritten | KILLED | **SURVIVED** | KILLED | yes |
| M3 | Intruder file `lean/src/Intruso.lean` | KILLED | **SURVIVED** | KILLED | yes |
| M4 | `Main.lean` renamed to `Main2.lean` | KILLED | KILLED | KILLED | yes |
| M5 | `Main.lean` deleted | KILLED | KILLED | KILLED | yes |
| M6 | CRLF in `Main.lean` | **SURVIVED** | KILLED | KILLED | yes |
| M7 | Only the date of all of `lean/` changes | PASS | PASS | PASS (no false alarm) | yes |

**Predictions: 21 of 21 right.** Our guard killed the 6 mutants and gave no false alarm on M7. `verify-source.sh` let 2 of 6 through and tamnd's CI another 2 of 6. Their blind spots do not overlap.

## The clearest evidence

With `Statements.lean` saying `s.re = 1 / 3` (M1), tamnd's `verify-source.sh` ended with exit 0 and printed:

```
check that lean/ has no other files
ok: lean/ is the same as the release
```

The sentence is **false**: the local `lean/` folder is no longer the original's. The script downloads the original again and compares it with its manifest (that part is fine), but of the local copy it only compares the **list of names**, never their content.

## Classification of the survivors

| Survivor | Guard | Type |
|---|---|---|
| M1 and M6 | `verify-source.sh` | **Blind spot**: it does not hash the local `lean/`, and its final message claims something it did not check |
| M2 | tamnd's CI | **Blind spot by design**: the manifest lives in the same repo; whoever changes a file can also change its line. Only a manifest anchored outside (alpo.ge or a published root) catches it |
| M3 | tamnd's CI | **Blind spot**: `sha256sum -c` only checks what it lists and does not see added files |

None is an error in Alpöge's proof. The alpo.ge original and tamnd's copy are identical **today**. What is shown is that, if the copy changed, each of tamnd's guards on its own would let certain changes through. The two together, however, cover the 6 mutants in this table.

## What this does NOT show

- Anything about the mathematical correctness of the proof or about RH.
- tamnd's GitHub CI was not run: the command that its `SOURCE.md` describes was reproduced.
- It was not tested what happens if the alpo.ge original and the mirror change at the same time.
