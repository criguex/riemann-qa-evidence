Translation of [prereg/TC024-b-repeticion-h3-y-h4.md](../TC024-b-repeticion-h3-y-h4.md), registered on 2026-11-25. Translated with AI assistance after registration; the Spanish original is the registered document and prevails.

# TC024-b · H3 and H4 again, after the TC024 run crashed in two parts

Registered on 2026-11-25, **after** seeing the TC024 run and before running TC024-b. It complements [TC024-estres-de-candados.md](TC024-estres-de-candados.md), which is not edited.

AI use: written and run by an AI assistant (Claude Code, Opus 5.5) at the request of Cristian Guerra.

Translator's note on names: «guerra» in the Spanish original is the machine called "war" in other pre-registrations; this translation writes "war".

## What happened in TC024

In H3, `h3()` in `experiments/TC024/tc024.py` did `factor, extra = r["res"]`, but the ρ attack returns three values (factor, steps, restarts). On the CONTROL, M1, M2 and M3 locks ρ hit its 60 s cap without returning anything and the line was not executed; on M4, ρ did open the lock and the H3 process crashed with `ValueError: too many values to unpack (expected 2)` (at second 767 of the sealed log). M4 was left without ρ and FLINT and `h3.json` ended up with 4 of the 5 locks. The error is mine: the H3 smoke test only called each attack with small numbers and never went through that line with ρ.

Second error, in H4: in the U1 sweep, `pagina.mjs` did `/^n = (\d+), e = (\d+)$/.exec(…).map(BigInt)`, which also applies `BigInt` to the whole matched text («n = 143, e = 7»), and Node crashed with `SyntaxError` (second 1780). K1 to K12 and T1 to T5 ran (all 17 as predicted); U1, E, R and F did not run and `h4.json` was not written. The H4 smoke test had only run K1.

H1, C-VER and H2 finished fine. The TC024 run ended with code 1 (`evidence/TC024/TC024.run.json`) and its evidence stays as it is.

## Seen before this pre-registration

The whole TC024 log until it ended: H1, C-VER, all of H2, the partial analysis (TC024's `veredictos.json`) and in H4 the cases K1 to K12 and T1 to T5. In H3, the results of CONTROL, M1, M2 and M3 under the five attacks, and on M4 those of Fermat, p − 1 and trial division (trial division opened M4 in 0.19 s). What is missing from H3 is M4 with ρ and with FLINT.

## What is run

- `experiments/TC024/h3_b.py`: a copy of `h3()` with **a single line changed** (it takes the first two values and keeps the restarts separately). `tc024.py` is not touched, because it already has a receipt. Same locks (same seeds), same attacks, same caps and same memory limit.
- **All five locks** are repeated, not only M4: that way H3 comes out of a single complete run, and it can also be seen whether the times of CONTROL to M3 repeat.
- `experiments/TC024/pagina_b.mjs`: a copy of `pagina.mjs` with **a single line changed** (`.slice(1).map(BigInt)`), with the same predictions. It uses TC024's oracle (`evidence/TC024/h4_oraculo.json`, deterministic). All of H4 is run again, including K and T. Before this run, the mechanics of `pagina_b.mjs` were tested against a fake page with dummy functions (`candados_falso.html`, outside the repo), without running the real page.
- `experiments/TC024/analizar_b.py` runs `analizar.py` unchanged with TC024's H1, H2 and C-VER (copied, not moved) and TC024-b's H3 and H4.
- Receipt: `tools/evidencia.py --id TC024-b`, on war, on a clean clone with TC024's evidence already committed.

## Predictions

The same as H3 and H4 in the TC024 pre-registration, unchanged (those of H4 are in `pagina_b.mjs`, the same as in `pagina.mjs`). For M4: ρ opens in 10⁻⁴ to 0.1 s; FLINT still has no prediction. For CONTROL to M3, which have already been seen, the same opens/does-not-open result as in TC024 is expected (times may vary because of machine noise). The H3 and H4 verdicts that are published are those of TC024-b; TC024's stay in its `h3.json` and its log as a crashed run.

## What does NOT change

H1, H2 and C-VER count from TC024. None of that is repeated.
