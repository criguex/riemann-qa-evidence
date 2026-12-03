Spanish original: [RESULTADOS.md](RESULTADOS.md). Translated with AI assistance; if they differ, the Spanish original prevails.

# TC023 · Results: is Mathlib's `riemannZeta` the real zeta?

Pre-registration: [prereg/TC023-alpoge-es-la-zeta.md](../../prereg/TC023-alpoge-es-la-zeta.md), commit `1cf6e7f`, made before writing the Lean proofs and before compiling anything with Mathlib `0df444a`. Proofs and scripts: commit `4cfe4a8`.

AI use: an AI assistant (Claude Code, Opus 5.5, as a subagent on Cristian's MacBook) designed, wrote and ran it at Cristian Guerra's request. **It is not an independent reproduction.**

## Where and with what it ran

Same as [TC018](../TC018/RESULTADOS.en.md): Cristian's Mac mini (`Mac-mini-de-CRIS.local`, Apple M2 Pro, 10 cores, 16 GB, Darwin 25.2.0 arm64), Lean `4.33.1`, Mathlib `0df444a` with the official cache, python-flint 0.9.0 (FLINT 3.6.0, Python 3.13.13) in a venv. `tools/evidencia.py` and `sellar.py` ran with Homebrew's `python3` (3.15.0). Odlyzko's table was read from `evidence/A/zeros1.gz`, which was already in the repo. The script checks its SHA-256 against `evidence/A/zeros1.gz.sha256` before using it. Nothing was downloaded from the network.

| Receipt | What it runs | Code | Duration | `cambios_sin_commit` |
|---|---|---|---|---|
| `evidence/TC023/TC023.run.json` | `asciinema rec … -c "bash experiments/TC023/correr.sh evidence/TC023 …"` | 0 | 210.43 s | **true** |

Steps: `lake build QAGuard TC023` in 108.27 s (with `.lake/build` deleted first); `lake env lean TC023/Zeta.lean` from source in 101.57 s; FLINT in 0.22 s. The receipt's hashes were checked on the MacBook after bringing the evidence over: they match.

## Declarations

- **`cambios_sin_commit: true`.** TC023 ran right after TC018, and that run's `evidence/TC018` folder was not yet committed (launcher on the Mac mini: the two cases back to back). The code that ran is that of commit `4cfe4a8` and did not change; the only uncommitted thing was that evidence. It was not repeated.
- **Smoke trials before the registered run** (after committing the pre-registration): I compiled `TC023/Zeta.lean` on the Mac mini until it compiled and ran `correr.sh` once with the evidence outside the repo. I had already seen that everything came out as predicted. A single change: in `l5_unicidad`, the open set `{z | 1 < z.re}` needed its explicit type. Without it, `lake build` gave an error and that theorem's `#print axioms` showed `sorryAx` (Lean's error recovery). In the committed version it no longer appears.
- **The seven lemma names** that the pre-registration gave from memory exist in `0df444a` with those names (they were searched with `grep` in the source after registering).
- **L5 uses the same method as Mathlib's `riemannZeta_conj`** (identity principle on ℂ ∖ {1}, which is connected, starting from equality near s = 2).
- **Additions without a prediction (they change no verdict):** the junk value ζ(1) against the limit that defines it in Mathlib's source. See «Unpredicted observations».

## Hypotheses in Lean

All compile from source (`lean` step, code 0, no `error:`), pass `#guard_alpoge` (closures of 52,534 to 57,891 constants, all from Mathlib, Lean and the project, without `rhOfAll`, `allChi`, `claimAll` or `critAll`) and their `#print axioms` is exactly `[propext, Classical.choice, Quot.sound]`.

| | Theorem | Prediction | Observed |
|---|---|---|---|
| L1 | `l1_modulo_uno`: L(χ, s) = ζ(s) for χ of modulus 1 | PASS | PASS |
| L2 | `l2_no_se_anula_en_uno`: L(χ, 1) ≠ 0 if χ ≠ 1 | PASS | PASS |
| L3 | `l3_serie`: ζ(s) = Σ' 1/(n + 1)^s if Re s > 1; `l3_serie_L`: L(χ, s) = L-series of χ | PASS | PASS |
| L4 | `l4_euler`: Euler product over the primes < n → ζ(s) if Re s > 1 | PASS | PASS |
| L5 | `l5_unicidad`: f differentiable on ℂ ∖ {1} and equal to the series on Re s > 1 ⟹ f = ζ on ℂ ∖ {1}; `l5_zeta_cumple`: ζ satisfies both hypotheses | PASS | PASS |
| L6 | ζ(2) = π²/6, ζ(4) = π⁴/90, ζ(0) = −½, ζ(−1) = −1/12, ζ(−2) = 0, residue 1 at s = 1, ζ(1) = (γ − log 4π)/2 | PASS | PASS |
| L7 | `l7_trivial`: L(1_N, s) = ∏_{p\|N}(1 − p^(−s))·ζ(s) if s ≠ 1 | PASS | PASS |

## Numerical hypotheses (FLINT, 128 bits)

| | What | Prediction | Observed | Verdict |
|---|---|---|---|---|
| F1 | ζ(2), ζ(4), ζ(0), ζ(−1), ζ(−2) against the closed forms of L6 | The balls overlap | All 5 overlap. ζ(2) = 1.64493406684822643647241516665…, ζ(4) = 1.08232323371113819151600369654…, ζ(0) = −0.5, ζ(−1) = −0.0833…, ζ(−2) = 0 | PASS |
| F2 | \|ζ(s) − Σ_{n≤10⁴} n^(−s)\| ≤ 10⁴^(1−σ)/(σ − 1) | Holds at the 4 points | s = 2: 9.9995·10⁻⁵ ≤ 1.0·10⁻⁴; s = 3: 4.9995·10⁻⁹ ≤ 5.0·10⁻⁹; s = 1.5 + 10i: 9.99·10⁻⁴ ≤ 0.02; s = 3 + 4i: 2.24·10⁻⁹ ≤ 5.0·10⁻⁹ | PASS |
| F3 | First 100 zeros of `zeros1` against `acb.zeta_zeros(1, 100)` | Maximum difference < 10⁻⁹ | Maximum difference 4.99·10⁻¹⁰. FLINT gives exact real part ½ in all 100. From 14.134725142 to 236.524229666 in the table | PASS |
| F4 | Dirichlet L in FLINT | Overlapping balls and L(χ, 1) ≠ 0 | Modulus 1 = ζ at s = 2 and s = ½ + 14i; L(1_6, 2) and L(1_10, 2) = ζ(2)·∏(1 − p⁻²); L(χ₄, 1) = π/4. The 248 non-principal characters of modulus ≤ 30 give L(χ, 1) with 0 outside the ball (the smallest \|L\| has lower bound 0.413) | PASS |

## Mutants

| | What was planted | Prediction | Observed | Verdict |
|---|---|---|---|---|
| MZ1 | In Lean, ζ(2) = π²/8 | KILLED | `mz1_refutado : riemannZeta 2 ≠ π²/8` compiles | KILLED, as predicted |
| MZ2 | L5 without the differentiability hypothesis | KILLED | `mz2_sin_derivabilidad_es_falso` compiles: `Function.update riemannZeta 0 5` agrees with the series on Re s > 1 and equals 5 ≠ −½ at 0 | KILLED, as predicted |
| MZ3 | In F1's comparator, closed-form ζ(2) = π²/8 | KILLED | DISTINTO | KILLED, as predicted |
| MZ4 | Table zero 50 + 10⁻⁶ (143.111846808) | KILLED | Maximum difference 1.0004·10⁻⁶: DISTINTO | KILLED, as predicted |
| MZ5 | Zero 50 + 10⁻¹⁰ (143.1118458081) | **SURVIVED** | Maximum difference 4.99·10⁻¹⁰ (the same as the baseline): IGUAL | **SURVIVED, as predicted** |

**16 of 16 rows as predicted** (`evidence/TC023/TC023.json`, `todo_como_se_predijo: true`).

**The survivor, as it is:** MZ5 passes because the comparator cannot see an error smaller than the table's resolution (9 decimals, rounding error ≤ 5·10⁻¹⁰). The difference it measures stays at 4.99·10⁻¹⁰, which already existed at another zero of the baseline. An error of 10⁻¹⁰ in Odlyzko's table would pass this comparator.

## Unpredicted observations (recorded without interpretation)

- **The junk value of ζ(1), via the limit (added).** Mathlib's source defines ζ(1) as lim_{s→1} [ζ(s) − 1/((s − 1)·Γℝ(s))]. FLINT, at s = 1 + 10⁻⁴⁰ and 640 bits, gives −0.976904291033878966185689752094, and (γ − log 4π)/2 gives the same with a difference ≤ 5.2·10⁻⁴¹. It matches L6 (`riemannZeta_one`).
- **F2 at s = 2 is just under the bound** (9.9995·10⁻⁵ against 1.0·10⁻⁴): the integral bound is almost exact when σ = 2.
- **All theorems show the three axioms**, even the one-liners that only cite a Mathlib lemma. TC001 saw that `#print axioms` also walks the type: «standard axioms only» does not tell a constructive proof from a classical one.

## What this shows and what it does NOT show

- **Shows:** the `riemannZeta` of Mathlib `0df444a` (the one Alpöge's statement uses) is the series Σ n^(−s) on Re s > 1, has its Euler product and its classical values. It is **the only** function differentiable on ℂ ∖ {1} that agrees with that series, and that is proved in Lean with only the standard axioms. Dirichlet `LFunction`s of modulus 1 are ζ; all are the L-series on Re s > 1 and do not vanish at s = 1 for χ ≠ 1. FLINT gives the same numbers at the compared points, and the first 100 zeros match Odlyzko's table to within 5·10⁻¹⁰. Removing the differentiability hypothesis breaks uniqueness, and Lean proves it.
- **Does NOT show:**
  - Anything about the truth of RH or about Alpöge's proof.
  - It does not prove in Lean that FLINT computes the same function: L5 says there is only one function with those properties, but that `acb.zeta` is that function is a fact about FLINT that is not checked here. F1 to F4 cross-check it at points.
  - The value at s = 1 is a Mathlib convention (junk value), not the classical zeta, which has a pole there.
  - The axioms of Mathlib's declarations come from the official cache (TC022).
  - Only the first 100 zeros of Odlyzko's table were compared; the full million was already compared in TC003 and TC003C.
  - An AI ran it: it is not an independent reproduction.

## Video

`evidence/TC023/video/TC023.gif` and `.mp4`, converted on the MacBook with `tools/video_cast.py` from `TC023.cast` (asciinema on the Mac mini): speed 1×, pauses trimmed to 1.5 s and last frame held for 8 s. **They do not show the real time** (210.4 real seconds, 14.7 s of video; see `TC023.video.json`).
