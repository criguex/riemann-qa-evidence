# TC018 · Resultados: mutantes del enunciado de la prueba de Alpöge

Registro previo: [prereg/TC018-alpoge-mutantes-del-enunciado.md](../../prereg/TC018-alpoge-mutantes-del-enunciado.md), commit `1cf6e7f`, hecho antes de escribir las pruebas en Lean y antes de compilar nada con Mathlib `0df444a`. Pruebas y scripts: commit `4cfe4a8`. Copia corregida del resumen para la repetición: commit `410c976`.

Uso de IA: lo diseñó, lo escribió y lo corrió un asistente de IA (Claude Code, Opus 5.5, como subagente en la MacBook de Cristian) a pedido de Cristian Guerra. **No es una reproducción independiente.**

## Dónde y con qué corrió

Mac mini de Cristian (`Mac-mini-de-CRIS.local`, Apple M2 Pro, 10 núcleos, 16 GB, Darwin 25.2.0 arm64), con Lean `4.33.1` (commit `819816b2e0a3`), Lake `5.0.0-src+819816b` y Mathlib `0df444a360eaa60ab8c11dca51a86af692955474` con la caché oficial (`lake exe cache get`). Las versiones de los 9 paquetes coinciden con el manifiesto de Alpöge (C3). FLINT: python-flint 0.9.0 (FLINT 3.6.0) con Python 3.13.13, en un venv. `tools/evidencia.py`, `sellar.py` y los resúmenes corrieron con el `python3` de Homebrew (3.15.0), que va primero en el `PATH` del lanzador.

| Recibo | Qué corre | Código | Duración | `cambios_sin_commit` |
|---|---|---|---|---|
| `evidence/TC018/TC018.run.json` | `asciinema rec … -c "bash experiments/TC018/correr.sh evidence/TC018 …"` | **1** | 482,95 s | false |
| `evidence/TC018-b/TC018-b.run.json` | lo mismo con `correr_b.sh` (usa `resumen_b.py`) | 0 | 478,75 s | false |

Cada paso quedó sellado línea por línea (`*.tsv`, con `experiments/B0/sellar.py`) y la terminal grabada con asciinema 3.2.1 (`video/*.cast`, formato asciicast v2). Los hashes de los recibos se comprobaron en la MacBook después de traer la evidencia por `tar` sobre ssh: todas las salidas, entradas y resultados coinciden.

### La corrida TC018 falló por un error del script, y se repitió como TC018-b

- En TC018 todos los pasos de Lean y FLINT terminaron con el código esperado (ver `evidence/TC018/codigos.txt`), pero `resumen.py` se cayó con `ValueError: too many values to unpack`, no escribió `TC018.json` y el recibo dice `resultados_faltantes: ["evidence/TC018/TC018.json"]`.
- **Causa:** después del ensayo de humo cambié `resumen.py` con un reemplazo de texto (`", False)"` → `")"`) para exigir la guarda en todos los teoremas. El reemplazo también le quitó el `False` a la tupla `("C2e_control_pasa", False)`. No volví a ensayar TC018 después de ese cambio.
- Se publica tal cual. La repetición usa un **script nuevo** (`correr_b.sh` y `resumen_b.py`, que difieren solo en esa tupla y en los comentarios), con otro id y otra carpeta, para que el recibo de TC018 siga apuntando a lo que corrió (lección F2 y F9 de `FINDINGS.md`).
- **Consecuencia para `verificar.py`:** el chequeo 2 marca como problema cualquier recibo con `resultados_faltantes`, así que el recibo de TC018 lo va a hacer fallar. No lo cambié: un guardián se cambia con registro previo (como G1). Lo decide Cristian.
- **También el chequeo 1:** `entradas-alpoge/tamnd-54f24d40-files.sha256` lista rutas del árbol de Alpöge (`lean/src/…`) que no están en el repo, y suma 5 «falta» (FINDINGS F12). Ese chequeo ya fallaba en la rama por `experiments/TC013/tamnd/`.
- Los lanzadores de la Mac mini, que estaban fuera del repo, se copiaron después en `lanzadores-macmini/`.

Todo lo que sigue sale de **TC018-b**. Los pasos de Lean y FLINT de TC018 dieron lo mismo: el texto de `puentes.tsv`, `premisa.tsv`, `entradas.tsv`, `mutantes.tsv` y los cinco señuelos es idéntico al de TC018-b (comparado sin la columna de tiempos), y `premisa_flint.json` es igual salvo el campo `segundos`. Solo `build.tsv` difiere, en los tiempos que imprime `lake`.

## Declaraciones

- **Ensayos de humo antes de la corrida registrada.** Después de commitear el registro previo (y antes de commitear las pruebas), compilé en la Mac mini con `lake build` y `lake env lean` hasta que todo compiló, y corrí una vez cada `correr.sh` con la evidencia fuera del repo (`~/Projects/tc018-ensayo`). En esos ensayos ya vi que los mutantes salían como se predijo. Cambios hechos en los ensayos:
  - `QAGuard/Alpoge.lean`: el contador `desdeImports` necesitaba el tipo `Nat` (Lean lo infería como `MessageData`).
  - Los señuelos de C2 estaban dentro de `Puentes.lean` con `#guard_msgs`. **`#guard_msgs` no captura el error que lanza la guarda con `throwError`** (ni la adaptada ni la original): el archivo fallaba igual. Los pasé a archivos aparte en `lean-alpoge/senuelos/`, que **tienen que no compilar**, más un control (C2e) que sí tiene que compilar.
  - En `l5_unicidad`, el conjunto abierto `{z | 1 < z.re}` necesitó el tipo explícito.
  - Un `simp` con un argumento que sobraba (aviso del linter).
- **Mathlib `0df444a` no trae la función Z de Hardy.** No existen `Mathlib/NumberTheory/LSeries/HardyZ.lean`, `Complex.Gammaℝ_conj` ni `completedRiemannZeta_conj`, que TC001 usó con Mathlib v4.36.0. `riemannZeta_conj` sí está. Copié esas pruebas de Mathlib v4.36.0 a `lean-alpoge/TC018/HardyZ.lean` (Thomas Lince, licencia Apache 2.0; atribución en el archivo), dentro del espacio de nombres `TC018`. Compilaron sin cambios con `0df444a`. El registro previo ya preveía este caso («si `0df444a` no trae `hardyZ`… se declara»).
- **La guarda.** `QAGuard/Guard.lean` es copia sin cambios de `#guard_independent` (SHA-256 `b919eb40…5529`, commit `ac195f7` de `scientific-qa-evidence`). Como aquí no se importa `Main`, sus nombres no resuelven; `QAGuard/Alpoge.lean` agrega `#guard_alpoge`, que busca los cuatro nombres como último componente y exige que todo el cierre venga de módulos permitidos. Cada uno de los 17 teoremas auditados pasó `#guard_alpoge`; el cierre de cada uno tiene entre 52 536 y 56 784 constantes.
- **`sw_vers` salió vacío** dentro de la grabación (paso `entorno`). La versión del sistema la da `uname` (Darwin 25.2.0) y el recibo (`Darwin-25.2.0-arm64`).
- **M3d no se intentó en Lean más allá de leer la fuente.** Leí en Mathlib `0df444a` cómo se define el valor en s = 1 (`completedHurwitzZetaEven_eq` y `tendsto_hurwitzZeta_sub_one_div_nhds_one`, unos 10 minutos) y juzgué que la prueba en Lean pide calcular un límite y acotar γ, log π y log N: más que el límite de 90 minutos. No escribí ninguna prueba parcial de M3d.
- **Agregado sin predicción (no cambia veredictos).** `premisa_flint.py` evalúa también el valor basura de M3 por el límite que caracteriza Mathlib. Va en la sección «Observaciones no previstas».

## Controles

| | Qué | Predicción | Observado | Veredicto |
|---|---|---|---|---|
| C0 | `Statements.lean` original compila con v4.33.1 y `0df444a`; hashes iguales al manifiesto de tamnd | PASS | Los 5 archivos de `entradas-alpoge/` tienen el SHA-256 de tamnd `54f24d40`; `Statements.lean` y `lean-toolchain` son copias byte a byte; `lake build` terminó con 0 (`Statements` en 90 s) | PASS |
| C1 | `RiemannZetaZerosOnLine = RiemannHypothesis := rfl` | PASS | Compila; guarda OK; axiomas estándar | PASS |
| C2 | La guarda ve los señuelos | PASS | C2a (`critAll`), C2b (`Otro.allChi`) y C2c (constante de un módulo `Senuelo`) dan `error: guard: … depends on …` y código 1; la guarda original (C2d) también falla con `critAll`; el control C2e compila con código 0 | PASS |
| C3 | Versiones del manifiesto | PASS | Los 9 paquetes tienen la misma versión que en el manifiesto de Alpöge | PASS |
| K-EQ | `1 / 2` → `2⁻¹` | EQUIVALENT | `keq_equivalente` compila (`simp only [one_div]`) | EQUIVALENT |

## Mutantes

| Id | Cambio | Predicción | Observado | Veredicto |
|---|---|---|---|---|
| M1 | `s.re = 1 / 2` → `1 / 3` en `RiemannZetaZerosOnLine` | KILLED condicional | Lean: `m1_refutado_14_15 : hardyZ 14 * hardyZ 15 < 0 → ¬ M1`. FLINT, a 128 bits: Z(14) = −0,1056262677798826101389107557619479168617 (radio 2,6·10⁻³⁸), Z(15) = 0,7199423913421371335166101659470300511783 (radio 3,4·10⁻³⁷), producto = −0,0760448278139936165… ± 5,6·10⁻³⁸, entero bajo 0. Sin premisa, `m1_y_original_sin_ceros`: M1 y el original juntos dicen que ζ no tiene ceros no triviales | KILLED condicional, como se predijo |
| M2 | Quitar `(¬∃ n : ℕ, s = -2 * ((n : ℂ) + 1)) →` | KILLED | `m2_refutado` compila (ζ(−2) = 0 y Re(−2) ≠ ½) | KILLED, como se predijo |
| M3 | Quitar `(χ ≠ 1 ∨ s ≠ 1) →` en `DirichletLNonvanishingRightOfHalf` | EQUIVALENT matemáticamente; INDECIDIDO en Lean | M3a y M3b: `m3_iff : M3 ↔ (original ∧ ∀ N [NeZero N], LFunction (1 : DirichletCharacter ℂ N) 1 ≠ 0)`. M3c: `m3c_modulo_uno`, el caso N = 1 (ζ(1) ≠ 0). M3d (N ≥ 2): sin prueba en Lean | EQUIVALENT matemáticamente; INDECIDIDO en Lean, como se predijo |
| M4 | `0 < s.re` → `0 ≤ s.re` en `DirichletLZerosOnLine` | KILLED | `m4_refutado` compila: N = 2, χ = 1, s = 0. `LFunction_trivial_dos_cero` sale de `LFunctionTrivChar_eq_mul_riemannZeta`: el factor (1 − 2⁻⁰) es 0 | KILLED, como se predijo |
| M5 | `1 / 2 < s.re` → `1 / 2 ≤ s.re` en `DirichletLNonvanishingRightOfHalf` | KILLED condicional | `m5_refutado_14_15`: con N = 1, L = ζ (`LFunction_modOne_eq`) y el cero en la recta crítica contradice «≠ 0». Misma premisa FLINT que M1 | KILLED condicional, como se predijo |

**Axiomas.** Los 17 teoremas del archivo dan exactamente `[propext, Classical.choice, Quot.sound]` en el paso `puentes`, que compila `TC018/Puentes.lean` desde la fuente con `lake env lean`. Ninguno muestra `sorryAx` ni `Lean.ofReduceBool`. Los axiomas de las declaraciones de Mathlib vienen de la caché oficial (TC022).

**14 de 14 filas como se predijo** (`evidence/TC018-b/TC018.json`, `todo_como_se_predijo: true`). Sobrevivientes: ninguno. EQUIVALENT: K-EQ (control) y M3 (sin cerrar en Lean).

## Observaciones no previstas (se registran sin interpretar)

- **El valor basura de M3, por el límite (agregado, sin predicción).** Mathlib caracteriza `hurwitzZeta a 1` como lim_{s→1} [ζ_H(a, s) − 1/((s − 1)·Γℝ(s))], y `ZMod.LFunction` es N^(−s)·Σ_j Φ(j)·ζ_H(j/N, s). De ahí sale L(1_N, 1) = lim_{s→1} [∏_{p|N}(1 − p^(−s))·ζ(s) − N^(−s)·φ(N)/((s − 1)·Γℝ(s))]. Ese paso es mi lectura de la fuente, no un teorema de Lean. FLINT lo evaluó en s = 1 + 10⁻⁴⁰ (640 bits) para N = 1 a 30 y lo comparó con la fórmula del registro, (φ(N)/N)·[(γ − log 4π)/2 + log N + Σ_{p|N} log p/(p − 1)]. La diferencia máxima es 1,05·10⁻⁴⁰, del orden del ε usado, y ninguna bola contiene el 0. N = 1 da −0,976904291033878966… (= ζ(1) de Mathlib); el menor valor para N ≥ 2 es el de N = 2, 0,204695035043005826… Esto respalda «EQUIVALENT matemáticamente», pero no lo demuestra para todo N.
- **La cláusula `0 < s.re` de Alpöge sí trabaja.** `DirichletLZerosOnLine` cuantifica sobre **todos** los caracteres, también los no primitivos, y estos tienen ceros en Re s = 0 por sus factores de Euler (para el trivial módulo 2, en s = 0 y en s = 2πik/log 2). Sin la cláusula, el enunciado es falso.
- **`(χ ≠ 1 ∨ s ≠ 1)` en cambio sobra**, por el mismo motivo que `s ≠ 1` sobra en `RiemannHypothesis` (E3 de TC001): excluye un punto donde el valor basura no es 0. Para N = 1 está demostrado en Lean; para N ≥ 2, solo con números.
- **`#guard_msgs` no captura un `throwError` de un comando de elaboración** en Lean 4.33.1. Por eso los señuelos van en archivos que tienen que no compilar.
- **La Z de Hardy portada de v4.36.0 compiló sin cambios con `0df444a`.** `riemannZeta_conj` ya estaba en `0df444a`, y eso bastó.

## Qué dice y qué NO dice

- **Dice:** con Mathlib `0df444a`, el toolchain de Alpöge y solo los axiomas estándar, cambiar ½ por ⅓, quitar «no trivial», poner `0 ≤ s.re` en los ceros de Dirichlet o `½ ≤ s.re` en la no anulación da enunciados que Lean refuta (dos de ellos dado el signo de Z que certifica FLINT). Quitar `(χ ≠ 1 ∨ s ≠ 1)` da un enunciado equivalente si y solo si el valor basura `LFunction 1 1` no es 0 para ningún N. Eso está demostrado para N = 1 y respaldado con números para N ≤ 30. Ningún teorema puente depende de `rhOfAll`, `allChi`, `claimAll` ni `critAll`, ni de algo fuera de Mathlib y de este proyecto.
- **No dice:**
  - Nada sobre si la prueba de Alpöge es correcta ni sobre la verdad de RH o de GRH. Se mide el **enunciado**, no la prueba.
  - Que `Main` rechace los mutantes: `Main` no se compiló.
  - Rechazar no es refutar: aquí solo cuenta una refutación demostrada, y ningún veredicto sale de que algo «no compile».
  - El signo de Z(14) y Z(15) lo decide FLINT, no el núcleo de Lean. Que `acb.zeta` y `acb.gamma` calculen lo mismo que `riemannZeta` y `Complex.Gamma` es un hecho de FLINT que aquí no se revisa.
  - No cubre `PrimitiveDirichletLZerosOnLine` con `0 ≤ s.re`.
  - Lo corrió una IA: no es una reproducción independiente.

## Videos

Grabados con asciinema en la Mac mini y convertidos en la MacBook con `tools/video_cast.py` (agg 1.9.0 y ffmpeg): velocidad 1×, pausas recortadas a 1,5 s (las esperas del build se ven cortas) y último cuadro fijo 8 s. **No muestran el tiempo real**; la duración real está en cada `.video.json`.

- `evidence/TC018/video/TC018-b.gif` y `.mp4`: la corrida buena (478,7 s reales, 27,1 s de video).
- `evidence/TC018/video/TC018.gif` y `.mp4`: la corrida que se cayó en el resumen (482,9 s reales).

## Nota del 2026-11-25 (noche): M3d cerrado en Lean (TC018-m3)

Lo de arriba no cambia: es lo que dio TC018-b con su registro previo. Después, con un registro previo propio ([prereg/TC018-m3-caso-N-mayor-que-1.md](../../prereg/TC018-m3-caso-N-mayor-que-1.md), commit `92bd255`) y otra corrida registrada en la Mac mini (`evidence/TC018-m3/TC018-m3.run.json`, código 0), Lean demostró con Mathlib `0df444a` y solo `[propext, Classical.choice, Quot.sound]`:

- `TC018.M3N.m3d_valor_basura_ne_cero : ∀ (N : ℕ) [NeZero N], DirichletCharacter.LFunction (1 : DirichletCharacter ℂ N) 1 ≠ 0`
- `TC018.M3N.m3_equivalente : TC018.M3.DirichletLNonvanishingRightOfHalf ↔ DirichletLNonvanishingRightOfHalf`

**M3 pasa de «EQUIVALENT matemáticamente; INDECIDIDO en Lean» a EQUIVALENT demostrado.** Lean también calcula el valor basura para todo N: es la fórmula de la observación de arriba, (φ(N)/N)·[(γ − log 4π)/2 + log N + Σ_{p|N} log p/(p − 1)], escrita con ∏(1 − 1/p) en lugar de φ(N)/N. Así deja de ser solo «mi lectura de la fuente». La estimación de que M3d pedía más de 90 minutos estaba mal: la prueba se escribió en unos 20. Detalle, prueba e ideas en [experiments/TC018-m3/RESULTADOS.md](../TC018-m3/RESULTADOS.md); la prueba está en `lean-alpoge/TC018/M3N.lean`.
