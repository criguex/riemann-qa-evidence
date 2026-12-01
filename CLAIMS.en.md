Español: [CLAIMS.md](CLAIMS.md) (original). If this translation differs from the original, the original prevails.

# Claims, with their evidence and their limit

Each claim the project makes, with the file that supports it and what it does not say. If a claim is not here, the project does not make it.

| # | Claim | Evidence | Limit |
|---|---|---|---|
| 1 | The plan's formula and sentence 5 of Clay's text (Bombieri) are equivalent to `RiemannHypothesis` in Mathlib v4.36.0, with only the three standard axioms | [TC001](experiments/TC001/RESULTADOS.md) | Nobody independent has reviewed the transcription of Clay's text. The ξ(t) form (sentence 3) is not covered |
| 2 | Removing "non-trivial" from the statement makes it false; moving the line to c ≠ ½ makes it refutable | [TC001](experiments/TC001/RESULTADOS.md) | The refutation of the moved line uses a sign change certified by FLINT, not by Lean's kernel |
| 3 | The boundaries that TC-002 asks for are proved in Lean, including the edge Re s = 0 | [TC002](experiments/TC002/RESULTADOS.md) | They are already known theorems; here we only check that the statement satisfies them |
| 4 | Of the 4 numbers in the plan reviewed in R0, 3 were wrong or badly posed | [R0](experiments/R0/RESULTADOS.md) | Only those 4 numbers. The plan's 18 defects are in the [review](plan-externo/v1.0/REVISION.md) |
| 5 | Zeros 1 to 10⁶ computed by FLINT match Odlyzko's `zeros6` table within 4·10⁻⁹ + radius | [TC003](experiments/TC003/RESULTADOS.md), [TC003C](experiments/TC003C/RESULTADOS.md) | FLINT is both the tool and the guard |
| 6 | An engine of our own without FLINT finds the 999,351 zeros from t = 1000 to zero 10⁶, within ≤ 5·10⁻⁹ of the table | [TC003B](experiments/TC003B/RESULTADOS.md), [TC003D](experiments/TC003D/RESULTADOS.md) | Not rigorous: floating-point arithmetic with an error bound not confirmed in its source. FLINT arbitrates the count |
| 7 | A coarse-step grid can skip Lehmer's pair, and the exact count detects it | [TC004](experiments/TC004/RESULTADOS.md) | One window of heights |
| 8 | Robin holds between 5041 and 10⁹; Schoenfeld's bound, at the points tested up to 10¹²; Bach's bound, for the odd composites below 2³² | [TC007](experiments/TC007/RESULTADOS.md), [TC006](experiments/TC006/RESULTADOS.md), [TC010](experiments/TC010/RESULTADOS.md) | Finite ranges: evidence, not proof |
| 9 | The guards catch the planted traps: the plan's false zero, 9 of 9; false axioms in Lean, 6 of 7; data changes, 10 of 10 | [TC005](experiments/TC005/RESULTADOS.md), [TC011-lean](experiments/TC011-lean/RESULTADOS.md), [TC011-datos](experiments/TC011-datos/RESULTADOS.md) | The survivors are published in each result |
| 10 | The density of RSA-size primes matches the theory within 3σ, and the monitors catch their traps except smooth p − 1 | [TC009](experiments/TC009/RESULTADOS.md) | RSA's security does not depend on RH; the counterfactual part is a labeled model |
| 11 | `verificar.py` gives the same fingerprint with Python 3.13, 3.12 and 3.9, here and on GitHub | [TC012](experiments/TC012/RESULTADOS.md) | Linux only. On GitHub, 3.9 runs on Ubuntu 24.04 and the others on Ubuntu 26.04. macOS, Windows and ARM64 are missing |
| — | **None of this says that the Riemann hypothesis is true** | — | It remains open |

None of these tests is an independent reproduction: AI assistants ran them at Cristian Guerra's request.
