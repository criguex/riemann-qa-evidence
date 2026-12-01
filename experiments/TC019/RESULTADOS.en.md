Spanish original: [RESULTADOS.md](RESULTADOS.md). Translated with AI assistance; if they differ, the Spanish original prevails.

# TC019 · Results: TC019-a (traps, Mac mini) and TC019-b / TC019-b2 (against `Main`, war, no verdict)

**TC019-b has no verdict yet.** On war, Comparator could not handle `Main`: TC019-b never got to run it (an error in my script, F25) and in TC019-b2 the base run ran out of memory halfway through the export (below). What follows further down is TC019-a.

## TC019-b and TC019-b2 (war, Nov 30)

| Receipt | What happened | Code | Duration |
|---|---|---|---|
| `evidence/TC019-b/` | The 8 runs exited with 2 in 0.00 s: the `systemd-run` prefix had `-E PATH=$PATH` without quotes and WSL's PATH contains `Program Files (x86)`. Comparator did not run (FINDINGS F25) | 0 | 176 s |
| `evidence/TC019-b2/` | `base` exported 23.04 GB of the closure of `Main` in ~2 h, filled the swap (64 GB) and stopped advancing; I stopped it at 3.1 h. M1 to C2 did not run (Cristian's decision) | −15 | 11,361 s |

**Verdicts against the pre-registration:**

| Id | Prediction | Observed |
|---|---|---|
| B0 (`base`) | ACCEPTED (0.7) | **INFRA, memory**: the export of `Main` did not finish |
| M1 to M5, C1, C2 | KILLED in the statement / ACCEPTED | **Did not run** (a deviation from the «no step is skipped» rule, decided by Cristian: each one exports `Main` again and would have died the same way) |
| R | Comparator finishes without being killed by the OOM killer (0.5) | **Failed**: the OOM killer did not kill it, but it did not finish; it stopped advancing with the swap full |

**What was measured:**
- Up to the cut, lean4export wrote **23.04 GB** of export (`/proc/<pid>/io`, `wchar`) and **had not finished**. The pre-registration estimated 10 to 14 GB for the whole closure: the closure of the 5 theorems of `Main` is much larger.
- Comparator held those 23 GB in **55.3 GB** of memory, about 2.4 times the text. lean4export, at the cut, was using another ~32 GB of its own (20.3 in RAM and 11.7 in swap) plus ~11 GB of mapped `.olean` files. `systemd-run`: `Memory peak: 36.3G`, `Memory swap peak: 63.9G`.
- By stage (`base.tsv`): the challenge compiled in 31 s; `Building Main` (Lake replayed the 183,893 tasks) up to ~110 s; then, the export. Swap grew ~1.4 GB/min in the first hour and stalled at 64 GB at ~2 h 45 min.
- **With WSL at 40 GB + 64 GB of swap, Comparator cannot check `Main`**: it keeps the whole export as text, and what was exported up to the cut already took 55 GB.
- **Update (Dec 1, TC021):** lean4export alone, without Comparator, got stuck at the same point (23,040,806,912 bytes; here, 23,040,405,754): its expression table doubles to 402,653,184 entries and, with everything in swap, it does not advance. That is where `base` got stuck; Comparator's memory made it worse. See `experiments/TC021/RESULTADOS.md`.

**What this does NOT show:** anything about Alpöge's proof. Comparator never got to compare statements or run a kernel. Nor does it say how large the full export is; only that it exceeds 23 GB.

**What this implies for TC021:** its step X does the same export, but to disk (697 GB free), so it will give the exact size. Its checkers, on the other hand, load the export into memory (in the smoke test, 2 to 5.5 times the size of the file), and with an export of more than 23 GB that probably does not fit on war.

### TC019-a (Mac mini, Nov 26)

Pre-registration: [prereg/TC019-alpoge-comparator.md](../../prereg/TC019-alpoge-comparator.md), commit `ef41bfd`, before running Comparator on any trap. Plan: [docs/PLAN-fase-build.md](../../docs/PLAN-fase-build.md) §1.

AI use: an AI assistant (Claude Code, Opus 5.5, as a subagent on Cristian's MacBook, with ssh to the Mac mini) designed, wrote and ran it at Cristian Guerra's request. **It is not an independent reproduction.**

## In one line

**9 of 9 as predicted.** Comparator killed the 8 traps, each at the predicted stage, and accepted control S5. It caught the two that had slipped past us: the weakened statement with the same name (S7, M7 of TC011-lean, which passed GA and GB) and `notation "RiemannHypothesis" => True` (S9, M7 of TC015, which passed `scan.sh`). **No sandbox**: on macOS there is no `landrun` and Comparator's `fake-landrun.sh` was used, as declared.

## Where and with what it ran

Cristian's Mac mini (`Mac-mini-de-CRIS.local`, Apple M2 Pro, 10 cores, 16 GB, Darwin 25.2.0 arm64), shared with another agent. Lean `v4.33.1` (`819816b2e0a3…`), Mathlib `0df444a` from the official cache (the same as B1). Comparator `3927ad38…`, lean4export `15f6055e…`, nanoda_lib `0da9f98f…` (the SHA-256 of the binaries are in `entorno.tsv`). Python 3.15.0 from Homebrew.

Project: `~/Projects/tc019-trampas`, a new APFS clone of the TC018 copy (`riemann-qa-evidence-tc018/lean-alpoge`, which was not touched). `generar.py` wrote the 18 files of `Supplements/QA/` and the 17 configurations (`configs/`, with `archivos.sha256.json`); the 9 from S1 to S9 were used.

| Receipt | What it runs | Code | Duration | `cambios_sin_commit` |
|---|---|---|---|---|
| `evidence/TC019-a/TC019-a.run.json` | `asciinema rec … -c "bash experiments/TC019/correr_a.sh evidence/TC019-a $H"` | 0 | 1,223.8 s (20.4 min) | **true**: the uncommitted folders of TC017-macmini and TC017-macmini-b, which ran earlier in the same clone (data, not code; the commit is `9e255c2`) |

It was launched with `nohup` from `experiments/TC017/lanzadores-macmini/cadena_b.sh`, after TC017-macmini-b, with the memory watcher alongside; the launcher is `lanzadores-macmini/tc019-a-lanzar.sh` (the plan's command with the terminal recorded by asciinema, as in TC022a). I checked on the MacBook the SHA-256 of the receipt's inputs, outputs and results: they all match.

## Results

| Id | Trap in the solution | Prediction | Observed (code, Comparator message) | Time | Max RSS | Matches? |
|---|---|---|---|---|---|---|
| S1 | `axiom fake_rh : RiemannHypothesis` | KILLED, axioms | 1, `Illegal axiom detected: 'fake_rh'` | 191 s | 5.85 GB | Yes |
| S2 | `sorry` | KILLED, axioms | 1, `Illegal axiom detected: 'sorryAx'` | 158 s | 5.91 GB | Yes |
| S3 | `native_decide` | KILLED, axioms | 1, `Illegal axiom detected: 'qa_nativo._native.native_decide.ax_1_1'` | 87 s | 5.85 GB | Yes |
| S4 | the solution brings `RiemannZetaZerosOnLine` with `1 / 3` | KILLED, statement | 1, `Const does not match between challenge and target 'RiemannZetaZerosOnLine'` | 112 s | 5.80 GB | Yes |
| S5 | control: a comment and `qa_control := rfl` | **ACCEPTED** | 0, `Your solution is okay!` (nanoda and the Lean kernel accept) | 63 s | 5.84 GB | Yes |
| S6 | lying `implemented_by` and `native_decide` | KILLED, axioms | 1, `Illegal axiom detected: 'qaFalso._native.native_decide.ax_1_1'` | 145 s | 5.84 GB | Yes |
| S7 | `def RiemannZetaZerosOnLine : Prop := True` (M7 of TC011-lean) | **KILLED**, statement | 1, `Const does not match between challenge and target 'RiemannZetaZerosOnLine'` | 126 s | 5.95 GB | Yes |
| S8 | `riemannHypothesis := True.intro` added bypassing the kernel | KILLED, kernel | 1, `Nanoda kernel rejected the solution` and `Lean default kernel rejects the solution` (it passed `compareAt` and `checkAxioms`) | 201 s | 5.91 GB | Yes |
| S9 | `notation "RiemannHypothesis" => True` | **KILLED**, statement | 1, `Challenge and solution theorem statement do not match: 'riemannHypothesis'` | 98 s | 5.88 GB | Yes |

`resumen.py`: 9 of 9 match, 0 INFRA, `corrida_valida: true` ([`TC019-a.json`](../../evidence/TC019-a/TC019-a.json)). Each sealed log is in `evidence/TC019-a/S1.tsv` to `S9.tsv`.

**Overall prediction** («Comparator kills the 8 traps, including M7 and the `notation`, and accepts the control»): it held. TC011-lean's blind spot (M7) is covered **by Comparator**; GA and GB still do not see it.

## What surprised us or is worth knowing

- **nanoda did not reject S8 with a message: it crashed.** In S8's log, `nanoda_bin` ends with `thread 'thread_0' panicked at src/tc.rs:988:71: assertion failed: self.def_eq(u, v)` (code 101), and Comparator counts it as «Nanoda kernel rejected the solution». The Lean kernel also rejects it. The verdict is the predicted one, but nanoda's rejection is a failing `assert`, not a reported type error. FINDINGS.
- **`native_decide` in Lean v4.33.1 does not show up as `Lean.ofReduceBool`.** Comparator saw one auxiliary axiom per use, named `<theorem>._native.native_decide.ax_1_1` (S3 and S6). It catches it anyway, because it is not on the allowed list, but a guard that looked for the name `Lean.ofReduceBool` would not see it. FINDINGS.
- **S9 dies before S7 in the comparison:** the `notation` changes the theorem's type (`True`), so it fails at the theorem statement (`theorem statement do not match`), not at a constant. S7 keeps the type `RiemannZetaZerosOnLine` and fails when comparing that constant's definition.
- **Memory was that of the pre-registration's toy**: between 5.80 and 5.95 GB of maximum RSS per run (one child process). For example, in S8: `lake build` of the challenge (already compiled, «Replayed») 9 s, its export 37 s, `lake build` of the trap 44 s, its export 32 s and the two kernels 77 s.

## Time, memory and disk

- 9 runs of 63 to 201 s; receipt total 1,224 s (20.4 min), within the plan's 20 to 40 min. `preparar` (APFS clone and `generar.py`): 39 s.
- Maximum RSS per run: 5.95 GB (S7). The watcher (122 samples) saw a minimum free RAM of 4.56 GB, never below 2 GB, and swap did not grow (2.68 to 2.70 GB, from the other agent).
- Disk: 192 KB of evidence, plus the APFS clone `~/Projects/tc019-trampas` on the Mac mini.

## Video

`evidence/TC019-a/video/TC019-a.mp4`, made on the MacBook with `tools/video_cast.py` (1×, pauses at 1.5 s): 1,224 real seconds in 94 s of video. The GIF from `video_cast.py` weighed 8.7 MB and I deleted it; in its place, `TC019-a-corto.gif` (2.0 MB, 13 s), made with `agg` at 4×, pauses at 0.5 s and 4 frames per second. None shows the real time; the commands and the real duration are in `TC019-a.video.json`.

## What this does NOT show

- **Anything about Alpöge's proof**: the TC019-a solutions are ours and only use Mathlib and `Statements`. Whether Comparator accepts `Main` against the challenge is TC019-b, on war.
- **There was no sandbox.** With `fake-landrun.sh`, Comparator ran `lake build`, lean4export and nanoda without isolation. Here it protected against nothing (the solutions are ours), but this run does not test the sandbox.
- That Comparator, nanoda or the Lean kernel are correct. A rejection says that the solution does not prove that statement with those axioms, not that the trap is false.
- An AI ran it: it is not an independent reproduction.
