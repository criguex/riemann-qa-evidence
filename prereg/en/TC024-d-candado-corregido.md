Translation of [prereg/TC024-d-candado-corregido.md](../TC024-d-candado-corregido.md), registered on 2026-11-25. Translated with AI assistance after registration; the Spanish original is the registered document and prevails.

# TC024-d · H4 again, against the page's fixed lock

Registered on 2026-11-25, **after** seeing TC024-c and before the TC024-d run with a receipt. It complements [TC024-estres-de-candados.md](TC024-estres-de-candados.md), [TC024-b-repeticion-h3-y-h4.md](TC024-b-repeticion-h3-y-h4.md) and [TC024-c-raiz-sin-redondeo.md](TC024-c-raiz-sin-redondeo.md), which are not edited. The scripts with a receipt (`pagina.mjs`, `pagina_b.mjs`, `pagina_c.mjs` and their `correr*.sh`) are not touched either.

AI use: written and run by an AI assistant (Claude Code, Opus 5.5) at the request of Cristian Guerra, on the `sitio-mejoras` branch. The same assistant fixed the page: **it is not an independent test**.

Translator's note on names: «guerra» in the Spanish original is the machine called "war" in other pre-registrations; this translation writes "war". Texts shown on the (Spanish) page are kept in Spanish, with an English gloss.

## What changed in the page

`site/candados.html` (station 6), only in its second `<script>` and in texts:

- **Inputs checked in the JavaScript**, even though the interface does not let anyone type them. `armar`, `esPrimo`, `raiz` and the spy (`fermat`) reject with a clear message (`EntradaMala`; on screen, the message and `data-aviso` in the output): text, empty, decimals, zero, negatives, p or q that are not prime (with a small divisor if there is one: «15 no es primo: 15 = 3 × 5», "15 is not prime: 15 = 3 × 5"), p or q smaller than 11, p = q, even n, prime n, and any number from the limit on: «Este número es muy grande para esta página» ("This number is too big for this page").
- **The limit:** 3317044064679887385961981 = A014233(13), the smallest odd number that fools Miller–Rabin with the first 13 prime bases (2 to 41). The term is confirmed against the OEIS b-file in [F1](../../experiments/F1/RESULTADOS.md) (A3).
- **`esPrimo`:** Miller–Rabin with the first 13 prime bases (before, 12, from 2 to 37: mutant MB of TC010). By A014233(13), it is exact for every n smaller than the limit, and the page accepts nothing larger.
- **`raiz`:** exact with integers (Number only below 2⁵², where it is exact; Newton with BigInt above), with the same limit.
- **The spy:** before trying, it checks that n is a positive integer, odd, not prime and smaller than the limit. If the trick splits n into two numbers that are not prime, it says so and does not say «los primos eran» ("the primes were").
- **New text, «Algunas letras se abren sin la llave» ("Some letters open without the key"):** with the key the child chose, the page computes which letters (from B on) satisfy mᵉ < n and shows an example with the e-th root. When locking, if the message has one of those letters, the status says so instead of saying «son solo números raros» ("they are just strange numbers").
- With p = q, the new page clears `cuenta-n` and `cuenta-d`; the old one left those of the previous lock.

## Seen before this pre-registration (smoke, does not count)

Two smoke runs of `pagina_d.mjs` on war (Node v22.23.5), with the page as it stands in this commit:

1. Everything as predicted below, except **S2**: the harness assumed that every pair has some letter with mᵉ < n, and in 16 of the 420 pairs (e = 11 or more) there is none; the page correctly said «ninguna letra…» ("no letter…"). The error was in the harness; it was fixed in `pagina_d.mjs` before this pre-registration.
2. With the harness fixed: 69 of 69 cases with a prediction as predicted, E16 without prediction, code 0, in ≈ 5 s.

That is: the predictions below have already been seen to hold in the smoke test. The run with a receipt serves to leave it sealed on a clean clone with this pre-registration committed.

## What is run

- `experiments/TC024/pagina_d.mjs`: a new copy of the TC024-c harness, with the same fake DOM and the same oracle (`evidence/TC024/h4_oraculo.json`). It adds the class "rechaza con aviso" (rejects with a warning) for `EntradaMala` and `data-aviso`, and compares with the old page (`git show dd8ac36:site/candados.html`, SHA-256 `b4bfcc8d…7b27`, the one TC024-c tested).
- `experiments/TC024/correr_d.sh`, with `tools/evidencia.py --id TC024-d` and `experiments/B0/sellar.py`, on war, on a clean clone passed with `git bundle`.
- No separate analysis: `pagina_d.mjs` writes `h4.json` with the cases, the summary and the verdict, and exits with code 0 only if the verdict is PASS.

## Predictions

**Verdict H4-d = PASS** if every case with a prediction comes out as predicted and **no** case comes out "hangs", "exception" or "false" (the latent failures of TC024-c disappear). By group:

| Group | Cases | Prediction |
|---|---|---|
| Lock (K) | K1 (61 and 53), K13 (101 and 103), K14 (1000003 and 1000033) | ok: locks and unlocks «HOLA» |
| | K2 (p = q), K3 (0), K4 (1), K5 (−7), K6 (15 and 21), K7 (2 and 3), K8 (primes of 1024 bits), K9 («abc»), K10 («»), K11 («7.5»), K12 («1e2»), K15 (91), K16 (the limit), K17 (10⁴⁰⁰) | rejects with a warning |
| Message (T) | T1 empty | rejects with a warning |
| | T2 to T5 (eñes, 100,000 letters, HTML, ligature) | ok, no injection |
| Interface | **U1**, the 441 pairs of the `<select>` | ok, with the same numbers as TC024-c: 420 ok, 21 rejections (p = q), 2,314 of 10,920 letters with mᵉ < n, 404 pairs with some letter other than A, 52 fixed letters other than A in 30 pairs |
| | **U2**, the old page and the new one, on the 1,323 runs of U1 | identical in `publica`, `secreta`, `cuenta-n`, `cuenta-d`, the final status and the table. In the 63 runs with p = q, `cuenta-n` and `cuenta-d` are not compared: the new page leaves them empty and the old one does not (63 of 63) |
| Without the key | **S1**, the example with 61 and 53 | n = 3233, e = 7; «La B es el 2, y 2 × 2 × 2 × 2 × 2 × 2 × 2 = 128» ("B is 2, and 2 × 2 × 2 × 2 × 2 × 2 × 2 = 128"); «le sale 2: ¡la B, sin la llave!» ("they get 2: B, without the key!"); «letras: B, C» ("letters: B, C") |
| | **S2**, the 420 pairs | the page's list equals the oracle's (m ≥ 2, mᵉ < n) in 420 of 420; 1,894 letters (2,314 − 420 for A); 404 pairs with an example that really opens and 16 that say «ninguna letra» ("no letter") |
| esPrimo (E) | E1 to E4 | ok (same as FLINT) |
| | **E5** (318665857834031151167461) | **ok**: says composite (before, "false") |
| | E6 (3317044064679887385961981, the limit), E7 (2¹²⁷ − 1), E8 (2⁵²¹ − 1), E9 (1024-bit prime), E10 (2048-bit semiprime) | rejects with a warning: «muy grande para esta página» ("too big for this page") |
| | E11 (0 and 1 → not prime), E12 (7 as a Number → prime), E17 (the spy's locks: composite n, prime p and q) | ok |
| | E13 (−5), E14 («abc»), E15 (7.5) | rejects with a warning |
| | E16 (limit − 2) | no prediction: there is no oracle for it in `h4_oraculo.json` |
| raiz (R) | n of 40, 60, 80, 81 and 82 bits (smaller than the limit); R0 (0 to 4); R-exacta (k² − 1, k² and k² + 1 for 2,004 values of k up to √limit) | ok, exact |
| | n of 100, 160, 1024 and 2048 bits; −4; «x» | rejects with a warning |
| Spy (F) | F1 «cerca» (close) | opens correctly (in 1 step) |
| | F2 «lejos» (far), F14 (318665857834031151167461: its primes are not close) | does not open in 100,000 steps |
| | F6 (10007²), F12 (15) | opens correctly |
| | F3 (101, prime), F4 (0), F5 (1), F7 (−15), F8 (256 bits), F9 (2048 bits), F10 (4, even), F11 (45 = 5 × 9), F13 («abc») | rejects with a warning |

## What this does not show

- That the page is secure as a lock: it is still toy RSA, with single letters and a small e, and it says so.
- That Miller–Rabin with 13 bases is exact above the limit: it is not (A014233(13) fools it), and that is why the page does not accept those numbers.
- Nothing about the Riemann hypothesis.
