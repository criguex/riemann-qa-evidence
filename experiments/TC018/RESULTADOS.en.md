Spanish original: [RESULTADOS.md](RESULTADOS.md). Translated with AI assistance; if they differ, the Spanish original prevails.

# TC018 · Results: mutants of the statement of Alpöge's proof

Pre-registration: [prereg/TC018-alpoge-mutantes-del-enunciado.md](../../prereg/TC018-alpoge-mutantes-del-enunciado.md), commit `1cf6e7f`, made before writing the Lean proofs and before compiling anything with Mathlib `0df444a`. Proofs and scripts: commit `4cfe4a8`. Corrected copy of the summary for the repeat: commit `410c976`.

AI use: an AI assistant (Claude Code, Opus 5.5, as a subagent on Cristian's MacBook) designed, wrote and ran it at Cristian Guerra's request. **It is not an independent reproduction.**

## Where and with what it ran

Cristian's Mac mini (`Mac-mini-de-CRIS.local`, Apple M2 Pro, 10 cores, 16 GB, Darwin 25.2.0 arm64), with Lean `4.33.1` (commit `819816b2e0a3`), Lake `5.0.0-src+819816b` and Mathlib `0df444a360eaa60ab8c11dca51a86af692955474` with the official cache (`lake exe cache get`). The versions of the 9 packages match Alpöge's manifest (C3). FLINT: python-flint 0.9.0 (FLINT 3.6.0) with Python 3.13.13, in a venv. `tools/evidencia.py`, `sellar.py` and the summaries ran with Homebrew's `python3` (3.15.0), which comes first in the launcher's `PATH`.

| Receipt | What it runs | Code | Duration | `cambios_sin_commit` |
|---|---|---|---|---|
| `evidence/TC018/TC018.run.json` | `asciinema rec … -c "bash experiments/TC018/correr.sh evidence/TC018 …"` | **1** | 482.95 s | false |
| `evidence/TC018-b/TC018-b.run.json` | the same with `correr_b.sh` (uses `resumen_b.py`) | 0 | 478.75 s | false |

Each step was sealed line by line (`*.tsv`, with `experiments/B0/sellar.py`) and the terminal recorded with asciinema 3.2.1 (`video/*.cast`, asciicast v2 format). The receipts' hashes were checked on the MacBook after bringing the evidence over by `tar` over ssh: all outputs, inputs and results match.

### The TC018 run failed because of a script error, and was repeated as TC018-b

- In TC018 all the Lean and FLINT steps ended with the expected code (see `evidence/TC018/codigos.txt`), but `resumen.py` crashed with `ValueError: too many values to unpack`, did not write `TC018.json`, and the receipt says `resultados_faltantes: ["evidence/TC018/TC018.json"]`.
- **Cause:** after the smoke trial I changed `resumen.py` with a text replacement (`", False)"` → `")"`) to require the guard on all theorems. The replacement also removed the `False` from the tuple `("C2e_control_pasa", False)`. I did not re-run the TC018 trial after that change.
- It is published as is. The repeat uses a **new script** (`correr_b.sh` and `resumen_b.py`, which differ only in that tuple and in the comments), with another id and another folder, so that the TC018 receipt keeps pointing to what ran (lessons F2 and F9 of `FINDINGS.md`).
- **Consequence for `verificar.py`:** check 2 marks as a problem any receipt with `resultados_faltantes`, so the TC018 receipt will make it fail. I did not change it: a guard is changed with a pre-registration (like G1). Cristian decides.
- **Check 1 too:** `entradas-alpoge/tamnd-54f24d40-files.sha256` lists paths of Alpöge's tree (`lean/src/…`) that are not in the repo, and adds 5 «missing» (FINDINGS F12). That check was already failing on the branch because of `experiments/TC013/tamnd/`.
- The Mac mini launchers, which were outside the repo, were copied afterwards into `lanzadores-macmini/`.

Everything that follows comes from **TC018-b**. TC018's Lean and FLINT steps gave the same: the text of `puentes.tsv`, `premisa.tsv`, `entradas.tsv`, `mutantes.tsv` and the five decoys is identical to TC018-b's (compared without the timing column), and `premisa_flint.json` is equal except for the `segundos` field. Only `build.tsv` differs, in the times that `lake` prints.

## Declarations

- **Smoke trials before the registered run.** After committing the pre-registration (and before committing the proofs), I compiled on the Mac mini with `lake build` and `lake env lean` until everything compiled, and ran each `correr.sh` once with the evidence outside the repo (`~/Projects/tc018-ensayo`). In those trials I already saw that the mutants came out as predicted. Changes made during the trials:
  - `QAGuard/Alpoge.lean`: the `desdeImports` counter needed the `Nat` type (Lean inferred it as `MessageData`).
  - The C2 decoys were inside `Puentes.lean` with `#guard_msgs`. **`#guard_msgs` does not capture the error that the guard throws with `throwError`** (neither the adapted guard nor the original): the file failed anyway. I moved them to separate files in `lean-alpoge/senuelos/`, which **must not compile**, plus a control (C2e) that must compile.
  - In `l5_unicidad`, the open set `{z | 1 < z.re}` needed the explicit type.
  - A `simp` with a superfluous argument (linter warning).
- **Mathlib `0df444a` does not include Hardy's Z function.** `Mathlib/NumberTheory/LSeries/HardyZ.lean`, `Complex.Gammaℝ_conj` and `completedRiemannZeta_conj`, which TC001 used with Mathlib v4.36.0, do not exist. `riemannZeta_conj` does. I copied those proofs from Mathlib v4.36.0 into `lean-alpoge/TC018/HardyZ.lean` (Thomas Lince, Apache 2.0 license; attribution in the file), inside the `TC018` namespace. They compiled without changes with `0df444a`. The pre-registration already anticipated this case («if `0df444a` does not include `hardyZ`… it is declared»).
- **The guard.** `QAGuard/Guard.lean` is an unchanged copy of `#guard_independent` (SHA-256 `b919eb40…5529`, commit `ac195f7` of `scientific-qa-evidence`). Since `Main` is not imported here, its names do not resolve; `QAGuard/Alpoge.lean` adds `#guard_alpoge`, which looks for the four names as the last component and requires the whole closure to come from allowed modules. Each of the 17 audited theorems passed `#guard_alpoge`; the closure of each has between 52,536 and 56,784 constants.
- **`sw_vers` came out empty** inside the recording (`entorno` step). The system version is given by `uname` (Darwin 25.2.0) and by the receipt (`Darwin-25.2.0-arm64`).
- **M3d was not attempted in Lean beyond reading the source.** I read in Mathlib `0df444a` how the value at s = 1 is defined (`completedHurwitzZetaEven_eq` and `tendsto_hurwitzZeta_sub_one_div_nhds_one`, about 10 minutes) and judged that the Lean proof requires computing a limit and bounding γ, log π and log N: more than the 90-minute limit. I wrote no partial proof of M3d.
- **Added without a prediction (changes no verdict).** `premisa_flint.py` also evaluates M3's junk value through the limit that characterizes Mathlib's definition. It goes in the «Unpredicted observations» section.

## Controls

| | What | Prediction | Observed | Verdict |
|---|---|---|---|---|
| C0 | The original `Statements.lean` compiles with v4.33.1 and `0df444a`; hashes equal to tamnd's manifest | PASS | The 5 files in `entradas-alpoge/` have tamnd `54f24d40`'s SHA-256; `Statements.lean` and `lean-toolchain` are byte-for-byte copies; `lake build` ended with 0 (`Statements` in 90 s) | PASS |
| C1 | `RiemannZetaZerosOnLine = RiemannHypothesis := rfl` | PASS | Compiles; guard OK; standard axioms | PASS |
| C2 | The guard sees the decoys | PASS | C2a (`critAll`), C2b (`Otro.allChi`) and C2c (a constant from a `Senuelo` module) give `error: guard: … depends on …` and code 1; the original guard (C2d) also fails with `critAll`; the C2e control compiles with code 0 | PASS |
| C3 | Manifest versions | PASS | The 9 packages have the same version as in Alpöge's manifest | PASS |
| K-EQ | `1 / 2` → `2⁻¹` | EQUIVALENT | `keq_equivalente` compiles (`simp only [one_div]`) | EQUIVALENT |

## Mutants

| Id | Change | Prediction | Observed | Verdict |
|---|---|---|---|---|
| M1 | `s.re = 1 / 2` → `1 / 3` in `RiemannZetaZerosOnLine` | Conditionally KILLED | Lean: `m1_refutado_14_15 : hardyZ 14 * hardyZ 15 < 0 → ¬ M1`. FLINT, at 128 bits: Z(14) = −0.1056262677798826101389107557619479168617 (radius 2.6·10⁻³⁸), Z(15) = 0.7199423913421371335166101659470300511783 (radius 3.4·10⁻³⁷), product = −0.0760448278139936165… ± 5.6·10⁻³⁸, entirely below 0. Without the premise, `m1_y_original_sin_ceros`: M1 and the original together say that ζ has no non-trivial zeros | Conditionally KILLED, as predicted |
| M2 | Remove `(¬∃ n : ℕ, s = -2 * ((n : ℂ) + 1)) →` | KILLED | `m2_refutado` compiles (ζ(−2) = 0 and Re(−2) ≠ ½) | KILLED, as predicted |
| M3 | Remove `(χ ≠ 1 ∨ s ≠ 1) →` in `DirichletLNonvanishingRightOfHalf` | Mathematically EQUIVALENT; UNDECIDED in Lean | M3a and M3b: `m3_iff : M3 ↔ (original ∧ ∀ N [NeZero N], LFunction (1 : DirichletCharacter ℂ N) 1 ≠ 0)`. M3c: `m3c_modulo_uno`, the case N = 1 (ζ(1) ≠ 0). M3d (N ≥ 2): no proof in Lean | Mathematically EQUIVALENT; UNDECIDED in Lean, as predicted |
| M4 | `0 < s.re` → `0 ≤ s.re` in `DirichletLZerosOnLine` | KILLED | `m4_refutado` compiles: N = 2, χ = 1, s = 0. `LFunction_trivial_dos_cero` comes from `LFunctionTrivChar_eq_mul_riemannZeta`: the factor (1 − 2⁻⁰) is 0 | KILLED, as predicted |
| M5 | `1 / 2 < s.re` → `1 / 2 ≤ s.re` in `DirichletLNonvanishingRightOfHalf` | Conditionally KILLED | `m5_refutado_14_15`: with N = 1, L = ζ (`LFunction_modOne_eq`) and the zero on the critical line contradicts «≠ 0». Same FLINT premise as M1 | Conditionally KILLED, as predicted |

**Axioms.** The file's 17 theorems give exactly `[propext, Classical.choice, Quot.sound]` in the `puentes` step, which compiles `TC018/Puentes.lean` from source with `lake env lean`. None shows `sorryAx` or `Lean.ofReduceBool`. The axioms of Mathlib's declarations come from the official cache (TC022).

**14 of 14 rows as predicted** (`evidence/TC018-b/TC018.json`, `todo_como_se_predijo: true`). Survivors: none. EQUIVALENT: K-EQ (control) and M3 (not closed in Lean).

## Unpredicted observations (recorded without interpretation)

- **M3's junk value, via the limit (added, no prediction).** Mathlib characterizes `hurwitzZeta a 1` as lim_{s→1} [ζ_H(a, s) − 1/((s − 1)·Γℝ(s))], and `ZMod.LFunction` is N^(−s)·Σ_j Φ(j)·ζ_H(j/N, s). From there, L(1_N, 1) = lim_{s→1} [∏_{p|N}(1 − p^(−s))·ζ(s) − N^(−s)·φ(N)/((s − 1)·Γℝ(s))]. That step is my reading of the source, not a Lean theorem. FLINT evaluated it at s = 1 + 10⁻⁴⁰ (640 bits) for N = 1 to 30 and compared it with the pre-registration's formula, (φ(N)/N)·[(γ − log 4π)/2 + log N + Σ_{p|N} log p/(p − 1)]. The maximum difference is 1.05·10⁻⁴⁰, of the order of the ε used, and no ball contains 0. N = 1 gives −0.976904291033878966… (= Mathlib's ζ(1)); the smallest value for N ≥ 2 is N = 2's, 0.204695035043005826… This supports «mathematically EQUIVALENT», but does not prove it for every N.
- **Alpöge's `0 < s.re` clause does do work.** `DirichletLZerosOnLine` quantifies over **all** characters, including non-primitive ones, and these have zeros on Re s = 0 because of their Euler factors (for the trivial character mod 2, at s = 0 and at s = 2πik/log 2). Without the clause, the statement is false.
- **`(χ ≠ 1 ∨ s ≠ 1)`, by contrast, is redundant**, for the same reason that `s ≠ 1` is redundant in `RiemannHypothesis` (E3 of TC001): it excludes a point where the junk value is not 0. For N = 1 it is proved in Lean; for N ≥ 2, only with numbers.
- **`#guard_msgs` does not capture a `throwError` from an elaboration command** in Lean 4.33.1. That is why the decoys go in files that must not compile.
- **The Hardy Z ported from v4.36.0 compiled without changes with `0df444a`.** `riemannZeta_conj` was already in `0df444a`, and that was enough.

## What this shows and what it does NOT show

- **Shows:** with Mathlib `0df444a`, Alpöge's toolchain and only the standard axioms, changing ½ to ⅓, removing «non-trivial», putting `0 ≤ s.re` in the Dirichlet zeros or `½ ≤ s.re` in the non-vanishing gives statements that Lean refutes (two of them given the sign of Z that FLINT certifies). Removing `(χ ≠ 1 ∨ s ≠ 1)` gives an equivalent statement if and only if the junk value `LFunction 1 1` is not 0 for any N. That is proved for N = 1 and supported with numbers for N ≤ 30. No bridge theorem depends on `rhOfAll`, `allChi`, `claimAll` or `critAll`, nor on anything outside Mathlib and this project.
- **Does NOT show:**
  - Anything about whether Alpöge's proof is correct or about the truth of RH or GRH. What is measured is the **statement**, not the proof.
  - That `Main` rejects the mutants: `Main` was not compiled.
  - Rejecting is not refuting: here only a proved refutation counts, and no verdict comes from something «not compiling».
  - The sign of Z(14) and Z(15) is decided by FLINT, not by the Lean kernel. That `acb.zeta` and `acb.gamma` compute the same as `riemannZeta` and `Complex.Gamma` is a fact about FLINT that is not checked here.
  - It does not cover `PrimitiveDirichletLZerosOnLine` with `0 ≤ s.re`.
  - An AI ran it: it is not an independent reproduction.

## Videos

Recorded with asciinema on the Mac mini and converted on the MacBook with `tools/video_cast.py` (agg 1.9.0 and ffmpeg): speed 1×, pauses trimmed to 1.5 s (the build waits look short) and last frame held for 8 s. **They do not show the real time**; the real duration is in each `.video.json`.

- `evidence/TC018/video/TC018-b.gif` and `.mp4`: the good run (478.7 real seconds, 27.1 s of video).
- `evidence/TC018/video/TC018.gif` and `.mp4`: the run that crashed in the summary (482.9 real seconds).

## Note of 2026-11-25 (night): M3d closed in Lean (TC018-m3)

What is above does not change: it is what TC018-b gave with its pre-registration. Afterwards, with its own pre-registration ([prereg/TC018-m3-caso-N-mayor-que-1.md](../../prereg/TC018-m3-caso-N-mayor-que-1.md), commit `92bd255`) and another registered run on the Mac mini (`evidence/TC018-m3/TC018-m3.run.json`, code 0), Lean proved with Mathlib `0df444a` and only `[propext, Classical.choice, Quot.sound]`:

- `TC018.M3N.m3d_valor_basura_ne_cero : ∀ (N : ℕ) [NeZero N], DirichletCharacter.LFunction (1 : DirichletCharacter ℂ N) 1 ≠ 0`
- `TC018.M3N.m3_equivalente : TC018.M3.DirichletLNonvanishingRightOfHalf ↔ DirichletLNonvanishingRightOfHalf`

**M3 goes from «mathematically EQUIVALENT; UNDECIDED in Lean» to EQUIVALENT proved.** Lean also computes the junk value for every N: it is the formula in the observation above, (φ(N)/N)·[(γ − log 4π)/2 + log N + Σ_{p|N} log p/(p − 1)], written with ∏(1 − 1/p) instead of φ(N)/N. So it is no longer just «my reading of the source». The estimate that M3d needed more than 90 minutes was wrong: the proof was written in about 20. Details, proof and ideas in [experiments/TC018-m3/RESULTADOS.en.md](../TC018-m3/RESULTADOS.en.md); the proof is in `lean-alpoge/TC018/M3N.lean`.
