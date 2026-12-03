Translation of [prereg/TC008-tabla-x049.md](../TC008-tabla-x049.md), registered on 2026-11-25. Translated with AI assistance after registration; the Spanish original is the registered document and prevails.

# TC-008 · Table of |π(x) − li(x)| / x^0.49 (BLOCKED on the formal side)

Registered on 2026-11-25, before writing the script and before computing any value of the table.

AI use: this pre-registration and the script are done by an AI assistant (Claude) at the request of Cristian Guerra. It corrects TC-008 of the external plan according to `plan-externo/v1.0/REVISION.md` (DEF-12).

## Why it is blocked

The plan asks that a proof of "π(x) − li(x) = O(x^0.49)" be "rejected" and takes that as evidence that the statement is false. That a proof does not compile does not prove that the statement is false (DEF-12). Refuting O(x^0.49) would require Littlewood's theorem (π(x) − li(x) changes sign infinitely often, with size ≥ √x·ln ln ln x/ln x), which **is not formalized**; and numerically it is not reached at feasible ranges. That is why **there is no refutation hypothesis** and no confirmation hypothesis. Only a data table is published.

## What is done

- Input: the output of TC-006 (`evidence/TC006/tc006.json`, SHA-256 in the receipt of this run), which carries exact π(x) and li(x) in 128-bit balls at each point of P.
- Output: a table with x, π(x), li(x), π(x) − li(x), |π(x) − li(x)| / x^0.49 (4 significant digits) and, as a reference, |π(x) − li(x)| / √x. Computed with balls (x^0.49 = exp(0.49·ln x)); the exponent 0.49 is fixed here.
- Only the x from TC-006 that satisfy x ≥ 10 and that TC-006 declared valid (its controls passed) are tabulated. If TC-006 is INVALID, TC-008 is not run.

## Fixed inputs

`tc006.json` from TC-006 (hash in the receipt); python-flint 0.9.0, Python 3.13.18. Code: `experiments/TC008/tabla.py`.

## Seen before registering

Nothing of the table. Nothing of TC-006 has been run yet.

## Control

- **C1 · recomputation by another route.** For x = 10^6 and x = 10^9, the ratio is recomputed with `mpmath` at 50 digits (mpmath's li, π from TC-006) and must match FLINT's to 10⁻²⁰ relative. Otherwise the table is INVALID.

## Mutant (guard = C1)

- **M1.** Exponent 0.49 changed to 0.5 in the FLINT table (not in mpmath): **KILLED by C1**.

## What is done with the result

The table is published without interpreting it. It is not predicted whether the ratios grow or shrink; if a trend is seen it is noted as an unpredicted observation, with no conclusion. The table **neither refutes nor confirms** anything: a finite table says nothing about the asymptotic order, and nothing about RH.

## Evidence kept

`evidence/TC008/`: receipt, output, `tc008.json`, table in Markdown.
