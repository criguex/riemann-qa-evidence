# TC023 · Resultados: ¿el `riemannZeta` de Mathlib es la zeta de verdad?

Registro previo: [prereg/TC023-alpoge-es-la-zeta.md](../../prereg/TC023-alpoge-es-la-zeta.md), commit `1cf6e7f`, hecho antes de escribir las pruebas en Lean y antes de compilar nada con Mathlib `0df444a`. Pruebas y scripts: commit `4cfe4a8`.

Uso de IA: lo diseñó, lo escribió y lo corrió un asistente de IA (Claude Code, Opus 5.5, como subagente en la MacBook de Cristian) a pedido de Cristian Guerra. **No es una reproducción independiente.**

## Dónde y con qué corrió

Igual que [TC018](../TC018/RESULTADOS.md): Mac mini de Cristian (`Mac-mini-de-CRIS.local`, Apple M2 Pro, 10 núcleos, 16 GB, Darwin 25.2.0 arm64), Lean `4.33.1`, Mathlib `0df444a` con la caché oficial, python-flint 0.9.0 (FLINT 3.6.0, Python 3.13.13) en un venv. `tools/evidencia.py` y `sellar.py` corrieron con el `python3` de Homebrew (3.15.0). La tabla de Odlyzko se leyó de `evidence/A/zeros1.gz`, que ya estaba en el repo. El script comprueba su SHA-256 contra `evidence/A/zeros1.gz.sha256` antes de usarla. No se bajó nada de la red.

| Recibo | Qué corre | Código | Duración | `cambios_sin_commit` |
|---|---|---|---|---|
| `evidence/TC023/TC023.run.json` | `asciinema rec … -c "bash experiments/TC023/correr.sh evidence/TC023 …"` | 0 | 210,43 s | **true** |

Pasos: `lake build QAGuard TC023` en 108,27 s (con `.lake/build` borrado antes); `lake env lean TC023/Zeta.lean` desde la fuente en 101,57 s; FLINT en 0,22 s. Los hashes del recibo se comprobaron en la MacBook después de traer la evidencia: coinciden.

## Declaraciones

- **`cambios_sin_commit: true`.** TC023 corrió justo después de TC018, y la carpeta `evidence/TC018` de esa corrida todavía no estaba commiteada (lanzador en la Mac mini: los dos casos seguidos). El código que corrió es el del commit `4cfe4a8` y no cambió; lo único sin commit era esa evidencia. No se repitió.
- **Ensayos de humo antes de la corrida registrada** (después de commitear el registro previo): compilé `TC023/Zeta.lean` en la Mac mini hasta que compiló y corrí una vez `correr.sh` con la evidencia fuera del repo. Ya había visto que todo salía como se predijo. Un solo cambio: en `l5_unicidad`, el conjunto abierto `{z | 1 < z.re}` necesitó su tipo explícito. Sin él, `lake build` dio error y `#print axioms` de ese teorema mostró `sorryAx` (la recuperación de errores de Lean). En la versión commiteada ya no aparece.
- **Los siete nombres de lemas** que el registro daba de memoria existen en `0df444a` con esos nombres (se buscaron con `grep` en la fuente después de registrar).
- **L5 usa el mismo método que `riemannZeta_conj` de Mathlib** (principio de identidad sobre ℂ ∖ {1}, conexo, a partir de la igualdad cerca de s = 2).
- **Agregados sin predicción (no cambian veredictos):** el valor basura ζ(1) contra el límite que lo define en la fuente de Mathlib. Ver «Observaciones no previstas».

## Hipótesis en Lean

Todas compilan desde la fuente (paso `lean`, código 0, sin `error:`), pasan `#guard_alpoge` (cierres de 52 534 a 57 891 constantes, todas de Mathlib, Lean y del proyecto, sin `rhOfAll`, `allChi`, `claimAll` ni `critAll`) y su `#print axioms` es exactamente `[propext, Classical.choice, Quot.sound]`.

| | Teorema | Predicción | Observado |
|---|---|---|---|
| L1 | `l1_modulo_uno`: L(χ, s) = ζ(s) para χ de módulo 1 | PASS | PASS |
| L2 | `l2_no_se_anula_en_uno`: L(χ, 1) ≠ 0 si χ ≠ 1 | PASS | PASS |
| L3 | `l3_serie`: ζ(s) = Σ' 1/(n + 1)^s si Re s > 1; `l3_serie_L`: L(χ, s) = serie L de χ | PASS | PASS |
| L4 | `l4_euler`: producto de Euler sobre los primos < n → ζ(s) si Re s > 1 | PASS | PASS |
| L5 | `l5_unicidad`: f derivable en ℂ ∖ {1} e igual a la serie en Re s > 1 ⟹ f = ζ en ℂ ∖ {1}; `l5_zeta_cumple`: ζ cumple las dos hipótesis | PASS | PASS |
| L6 | ζ(2) = π²/6, ζ(4) = π⁴/90, ζ(0) = −½, ζ(−1) = −1/12, ζ(−2) = 0, residuo 1 en s = 1, ζ(1) = (γ − log 4π)/2 | PASS | PASS |
| L7 | `l7_trivial`: L(1_N, s) = ∏_{p\|N}(1 − p^(−s))·ζ(s) si s ≠ 1 | PASS | PASS |

## Hipótesis numéricas (FLINT, 128 bits)

| | Qué | Predicción | Observado | Veredicto |
|---|---|---|---|---|
| F1 | ζ(2), ζ(4), ζ(0), ζ(−1), ζ(−2) contra lo cerrado de L6 | Las bolas se solapan | Se solapan las 5. ζ(2) = 1,64493406684822643647241516665…, ζ(4) = 1,08232323371113819151600369654…, ζ(0) = −0,5, ζ(−1) = −0,0833…, ζ(−2) = 0 | PASS |
| F2 | \|ζ(s) − Σ_{n≤10⁴} n^(−s)\| ≤ 10⁴^(1−σ)/(σ − 1) | Se cumple en los 4 puntos | s = 2: 9,9995·10⁻⁵ ≤ 1,0·10⁻⁴; s = 3: 4,9995·10⁻⁹ ≤ 5,0·10⁻⁹; s = 1,5 + 10i: 9,99·10⁻⁴ ≤ 0,02; s = 3 + 4i: 2,24·10⁻⁹ ≤ 5,0·10⁻⁹ | PASS |
| F3 | Primeros 100 ceros de `zeros1` contra `acb.zeta_zeros(1, 100)` | Diferencia máxima < 10⁻⁹ | Diferencia máxima 4,99·10⁻¹⁰. FLINT da parte real ½ exacta en los 100. Del 14,134725142 al 236,524229666 de la tabla | PASS |
| F4 | L de Dirichlet en FLINT | Bolas solapadas y L(χ, 1) ≠ 0 | Módulo 1 = ζ en s = 2 y s = ½ + 14i; L(1_6, 2) y L(1_10, 2) = ζ(2)·∏(1 − p⁻²); L(χ₄, 1) = π/4. Los 248 caracteres no principales de módulo ≤ 30 dan L(χ, 1) con el 0 fuera de la bola (el menor \|L\| tiene cota inferior 0,413) | PASS |

## Mutantes

| | Qué se sembró | Predicción | Observado | Veredicto |
|---|---|---|---|---|
| MZ1 | En Lean, ζ(2) = π²/8 | KILLED | `mz1_refutado : riemannZeta 2 ≠ π²/8` compila | KILLED, como se predijo |
| MZ2 | L5 sin la hipótesis de derivabilidad | KILLED | `mz2_sin_derivabilidad_es_falso` compila: `Function.update riemannZeta 0 5` coincide con la serie en Re s > 1 y vale 5 ≠ −½ en 0 | KILLED, como se predijo |
| MZ3 | En el comparador de F1, ζ(2) cerrado = π²/8 | KILLED | DISTINTO | KILLED, como se predijo |
| MZ4 | Cero 50 de la tabla + 10⁻⁶ (143,111846808) | KILLED | Diferencia máxima 1,0004·10⁻⁶: DISTINTO | KILLED, como se predijo |
| MZ5 | Cero 50 + 10⁻¹⁰ (143,1118458081) | **SURVIVED** | Diferencia máxima 4,99·10⁻¹⁰ (la misma de la base): IGUAL | **SURVIVED, como se predijo** |

**16 de 16 filas como se predijo** (`evidence/TC023/TC023.json`, `todo_como_se_predijo: true`).

**El sobreviviente, tal cual:** MZ5 pasa porque el comparador no puede ver un error menor que la resolución de la tabla (9 decimales, error de redondeo ≤ 5·10⁻¹⁰). La diferencia que mide se queda en 4,99·10⁻¹⁰, que ya existía en otro cero de la base. Un error de 10⁻¹⁰ en la tabla de Odlyzko pasaría este comparador.

## Observaciones no previstas (se registran sin interpretar)

- **El valor basura de ζ(1), por el límite (agregado).** La fuente de Mathlib define ζ(1) como lim_{s→1} [ζ(s) − 1/((s − 1)·Γℝ(s))]. FLINT, en s = 1 + 10⁻⁴⁰ y a 640 bits, da −0,976904291033878966185689752094, y (γ − log 4π)/2 da lo mismo con diferencia ≤ 5,2·10⁻⁴¹. Coincide con L6 (`riemannZeta_one`).
- **F2 en s = 2 queda justo bajo la cota** (9,9995·10⁻⁵ contra 1,0·10⁻⁴): la cota por la integral es casi exacta cuando σ = 2.
- **Todos los teoremas muestran los tres axiomas**, incluso los de una línea que solo citan un lema de Mathlib. En TC001 se vio que `#print axioms` recorre también el tipo: «solo axiomas estándar» no distingue una prueba constructiva de una clásica.

## Qué dice y qué NO dice

- **Dice:** el `riemannZeta` de Mathlib `0df444a` (el que usa el enunciado de Alpöge) es la serie Σ n^(−s) en Re s > 1, tiene su producto de Euler y sus valores clásicos. Es **la única** función derivable en ℂ ∖ {1} que coincide con esa serie, y eso está demostrado en Lean con solo los axiomas estándar. Las `LFunction` de Dirichlet de módulo 1 son ζ; todas son la serie L en Re s > 1 y no se anulan en s = 1 para χ ≠ 1. FLINT da los mismos números en los puntos comparados, y los 100 primeros ceros coinciden con la tabla de Odlyzko a menos de 5·10⁻¹⁰. Quitar la hipótesis de derivabilidad rompe la unicidad, y Lean lo demuestra.
- **No dice:**
  - Nada sobre la verdad de RH ni sobre la prueba de Alpöge.
  - No demuestra en Lean que FLINT calcule la misma función: L5 dice que hay una sola función con esas propiedades, pero que `acb.zeta` sea esa función es un hecho de FLINT que aquí no se revisa. F1 a F4 lo contrastan en puntos.
  - El valor en s = 1 es una convención de Mathlib (valor basura), no la zeta clásica, que ahí tiene un polo.
  - Los axiomas de las declaraciones de Mathlib vienen de la caché oficial (TC022).
  - De la tabla de Odlyzko solo se compararon los primeros 100 ceros; el millón completo ya se comparó en TC003 y TC003C.
  - Lo corrió una IA: no es una reproducción independiente.

## Video

`evidence/TC023/video/TC023.gif` y `.mp4`, convertidos en la MacBook con `tools/video_cast.py` desde `TC023.cast` (asciinema en la Mac mini): velocidad 1×, pausas recortadas a 1,5 s y último cuadro fijo 8 s. **No muestran el tiempo real** (210,4 s reales, 14,7 s de video; ver `TC023.video.json`).
