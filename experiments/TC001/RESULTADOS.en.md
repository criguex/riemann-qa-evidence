Spanish original: [RESULTADOS.md](RESULTADOS.md). Translated with AI assistance; if they differ, the Spanish original prevails.

# TC001 · Results

Pre-registration: [prereg/TC001-enunciado-lean.md](../../prereg/TC001-enunciado-lean.md), commit `936cac3`, made before writing the proofs and the script. Proofs and script: commit `50834b9` ([`lean/RH/Defs/ZetaCriticalLine.lean`](../../lean/RH/Defs/ZetaCriticalLine.lean), SHA-256 `06648243…9221`; [certificado_hardyz.py](certificado_hardyz.py), SHA-256 `e9aafae5…82f2`). Axiom guard: commit `3fe256d` (see [TC011-lean](../TC011-lean/RESULTADOS.en.md)).

Run on 2026-11-25 between 07:31 and 07:32 UTC, in a Linux x86_64 cloud container (4 shared vCPU), with Lean 4.36.0 (`611c117`), Mathlib `v4.36.0` (`fc4f59e`), Python 3.13.18 and python-flint 0.9.0 (FLINT 3.6.0). An AI assistant (Claude) ran it at Cristian Guerra's request. Each run went through `tools/evidencia.py`; the evidence is in `evidence/TC001/`. All four receipts say `cambios_sin_commit: false`.

| Receipt | What it runs | Code | Duration |
|---|---|---|---|
| `TC001-lake` | `lake -d lean build RH.Defs.ZetaCriticalLine`, with elan's `lake` | 1 | 0.01 s |
| `TC001-lake2` | the same, with the toolchain's `bin/` first in `PATH` | 0 | 5.54 s |
| `TC001-flint` | `certificado_hardyz.py` (numerical closure, H6) | 0 | 0.06 s |
| `TC001-axiomas` | TC011-lean guard on the file (H7) | 0 | 7.71 s |

## Declarations

- **Smoke tests before the run.** The Lean file was compiled once during development with `lake env lean` (it compiled on the first try) and its nine `#print axioms` were seen, the same as in the registered run. The FLINT script was tried on unregistered values (t = 30, 31 and zero number 3) to learn the API. The guard was tried on a smoke-test file outside the repo.
- **Change before running.** In that smoke test, the ball of Z(30) printed with 15 digits showed a radius of 4.5·10⁻¹⁷, but the real radius was 1.8·10⁻³⁷: the text adds the rounding of printing few digits. Printing was raised to 40 digits. It changes no computation; the H6 radii are read from `rad()`, not from the text.
- **Failed attempt 1, due to the environment.** `TC001-lake` failed in 0.01 s, before compiling: elan's `lake` looks for `lean-toolchain` in the current folder and the receipt runs from the repo root («no default toolchain configured»). It is published as is (commit `b4c4e32`) and was repeated as `TC001-lake2`.
- **Module system.** The files do not use `module`. Lake warns three times «imports … designed for use with the module system; consider adding `module`» (warnings, not errors).
- **Where each lemma lives.** `riemannZeta_one_ne_zero` is in `Harmonic/ZetaAsymp.lean`, not in `Nonvanishing.lean` as `docs/INVENTARIO.md` §2.2 says.

## Hypotheses

| | Registered prediction | Observed | Verdict |
|---|---|---|---|
| H1 | `rhPlan_iff : RHPlan ↔ RiemannHypothesis` is proved, with standard axioms | Compiles (`TC001-lake2`, code 0): `'RH.rhPlan_iff' depends on axioms: [propext, Classical.choice, Quot.sound]` | Holds |
| H2 | `rhClay_iff : RHClay ↔ RiemannHypothesis` (without `s ≠ 1`) is proved | Compiles; same three axioms. Uses `riemannZeta_one_ne_zero` | Holds |
| H3 | Without excluding the trivial zeros the statement is false (ζ(−2) = 0) | `sin_excluir_triviales_es_falso` compiles; same three axioms | Holds |
| H4 | (i) `RHRecta c`, c ≠ ½ ⟹ Z has no zeros; (ii) sign change of Z on [a, b] ⟹ ¬`RHRecta c` | `rhRecta_sin_ceros_en_la_recta`, `rhRecta_sin_ceros_de_hardyZ` and `no_rhRecta_de_cambio_de_signo` compile; same three axioms. Also `no_rhRecta_si_cambia_signo_14_15`, with the premise as a hypothesis | Holds |
| H5 | `hardyZ t = Re(ζ(½+it)·Γℝ(½+it)) / ‖Γℝ(½+it)‖` in Lean | `hardyZ_eq_re_zeta_mul_Gammaℝ` compiles; same three axioms | Holds |
| H6 | Z(14) < 0, Z(15) > 0, product < 0, radii < 10⁻²⁰, at 128 bits | Z(14) = −0.10562626777988261013891075576194791 (radius 2.6·10⁻³⁸); Z(15) = 0.71994239134213713351661016594703005 (radius 3.4·10⁻³⁷); product = −0.0760448278139936165249951666744880565 ± 6.8·10⁻³⁸. Certified at 128 bits, without repeating at 256 (`TC001-flint.json`) | Holds |
| H7 | No declaration with axioms outside the three standard ones or with type `RiemannHypothesis`/`RHPlan`/`RHClay` | The guard audited 17 declarations (the file's 15 and two auxiliary ones, `RH.RHPlan._proof_1` and `RH.rhPlan_iff.match_1_1`): all within {propext, Classical.choice, Quot.sound}; none with the hypothesis's type. GA PASS; leanchecker (GB) PASS (`TC001-axiomas.json`) | Holds |

H7 depends on the guard being awake: it is, because in TC011-lean its three controls responded and it killed the false-axiom, `sorry` and `native_decide` mutants.

## Controls

| | What was tested | Should respond | Observed | Verdict |
|---|---|---|---|---|
| K1 | `RHRecta (1/2) ↔ RiemannHypothesis` | It is proved | `rhRecta_medio_iff := Iff.rfl` compiles | Responds |
| K2 | Certifier on (γ₁, 15) | INDETERMINADO | γ₁ = 14.1347251417346937904572519835624702707 ± 9.5·10⁻³⁸; Z(γ₁) = [± 7.1·10⁻³⁷] contains 0: INDETERMINADO | Responds |
| K3 | Certifier on (15, 16) | «no sign change» | Z(16) = 1.5365394228114621552…; product > 0 | Responds |
| K4 | Riemann–Siegel formula at 14 and 15 | Overlapping balls | They overlap at both points | Responds |
| K5 | \|Z(t)\| against \|ζ(½ + it)\| at 14 and 15 | Overlapping balls | They overlap at both points | Responds |
| K6 | Zeros near a and b | γ₁ in (14, 15) and a single `zeros1` zero in [14, 16] | FLINT: γ₁ in (14, 15). `zeros1`: only `14.134725142` in [14, 16] | Responds |

## Mutants of the statement

| Mutant | What changes | Prediction | Observed | Verdict |
|---|---|---|---|---|
| E1 | Remove «non-trivial» | KILLED (H3) | Its negation compiles | KILLED, as predicted |
| E2 | Line at c ≠ ½ | Conditionally KILLED (H4 + H6) | Lean proves ¬`RHRecta c` given the sign change; FLINT certifies it on [14, 15] | Conditionally KILLED, as predicted |
| E3 | Remove `s ≠ 1` (Clay's sentence) | SURVIVED, equivalent | `rhClay_iff` compiles | SURVIVED, as predicted: an equivalent mutant thanks to the junk value ζ(1) ≠ 0 |
| E4 | ½ → ⅓ in `RHPlan` | KILLED by the compiler | Mutant M4 of TC011-lean: code 1, two errors «Type mismatch … s.re = 1 / 3 … expected … s.re = 1 / 2» in the proof of `rhPlan_iff` | KILLED, as predicted. Rejection = it changed, not that it is false |

## Trust boundary (what the Lean kernel does not check)

1. **The sign of Z(14) and Z(15)** is decided by FLINT. In Lean, `no_rhRecta_si_cambia_signo_14_15` takes it as a hypothesis; there is no new axiom.
2. **That FLINT and Mathlib talk about the same function.** Lean proves H5 (Z = Re(ζ·Γℝ)/‖Γℝ‖). That FLINT's `acb.zeta`, `acb.gamma`, `log` and `exp` compute the same functions as Mathlib's `riemannZeta`, `Complex.Gamma`, `Complex.log` and `Complex.exp` is a mathematical fact that was not proved in Lean. K4 and K5 check it with two formulas; they do not prove it.
3. **Mathlib's axioms.** For imported declarations, `#print axioms` reads the list stored in the `.olean` when Mathlib was compiled (`Lean/Util/CollectAxioms.lean`); with the official cache, we do not recompute that list ourselves (see L2 in TC011-lean).

## Unpredicted observations (recorded without interpretation)

- **All theorems show the three axioms, even when their proof does not use them.** `#print axioms` also walks the **type**, and the type mentions `riemannZeta`, whose definition uses choice. The proof part of `RHPlan` (`RH.RHPlan._proof_1`) depends only on `propext`. For theorems about ζ, «standard axioms only» does not tell a constructive proof from a classical one.
- **`rhPlan_iff` is short** because the plan's formula is Mathlib's rewritten (`∀ n, s ≠ …` instead of `¬∃ n, s = …`). The equivalence with content is H2: it depends on the junk value ζ(1).
- **Values of Z, as data:** Z(14) ≈ −0.1056 and Z(15) ≈ 0.7199. The margin against the radius is about 36 orders of magnitude.

## What this shows and what it does NOT show

- **Shows:** in Lean and with only the standard axioms, the plan's formula (AC-01-POS) and Clay's sentence 5 (without `s ≠ 1`) are equivalent to Mathlib's `RiemannHypothesis`. Removing «non-trivial» gives a false statement. Moving the line to c ≠ ½ gives a statement that Lean refutes if Z changes sign on [14, 15], and FLINT certifies that sign change with 128-bit balls.
- **Does NOT show:** anything about the truth of the Riemann hypothesis. It neither proves nor refutes it: `RiemannHypothesis` only appears inside an ↔ or as a premise. The refutation of the moved line is conditional on FLINT's computation. The Clay transcription is our reading of sentence 5 (via `docs/INVENTARIO.md`); the point-by-point human review that the PLAN asks for is missing, and the ξ(t) form (sentence 3) is not covered. It is not an independent reproduction: an AI assistant ran it, and FLINT is also the tool of tests A, B2, C and R0.
