Spanish original: [RESULTADOS.md](RESULTADOS.md). Translated with AI assistance; if they differ, the Spanish original prevails.

# TC-008 · Table of |π(x) − li(x)| / x^0.49 · Results (BLOCKED on the formal side)

Pre-registration: [prereg/TC008-tabla-x049.md](../../prereg/TC008-tabla-x049.md), commit `b1c04ab`. Script committed before running: `6220268`. Run on 2026-11-25 by an AI assistant (Claude) at Cristian Guerra's request, with `tools/evidencia.py` (receipts `evidence/TC008/TC008.run.json` and `TC008-M1.run.json`, `cambios_sin_commit: false`). Environment: TC-006's (python-flint 0.9.0, mpmath 1.3.0). Input: `evidence/TC006/tc006.json` (its SHA-256 is in the receipt).

## Why it is blocked (DEF-12)

The plan takes the rejection of a proof of «π(x) − li(x) = O(x^0.49)» as evidence that the statement is false. That a proof does not compile does not prove it is false. Refuting O(x^0.49) would require Littlewood's theorem (π(x) − li(x) changes sign infinitely often), which is not formalized; and numerically it is out of reach in feasible ranges. That is why there is no refutation or confirmation hypothesis. Only the table is published.

## Declarations

- Smoke test of the script on TC-006's data before the receipt run (same code, same output). Nothing changed.
- TC-006's points with x ≥ 10 were tabulated: 92 of the 96 (2, 3, 5 and 7 are left out). See `evidence/TC008/tc008.md`.

## The table

In full in [`evidence/TC008/tc008.md`](../../evidence/TC008/tc008.md) and with 25 digits in `evidence/TC008/tc008.json`. Excerpt (powers of 10):

| x | π(x) | π(x) − li(x) | \|π − li\| / x^0.49 | \|π − li\| / √x |
|---|---|---|---|---|
| 10³ | 168 | −9.610 | 0.3256 | 0.3039 |
| 10⁶ | 78,498 | −129.5 | 0.1487 | 0.1295 |
| 10⁹ | 50,847,534 | −1,700.96 | 0.06617 | 0.05379 |
| 10¹⁰ | 455,052,511 | −3,103.59 | 0.03907 | 0.03104 |
| 10¹¹ | 4,118,054,813 | −11,587.62 | 0.04721 | 0.03664 |
| 10¹² | 37,607,912,018 | −38,262.80 | 0.05044 | 0.03826 |

## Control and mutant

| | Prediction | Observed | Verdict |
|---|---|---|---|
| C1 · recomputation with mpmath (50 digits) at 10⁶ and 10⁹ | agrees to 10⁻²⁰ relative | relative difference 1.95·10⁻²⁵ and 6.5·10⁻²⁶ | responds |
| M1 · exponent 0.5 in the FLINT table | KILLED by C1 | C1 fails (relative difference 0.129 and 0.187); exit code 3 | **KILLED**, as predicted |

## Unpredicted observations (without interpretation)

- At the 92 points π(x) < li(x) (negative difference).
- No ratio with x ≥ 10⁶ exceeds 0.15; the table's ratio is not monotonic (there are jumps between neighboring points). Nothing is concluded from this.

## What this shows and what it does NOT show

- **Shows:** the values of |π(x) − li(x)|/x^0.49 at 92 points up to 10¹², computed with balls and cross-checked with mpmath.
- **Does NOT show:** this table **neither refutes nor confirms** that π(x) − li(x) = O(x^0.49): a finite table says nothing about the asymptotic order. Nor does it say anything about the truth of the Riemann hypothesis, nor is it an independent reproduction.
