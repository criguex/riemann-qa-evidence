Español: [README.md](README.md) (original). If this translation differs from the original, the original prevails. The `.feature` files themselves are in Spanish.

# Scenarios in Gherkin

Each `.feature` file is a user story of the audit, written in Gherkin in Spanish (`# language: es`): **Dado** (Given) the context, **Cuando** (When) the action and **Entonces** (Then) the result that can be measured. The **Pero** (But) line of each scenario says what that scenario does not claim.

The stories follow the chain of [TRAZABILIDAD.en.md](../TRAZABILIDAD.en.md): requirement (REQ-RH) → story (US) → criterion → test case (TC). What does not come from the external plan (the earlier tests, R0, the sources F1 and F2, and Alpöge's proof) has its own story.

## Index

The status words are the tags used in the files: *cumple* (met), *falla* (failed), *sobrevive* (survived), *bloqueado* (blocked), *pendiente* (pending), *medición* (measurement), *no comprobable* (not checkable), *inválida* (invalid). They are explained below.

| File | Story | Cases | Scenarios | Status |
| --- | --- | --- | --- | --- |
| [00-pruebas-previas.feature](00-pruebas-previas.feature) | HU-00 · Odlyzko's table and our zero counter deserve trust | A, B, B2, C | 9 | 6 met · 2 failed (1 invalid: B) · 1 survived |
| [01-revision-del-plan.feature](01-revision-del-plan.feature) | HU-R0 · The external plan's numbers are reviewed before using it | R0 | 3 | 2 met · 1 measurement |
| [02-enunciado-en-lean.feature](02-enunciado-en-lean.feature) | HU-01 (REQ-RH-001) · The statement in Lean is Mathlib's and changed versions do not pass | TC001, TC002 | 11 | 9 met · 1 survived · 1 failed |
| [03-ceros-del-millon.feature](03-ceros-del-millon.feature) | HU-02 (REQ-RH-002) · The first million zeros match the table and an engine of our own | TC003, TC003C, TC003B, TC003D | 15 | 12 met · 1 survived · 1 failed · 1 pending |
| [04-malla-y-certificados.feature](04-malla-y-certificados.feature) | HU-02 (REQ-RH-002) · A coarse grid does not skip zeros without anyone noticing, and a false certificate does not pass | TC004, TC005 | 10 | 8 met · 1 survived · 1 pending |
| [05-consecuencias-conocidas.feature](05-consecuencias-conocidas.feature) | HU-03 (REQ-RH-003) · The known consequences of the hypothesis hold in finite ranges | TC006, TC007, TC008 | 13 | 7 met · 2 failed · 3 blocked · 1 measurement |
| [06-primos-y-criptografia.feature](06-primos-y-criptografia.feature) | HU-04 (REQ-RH-004) · RSA-size primes behave as the theory says and the monitors see the traps | TC009 (a, b, c, d and d2), TC010 | 14 | 10 met · 2 survived · 2 failed (1 invalid: C-d2 of TC009-d) |
| [07-integridad.feature](07-integridad.feature) | HU-05 (REQ-RH-005) · The data guards and the Lean guards catch the planted traps | TC011-datos, TC011-lean, G1, G2 | 18 | 13 met · 2 survived · 3 failed |
| [08-reproducibilidad.feature](08-reproducibilidad.feature) | HU-05 (REQ-RH-005) · verificar.py gives the same fingerprint on other interpreters, environments and on GitHub | TC012 | 6 | 4 met · 1 survived · 1 failed |
| [09-fuentes.feature](09-fuentes.feature) | HU-F · What came from memory is confirmed in the original source | F1, F2 | 5 | 3 met · 1 failed · 1 pending |
| [10-candados-estres.feature](10-candados-estres.feature) | HU-CANDADOS · An RSA lock does not open without knowing p and q, and a badly made one does (station 6 of the site) | TC024 (and TC024-b, TC024-c, TC024-d) | 12 | 10 met · 1 survived · 1 failed (latent faults of the page, fixed in TC024-d) |
| [11-guardian-de-candados.feature](11-guardian-de-candados.feature) | HU-CANDADOS · A guard that sees the weak locks (G3: size, smoothness of p − 1, \|p − q\| and gcd(p − 1, e)) | TC025 | 9 | 7 met · 2 survived (blind spot of the bound B and range of e, predicted) |
| [alpoge/01-piloto-build.feature](alpoge/01-piloto-build.feature) | HU-B0 · Measure how much it costs to build Alpöge's proof before building all of it | B0 | 4 | 3 met · 1 measurement |
| [alpoge/02-integridad-del-espejo.feature](alpoge/02-integridad-del-espejo.feature) | HU-ALP-1 · The guards of the tamnd mirror see changes to Alpöge's proof | TC013 | 6 | 4 met · 2 survived |
| [alpoge/03-cifras-y-cierre.feature](alpoge/03-cifras-y-cierre.feature) | HU-ALP-2 · The published numbers add up and the whole archive is on the path of Main | TC014 | 4 | 2 met · 1 failed · 1 pending |
| [alpoge/04-escaneres-de-atajos.feature](alpoge/04-escaneres-de-atajos.feature) | HU-ALP-3 · The text scanners see some shortcuts, not all | TC015 | 6 | 3 met · 2 survived · 1 pending |
| [alpoge/05-vigencia-del-kernel.feature](alpoge/05-vigencia-del-kernel.feature) | HU-ALP-4 · The kernel that accepted the proof has the known soundness fixes | TC016 | 3 | 2 met · 1 measurement |
| [alpoge/06-mutantes-del-enunciado.feature](alpoge/06-mutantes-del-enunciado.feature) | HU-ALP-6 · Each symbol of Alpöge's statement does work, or we know which one is redundant | TC018 (and TC018-b); M3d in TC018-m3 | 6 | 5 met · 1 failed (run crashed in the summary) |
| [alpoge/07-es-la-zeta.feature](alpoge/07-es-la-zeta.feature) | HU-ALP-7 · The Mathlib riemannZeta that Alpöge uses is the classical zeta | TC023 | 4 | 3 met · 1 survived |
| [alpoge/08-build-completo.feature](alpoge/08-build-completo.feature) | HU-B1 · Alpöge's proof builds completely on war | B1 (cut short on Nov 28), B1-b (finished: builds completely) and B1-c (confirmation, no results in the repository) | 9 | 4 met · 3 failed (B1 cut short) · 1 pending · 1 measurement |
| [alpoge/09-lo-que-afirma-alpoge.feature](alpoge/09-lo-que-afirma-alpoge.feature) | HU-ALP-NOTA · What Alpöge claims in his note is split into measured, pending and not checkable | Reading of the note against TC013, TC014, TC015, TC016, TC018, TC023, B0, B1 and TC017 (pending TC019 to TC022) | 25 | 6 met · 2 pending · 17 not checkable |
| [alpoge/10-cache-de-mathlib.feature](alpoge/10-cache-de-mathlib.feature) | HU-ALP-10 · The official Mathlib cache is what comes out of building Mathlib from source | TC022a (and x, x-b, y); TC022a-L (Linux x86_64, on guerra) | 14 | 7 met · 5 failed · 2 measurement |
| [alpoge/11-axiomas.feature](alpoge/11-axiomas.feature) | HU-ALP-11 · Alpöge's proof uses only the three standard axioms, and nothing in the project depends on another | TC017 (war: TC017-c counts; Mac mini: TC017-macmini-b) | 11 | 8 met · 2 failed (H6 on the Mac mini; H7, the guard without the lakefile options) · 1 measurement |
| [alpoge/12-comparator.feature](alpoge/12-comparator.feature) | HU-ALP-12 · Comparator accepts Alpöge's proof against the challenge and catches the traps that slipped past us | TC019 (TC019-a done on the Mac mini; part b, pending B1) | 6 | 2 met · 4 pending |
| [alpoge/13-trampas-en-el-fondo.feature](alpoge/13-trampas-en-el-fondo.feature) | HU-ALP-13 · A trap compiled deep in the closure of Main is seen by some guard | TC020 (registered, pending B1) | 4 | 4 pending |
| [alpoge/14-kernel-independiente.feature](alpoge/14-kernel-independiente.feature) | HU-ALP-14 · Kernels that did not build Alpöge's proof accept it, and refuse a mutated export | TC021 (registered, pending B1) | 5 | 5 pending |

In total, 232 scenarios: 140 met, 17 survived, 26 failed (2 of them invalid and 3 from a run that was cut short), 3 blocked, 21 pending, 8 measurement and 17 not checkable. A "Scenario Outline" (*Esquema del escenario*) counts as one scenario, even if its `Examples` (*Ejemplos*) table has several rows.

## How to read the tags

- `@HU-…` is the story and `@REQ-RH-…` the plan's requirement. `@CA-x.y` is the acceptance criterion, and `@TC0xx`, `@A`, `@F1`, etc. the test case that backs it.
- `@cumple` (met): what was observed matches what was registered before running. It includes the mutants that died (KILLED) as predicted and the controls that responded.
- `@falla` (failed): a registered prediction that did not hold, a control that did not respond or a run that failed. They are published just like the hits.
- `@inválida` (invalid): the control failed and the part it controlled does not count (B; M6 of TC009-d).
- `@cortada` (cut short): goes together with `@falla` when the run was cut short by the infrastructure before it could decide, not by what it measured (B1, cut short by WSL's memory; B1-b finished it).
- `@sobrevive` (survived): a mutant that got past a guard (SURVIVED). Each scenario says whether it was predicted and why it gets through.
- `@equivalente` (equivalent): a mutant that does not change the meaning (EQUIVALENT), or that changes it only in a junk value. It goes together with `@cumple` if it was predicted.
- `@bloqueado` (blocked): it cannot be done today, with the reason (DEF-02, DEF-12).
- `@pendiente` (pending): something is missing to decide; the scenario says what.
- `@medición` (measurement): a number published without a hypothesis.
- `@contradice` (contradicts): what a third party claims (for example, Alpöge's note) clashes with what was measured. Today there is none.
- `@no-comprobable` (not checkable): a third party's claim that we cannot measure with what we have (background mathematics, opinions, the process with Claude). It does not mean it is false.
- In `alpoge/09-lo-que-afirma-alpoge.feature`, `@cumple` means that the note's claim is measured and matches the repository, and `@pendiente` that B1 or a case that depends on it is missing.

Each scenario points to its evidence (`evidence/…`) and each file names, in its header comment, its pre-registration with the commit that added it.

## What they are and what they are not

These scenarios describe checks that have already been run and point to their evidence. They are not automated tests: there are no programmed steps behind them. What does run on every push is in [`verificar.py`](../verificar.py).

None of them says that the Riemann hypothesis is true. None is an independent reproduction: AI assistants ran the tests at Cristian Guerra's request.

## Differences with TRAZABILIDAD.md

- The pre-registration commits of A, B, B2 and C come from each `RESULTADOS.md` and from `git log` (A `8e9e56a`; B and C `342b44d`; B2 `90ad8ca`). `TRAZABILIDAD.md` gives `8a3a1ff` for all four, which is the commit of B2's results.
- For TC009, `TRAZABILIDAD.md` only names the registration of d2 (`0e96c55`); the main registration is `4a82802`.
- TC013 to TC016, TC018, TC023, F1 and F2 are not yet in `TRAZABILIDAD.md`.
- TC017, TC019, TC020 and TC021 have a pre-registration and a `.feature` before running: their scenarios stay `@pendiente` until they run on war on the build that B1-b finished (Nov 29) (the plan is in [`docs/PLAN-fase-build.en.md`](../docs/PLAN-fase-build.en.md)). The Mac mini parts already ran (Nov 26): in TC017, H6 (`@falla`) and the controls K1 and K2 (`@cumple`; the controls scenario was split in two, and K3, which belongs to war, stayed apart as `@pendiente`); in TC019, the traps S1 to S9 (`@cumple`).

**Note on this translation (2026-12-01):** the Spanish original has not been updated since TC017-c. TC019-b2 and TC021 have since run on war without a verdict (memory), and TC020-b is the next run; see [docs/HALLAZGOS.en.md](../docs/HALLAZGOS.en.md).
