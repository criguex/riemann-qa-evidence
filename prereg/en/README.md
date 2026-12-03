# Pre-registrations in English

This folder holds English translations of the pre-registrations in [`prereg/`](../). The Spanish files are the registered documents. The translations were made with AI assistance after registration. If a translation and its original disagree, the Spanish original prevails.

## What a pre-registration is

A pre-registration is a short document written and committed **before** a test is run. It fixes:

- the inputs (versions, hashes, seeds, machines);
- the hypotheses and the predictions, often with a confidence (0.85, 0.9…);
- the verdict rules and the thresholds;
- the controls that must respond, and the mutants or traps that must be caught;
- what was **already seen** before registering, and what the test does **not** show.

Then the test runs, and the results are compared with what was written. A failed prediction is published as a failed prediction. Each run leaves a receipt (`evidence/<id>/<id>.run.json`, from `tools/evidencia.py`) that records which pre-registration it ran under and the commit.

## Why a pre-registration is never edited

The git commit and the date prove that the predictions existed before the results. If a pre-registration were edited after a run, nobody could tell a real prediction from one adjusted to the data. So:

- a pre-registration is not edited after the run, not even to fix a typo or a wrong number;
- if something has to change (a script crashed, a tool was too slow, a control did not respond), a **new** pre-registration is written. It says what happened, what was already seen ("Seen before registering"), and what changes. It "complements" the old one, which stays as it was;
- that is also why these translations live in a separate folder: the registered files are not touched.

## How they are named

- **Letters (A, B, B2, C).** The first tests, on Odlyzko's table and on our own zero counter (2026-10-28). B2 repeats B after B was declared invalid: this "B → B2" pattern is the model for every later repeat.
- **R0.** The review of the figures in the external test plan v1.0.
- **TC001 to TC025.** Test cases. TC001–TC012 come from the external plan, corrected by its review. TC013–TC023 audit Alpöge's Lean proof. TC024–TC025 test the "prime locks" page of the site.
- **F1, F2.** Checks of sources (OEIS, NIST, arXiv, Schoenfeld, Bach).
- **G1, G2.** Pre-registered changes to the guard (`verificar.py`), each with traps that must keep failing.
- **B0, B1.** Pilot build and full build of Alpöge's proof on the machine "war".
- **`-b`, `-c`, `-d` (e.g. TC017, TC017-b, TC017-c).** A repeat or follow-up of the same case after a run crashed, was stopped, or showed a problem in our own tools. Each has its own pre-registration and its own receipt. The original is not edited. Note: there are two files titled "TC017-b": the Mac mini part (run id `TC017-macmini-b`) and the war part (run id `TC017-b`).
- **Other suffixes.** TC003B/C/D are later parts of TC003. TC009-d2 repeats part (d) of TC009. TC011-datos and TC011-lean are the two halves of TC011. TC018-m3 follows up mutant M3 of TC018. TC022a is the first part of TC022, and TC022a-x, -y and -L are its exploratory follow-ups. "TC021 on war" adds a memory brake to TC021 before its run on war.
- **Addenda.** A dated addendum may be appended before a run, only to record changes in the environment, and it says that it does not change any prediction. In this folder that is the "Addendum of 2026-11-30" in TC019.

## Words used in the translations

| Spanish | English |
|---|---|
| registro previo | pre-registration |
| adenda | addendum |
| recibo | receipt |
| guardián | guard |
| trampa | trap (a planted cheat) |
| mutante | mutant |
| Ya visto antes de registrar | Seen before registering |
| Qué NO dice | What this does NOT show |

KILLED, SURVIVED, INFRA and ACCEPTED are kept as they are. Numbers use English format (0.95; 2,701,132). Paths, ids, hashes, commands and code are left unchanged, including Spanish words inside them. Spanish quotations are kept, with an English gloss.

## The pre-registrations

The date is the registration date written in the first lines of each original.

### First tests (Odlyzko's table and our zero counter)

| Id | Title | Registered | Original | Translation |
|---|---|---|---|---|
| A | Odlyzko's first 100,000 zeros against FLINT | 2026-10-28 | [es](../A-odlyzko-zeros1.md) | [en](A-odlyzko-zeros1.md) |
| B | What the error of Odlyzko's table looks like | 2026-10-28 | [es](../B-error-de-la-tabla.md) | [en](B-error-de-la-tabla.md) |
| B2 | The error of Odlyzko's table, measured in exact decimal | 2026-10-28 | [es](../B2-error-de-la-tabla-decimal.md) | [en](B2-error-de-la-tabla-decimal.md) |
| C | Mutating our zero counter (WAR Paradigm) | 2026-10-28 | [es](../C-mutar-el-contador.md) | [en](C-mutar-el-contador.md) |

### External plan v1.0, its review, sources and guard changes

| Id | Title | Registered | Original | Translation |
|---|---|---|---|---|
| R0 | The figures in external plan v1.0, against FLINT and Odlyzko's table | 2026-11-25 | [es](../R0-revision-plan-externo.md) | [en](R0-revision-plan-externo.md) |
| TC001 | The statement in Lean: the plan's version and Clay's are equivalent to Mathlib's; the mutated ones are not | 2026-11-25 | [es](../TC001-enunciado-lean.md) | [en](TC001-enunciado-lean.md) |
| TC002 | Boundary values of ζ in Lean | 2026-11-25 | [es](../TC002-fronteras-lean.md) | [en](TC002-fronteras-lean.md) |
| TC003 | Zeros of ζ with FLINT against Odlyzko's `zeros6` table (up to zero 10⁶) | 2026-11-25 | [es](../TC003-millon-de-ceros-odlyzko.md) | [en](TC003-millon-de-ceros-odlyzko.md) |
| TC003B | Our own Riemann–Siegel engine in Rust, against FLINT and Odlyzko's table | 2026-11-25 | [es](../TC003B-motor-riemann-siegel.md) | [en](TC003B-motor-riemann-siegel.md) |
| TC003C | Zeros 300,001…1,000,000 that TC003 did not cover, against `zeros6` | 2026-11-25 | [es](../TC003C-millon-de-ceros-completo.md) | [en](TC003C-millon-de-ceros-completo.md) |
| TC003D | Our own Riemann–Siegel engine up to zero 10⁶, against Odlyzko's zeros6 | 2026-11-25 | [es](../TC003D-motor-hasta-el-cero-un-millon.md) | [en](TC003D-motor-hasta-el-cero-un-millon.md) |
| TC004 | The Lehmer pair 6709–6710 and the coarse mesh of a sign-change scanner | 2026-11-25 | [es](../TC004-par-de-lehmer-malla-gruesa.md) | [en](TC004-par-de-lehmer-malla-gruesa.md) |
| TC005 | Zero certificates, a separate validator and the false zero | 2026-11-25 | [es](../TC005-certificados-y-cero-falso.md) | [en](TC005-certificados-y-cero-falso.md) |
| TC006 | Exact π(x) against li(x) and Schoenfeld's bound (numeric part) | 2026-11-25 | [es](../TC006-pi-contra-li.md) | [en](TC006-pi-contra-li.md) |
| TC007 | Robin's inequality for 5041 ≤ n ≤ 10⁹ (numeric part) | 2026-11-25 | [es](../TC007-robin-hasta-1e9.md) | [en](TC007-robin-hasta-1e9.md) |
| TC008 | Table of \|π(x) − li(x)\| / x^0.49 (BLOCKED on the formal side) | 2026-11-25 | [es](../TC008-tabla-x049.md) | [en](TC008-tabla-x049.md) |
| TC009 | Local density of primes, bias monitors, weak keys and a counterfactual model | 2026-11-25 | [es](../TC009-densidad-primos-y-monitores.md) | [en](TC009-densidad-primos-y-monitores.md) |
| TC009-d2 | Counterfactual model with Schoenfeld's envelope, grid from x = 10⁴ | 2026-11-25 | [es](../TC009-d2-modelo-sin-rejilla-chica.md) | [en](TC009-d2-modelo-sin-rejilla-chica.md) |
| TC010 | Miller–Rabin, the least witness and Bach's bound | 2026-11-25 | [es](../TC010-miller-rabin-y-cota-de-bach.md) | [en](TC010-miller-rabin-y-cota-de-bach.md) |
| TC011-datos | Integrity of the evidence: SHA-256 manifest and Merkle root | 2026-11-25 | [es](../TC011-datos-integridad.md) | [en](TC011-datos-integridad.md) |
| TC011-lean | Is the axiom guard awake? (DEF-15, scenario 3 of the plan) | 2026-11-25 | [es](../TC011-lean-guardian-axiomas.md) | [en](TC011-lean-guardian-axiomas.md) |
| TC012 | Reproducibility: the same fingerprint on another interpreter and on GitHub Actions | 2026-11-25 | [es](../TC012-reproducibilidad.md) | [en](TC012-reproducibilidad.md) |
| F1 | Sources for the prime tests (TC006, TC009 and TC010) | 2026-11-25 | [es](../F1-fuentes-de-los-primos.md) | [en](F1-fuentes-de-los-primos.md) |
| F2 | Schoenfeld 1976 and Bach 1990 at the source | 2026-11-25 | [es](../F2-schoenfeld-y-bach.md) | [en](F2-schoenfeld-y-bach.md) |
| G1 | Receipt guard (check 2 of `verificar.py`): what is not versioned by design, and scripts whose version is in git | 2026-11-25 | [es](../G1-guardian-recibos.md) | [en](G1-guardian-recibos.md) |
| G2 | Guard: hash lists from other repos (check 1) and failed runs with a declared repeat (check 2) | 2026-11-25 | [es](../G2-guardian-listas-ajenas-y-corridas-repetidas.md) | [en](G2-guardian-listas-ajenas-y-corridas-repetidas.md) |

### Alpöge's Lean proof

| Id | Title | Registered | Original | Translation |
|---|---|---|---|---|
| TC013 | Alpöge's proof: integrity of the archive and the guards of the tamnd mirror | 2026-11-25 | [es](../TC013-alpoge-integridad-y-guardianes-del-espejo.md) | [en](TC013-alpoge-integridad-y-guardianes-del-espejo.md) |
| TC014 | Alpöge's proof: published figures and import closure | 2026-11-25 | [es](../TC014-alpoge-cifras-y-cierre-de-imports.md) | [en](TC014-alpoge-cifras-y-cierre-de-imports.md) |
| TC015 | Alpöge's proof: do the text scanners see the shortcuts? | 2026-11-25 | [es](../TC015-alpoge-escaneres-de-atajos.md) | [en](TC015-alpoge-escaneres-de-atajos.md) |
| TC016 | Alpöge's proof: does the Lean v4.33.1 kernel have the soundness patches? | 2026-11-25 | [es](../TC016-alpoge-vigencia-del-kernel.md) | [en](TC016-alpoge-vigencia-del-kernel.md) |
| B0 | Pilot build of Alpöge's proof on war | 2026-11-25 | [es](../B0-piloto-build-alpoge-war.md) | [en](B0-piloto-build-alpoge-war.md) |
| B1 | Full build of Alpöge's proof on war | 2026-11-25 | [es](../B1-build-completo-alpoge-war.md) | [en](B1-build-completo-alpoge-war.md) |
| B1-b | Full build of Alpöge on war, resumed with 48 GB | 2026-11-28 | [es](../B1-b-build-completo-con-48gb.md) | [en](B1-b-build-completo-con-48gb.md) |
| B1-c | Full build of Alpöge on war, with 40 GB, cache reclaim and 9 threads | 2026-11-28 | [es](../B1-c-build-con-40gb-y-9-hilos.md) | [en](B1-c-build-con-40gb-y-9-hilos.md) |
| TC017 | Alpöge's proof: axioms of the five theorems and of the whole environment | 2026-11-25 | [es](../TC017-alpoge-axiomas.md) | [en](TC017-alpoge-axiomas.md) |
| TC017-b (Mac mini) | The Mac mini part again, with the file names fixed | 2026-11-25 ¹ | [es](../TC017-b-macmini-nombres-de-archivo.md) | [en](TC017-b-macmini-nombres-de-archivo.md) |
| TC017-b (war) | The war part again, with `axiomas-entorno` fixed (one line) | 2026-11-30 | [es](../TC017-b-war-axiomas-entorno-lineal.md) | [en](TC017-b-war-axiomas-entorno-lineal.md) |
| TC017-c | The war part for the third time: `axiomas-entorno` without the second bottleneck, and A3 with the lakefile options | 2026-11-30 | [es](../TC017-c-war-nombres-de-modulo.md) | [en](TC017-c-war-nombres-de-modulo.md) |
| TC018 | Alpöge's proof: mutants of the statement | 2026-11-25 | [es](../TC018-alpoge-mutantes-del-enunciado.md) | [en](TC018-alpoge-mutantes-del-enunciado.md) |
| TC018-m3 | M3d in Lean: the junk value `LFunction 1 1` for N ≥ 2 | 2026-11-25 | [es](../TC018-m3-caso-N-mayor-que-1.md) | [en](TC018-m3-caso-N-mayor-que-1.md) |
| TC019 | Alpöge's proof: Comparator against the `Statements.lean` challenge (with the addendum of 2026-11-30) | 2026-11-25 | [es](../TC019-alpoge-comparator.md) | [en](TC019-alpoge-comparator.md) |
| TC019-b2 | Comparator against `Main` on war, again: the `systemd-run` PATH | 2026-11-30 | [es](../TC019-b2-war-path-de-systemd-run.md) | [en](TC019-b2-war-path-de-systemd-run.md) |
| TC020 | Alpöge's proof: traps planted at the bottom of the closure | 2026-11-25 | [es](../TC020-alpoge-trampas-en-el-fondo.md) | [en](TC020-alpoge-trampas-en-el-fondo.md) |
| TC020-b | Traps at the bottom, on war, with the TC017-c tools and a watcher that cuts only Lake | 2026-11-30 | [es](../TC020-b-war-vigilante-y-herramientas.md) | [en](TC020-b-war-vigilante-y-herramientas.md) |
| TC020-c | Trap T3 again, without removing the line Alpöge needs | 2026-12-02 | [es](../TC020-c-war-t3-sin-quitar-la-exclusion.md) | [en](TC020-c-war-t3-sin-quitar-la-exclusion.md) |
| TC021-c | con-leche against Alpöge's proof: another kernel and the comparison with the statement (also TC019-c) | 2026-12-03 | [es](../TC021-c-con-leche.md) | [en](TC021-c-con-leche.md) |
| TC021-c2 | con-leche again: X in a single process, limited to the 5 theorems | 2026-12-03 | [es](../TC021-c2-con-leche-un-proceso.md) | [en](TC021-c2-con-leche-un-proceso.md) |
| TC021-c3 | con-leche compares the statement with `Main`, with more room on C: (TC019-c) | 2026-12-03 | [es](../TC021-c3-con-leche-comparar.md) | [en](TC021-c3-con-leche-comparar.md) |
| TC021 | Alpöge's proof: replay on independent kernels | 2026-11-25 | [es](../TC021-alpoge-kernel-independiente.md) | [en](TC021-alpoge-kernel-independiente.md) |
| TC021 (war) | With a memory brake and a summary that does not confuse a crash with a rejection | 2026-12-01 | [es](../TC021-war-freno-de-memoria.md) | [en](TC021-war-freno-de-memoria.md) |
| TC022a | Is the official Mathlib cache the same as compiling Mathlib from source? | 2026-11-25 | [es](../TC022a-cache-de-mathlib-contra-fuente.md) | [en](TC022a-cache-de-mathlib-contra-fuente.md) |
| TC022a-x | Exploratory: do the TC022a differences come from the cache or from the build not being deterministic? | 2026-11-25 | [es](../TC022a-x-reelaborar-modulos.md) | [en](TC022a-x-reelaborar-modulos.md) |
| TC022a-y | Exploratory: does the number of `lean` threads explain the TC022a differences? | 2026-11-25 | [es](../TC022a-y-hilos.md) | [en](TC022a-y-hilos.md) |
| TC022a-L | Do the 11 TC022a modules, elaborated on Linux x86_64, come out equal to the cache or to the Mac mini? | 2026-11-27 | [es](../TC022a-L-linux.md) | [en](TC022a-L-linux.md) |
| TC023 | Alpöge's proof: is Mathlib's `riemannZeta` the real zeta? | 2026-11-25 | [es](../TC023-alpoge-es-la-zeta.md) | [en](TC023-alpoge-es-la-zeta.md) |

¹ Colombia time; 2026-11-26 03:5x UTC.

### The prime locks page (station 6 of the site)

| Id | Title | Registered | Original | Translation |
|---|---|---|---|---|
| TC024 | How hard is it to un-multiply? Stress tests of the locks | 2026-11-25 | [es](../TC024-estres-de-candados.md) | [en](TC024-estres-de-candados.md) |
| TC024-b | H3 and H4 again, after the TC024 run crashed in two parts | 2026-11-25 | [es](../TC024-b-repeticion-h3-y-h4.md) | [en](TC024-b-repeticion-h3-y-h4.md) |
| TC024-c | H4 again: the page's square root without the harness's rounding | 2026-11-25 | [es](../TC024-c-raiz-sin-redondeo.md) | [en](TC024-c-raiz-sin-redondeo.md) |
| TC024-d | H4 again, against the page's fixed lock | 2026-11-25 | [es](../TC024-d-candado-corregido.md) | [en](TC024-d-candado-corregido.md) |
| TC025 | A guard that sees weak locks ("lock G3") | 2026-11-25 | [es](../TC025-guardian-de-candados.md) | [en](TC025-guardian-de-candados.md) |

## Links inside the translations

Links to other pre-registrations point to their English translation in this folder. Links to the rest of the repo (`docs/`, `features/`, `experiments/`, `plan-externo/`, `FINDINGS.md`) point to the original files, which are in Spanish. Some originals call the Windows machine "guerra" instead of "war"; the translations say "war" and keep `guerra` inside file names and commands.
