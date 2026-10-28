# Fase 0 · Inventario

Fecha de consulta de todas las fuentes: **28-oct-2026**, salvo que se diga otra cosa. Cada dato lleva su URL. Lo que no se pudo confirmar se marca **sin confirmar**. Los hashes son SHA-256 de lo que se descargó ese día con `curl` (copias de trabajo en el scratchpad de la sesión, no en el repo).

Uso de IA: esta búsqueda, las descargas y la redacción las hizo Claude (Anthropic) a pedido de Cristian Guerra. Los hallazgos se deben revisar a mano antes de usarlos en `prereg/`.

---

## 1. Texto oficial del Instituto Clay

| Qué | Dato | Fuente |
|---|---|---|
| Descripción oficial | E. Bombieri, *Problems of the Millennium: the Riemann Hypothesis*, PDF de 10 páginas, versión PDF 1.3 | https://www.claymath.org/wp-content/uploads/2022/05/riemann.pdf |
| SHA-256 | `1454b2909f99271726ffb68b056aef45b7d3e6893a66282cad596339d69bafa9` (159 267 bytes) | descarga con curl, 28-oct-2026 |
| Cabeceras HTTP | `Last-Modified: Thu, 18 May 2023 09:38:40 GMT`, `ETag: "26e23-5fbf491c8c800"` | `curl -I` a la misma URL |
| URL antigua | `https://www.claymath.org/sites/default/files/official_problem_description.pdf` → **404** | citada en artículos de 2019; ya no resuelve |
| Página web del problema | https://www.claymath.org/millennium/riemann-hypothesis/ (enlaza el PDF de arriba) | — |

### Enunciado literal (p. 1 del PDF)

1. ζ(s) := Σ_{n≥1} n^{-s} en el semiplano Re(s) > 1, y en todo ℂ por continuación analítica; meromorfa con un solo polo simple en s = 1, de residuo 1; cumple la ecuación funcional π^{-s/2} Γ(s/2) ζ(s) = π^{-(1-s)/2} Γ((1-s)/2) ζ(1-s).
2. ξ(t) = ½ s(s−1) π^{-s/2} Γ(s/2) ζ(s) con s = ½ + it; función entera y par de t.
3. «La afirmación de que todos los ceros de la función ξ(t) son reales es la hipótesis de Riemann.»
4. Ceros triviales: −2, −4, … . «Los otros ceros son los números complejos ½ + iα donde α es un cero de ξ(t).»
5. **«Riemann hypothesis. The nontrivial zeros of ζ(s) have real part equal to ½.»**

O sea, el texto de Clay da **dos** formulaciones (ξ(t) con ceros reales, y ζ con ceros no triviales en Re = ½). El puente de la Fase 1 tiene que cubrir las dos.

### Discrepancias halladas en las fuentes de Clay (hallazgos de QA, no errores de la matemática)

| # | Hallazgo | Detalle |
|---|---|---|
| C1 | La página web y el PDF dan cifras distintas de ceros verificados | Web: «checked for the first 10,000,000,000,000 solutions» (10^13). PDF: «the first 1.5 billion zeros» (van de Lune, te Riele y Winter, 1986) y Odlyzko en intervalos. Ninguna coincide con el récord riguroso actual (12 363 153 437 138, ver §3). El 10^13 corresponde al cálculo de Gourdon (2004), que Platt y Trudgian describen como no publicado con revisión por pares. |
| C2 | Errata de notación en el PDF, p. 1 | «ξ(t) … whose zeros have imaginary part between −i/2 and i/2»: debería ser entre −½ y ½. Hay que anotarlo en la hoja de transcripción para no copiarlo a Lean. |
| C3 | Fórmula de N(T) en p. 5 | El rectángulo de vértices −1 ± iT, 2 ± iT cuenta los ceros con −T < Im < T (el doble del N(T) habitual), y el signo delante de ζ'/ζ salió confuso en la extracción de texto. **Sin confirmar**: hay que revisarlo a ojo en el PDF antes de citarlo. |

---

## 2. Formalización en Lean

### 2.1 `RiemannHypothesis` en Mathlib

| Qué | Dato |
|---|---|
| Archivo | `Mathlib/NumberTheory/LSeries/RiemannZeta.lean`, línea 185 |
| Commit de `master` consultado | `8f1ecf03232700ee58912cf59daa2737c06e8134` (2026-10-28 21:44 UTC) |
| Último commit que tocó el archivo | `9194f400a4ef67d0c14c98e0cf300cc9f289048e` (2026-10-05, «chore: group public and private imports (#44512)») |
| SHA del blob en git | `e95eeb3463f021e719c6318dc346dca28d9522b9`; SHA-256 del archivo crudo `b20642cb97508fc0be50896e2922bf1b780c74c966525cc1b079d1a1dc030fef` |
| Etiqueta más reciente de Mathlib | `v4.36.0-rc2` |
| Fuente | https://github.com/leanprover-community/mathlib4/blob/8f1ecf03232700ee58912cf59daa2737c06e8134/Mathlib/NumberTheory/LSeries/RiemannZeta.lean |

Enunciado exacto:

```lean
/-- A formal statement of the **Riemann hypothesis** – constructing a term of this type is worth a
million dollars. -/
@[wikidata Q205966]
def RiemannHypothesis : Prop :=
  ∀ (s : ℂ) (_ : riemannZeta s = 0) (_ : ¬∃ n : ℕ, s = -2 * (n + 1)) (_ : s ≠ 1), s.re = 1 / 2
```

La cláusula `s ≠ 1` existe por el «valor basura»: en Mathlib `riemannZeta 1` tiene un valor definido, ½(γ − log 4π). Loeffler y Stoll cuentan que su primer enunciado no tenía esa cláusula, y que si el valor basura hubiera sido 0 el enunciado habría sido trivialmente falso ([arXiv:2503.00959](https://arxiv.org/abs/2503.00959), §«junk values»). Es justo el tipo de fallo que este proyecto quiere atrapar.

### 2.2 Piezas de ζ que ya están en Mathlib (commit `8f1ecf0`)

| Pieza | Declaración en Mathlib | Archivo |
|---|---|---|
| Definición de ζ | `riemannZeta := hurwitzZetaEven 0` | `LSeries/RiemannZeta.lean` |
| Serie de Dirichlet para Re s > 1 | `zeta_eq_tsum_one_div_nat_cpow`, `zeta_eq_tsum_one_div_nat_add_one_cpow` | ídem |
| Continuación analítica (holomorfa fuera de 1) | `differentiableAt_riemannZeta (hs' : s ≠ 1)`, `analyticOn_riemannZeta` | ídem |
| Polo simple de residuo 1 | `riemannZeta_residue_one` | ídem |
| Ecuación funcional | `riemannZeta_one_sub`, `completedRiemannZeta_one_sub` | ídem |
| Λ completada (y Λ₀ entera) | `completedRiemannZeta`, `completedRiemannZeta₀` (Λ₀(s) = Λ(s) + 1/s − 1/(s−1)) | ídem |
| Ceros triviales | `riemannZeta_neg_two_mul_nat_add_one : riemannZeta (-2 * (n + 1)) = 0` | ídem |
| ζ(0) = −½ | `riemannZeta_zero` | ídem |
| Valor basura en 1 no es cero | `riemannZeta_one_ne_zero` | `LSeries/Nonvanishing.lean` |
| Sin ceros en Re s ≥ 1 | `riemannZeta_ne_zero_of_one_le_re` | `LSeries/Nonvanishing.lean` |
| Producto de Euler | `riemannZeta_eulerProduct` (según el artículo de Loeffler–Stoll) | **sin confirmar** el archivo |
| Ceros discretos, finitos en compactos | `riemannZetaZeros`, `isDiscrete_riemannZetaZeros`, `IsCompact.inter_riemannZetaZeros_finite` (H. Zheng, 2026) | `LSeries/ZetaZeros.lean` |
| Función Z de Hardy | `hardyZ`, `hardyZ_eq_zero_iff : hardyZ t = 0 ↔ riemannZeta (1/2 + t*I) = 0`, `continuous_hardyZ` (T. Lince; PR #42963, 2026-10-10) | `LSeries/HardyZ.lean` |

Lo que **no** encontré en Mathlib: la función ξ de Bombieri, la función θ de Riemann–Siegel (está como TODO en `HardyZ.lean`), puntos de Gram, N(T) / fórmula de Riemann–von Mangoldt, y la existencia de algún cero no trivial (teorema de Hardy). Según el repo KXKXKXK (§2.4), Mathlib tampoco tenía «todo cero con Re s ≤ 0 es trivial» ni que B₂ₖ ≠ 0 (**sin confirmar** en Mathlib mismo).

Trampa de valores basura que importa para la Fase 1: en Mathlib `Complex.Gamma_zero : Gamma 0 = 0` y `Gamma_neg_nat_eq_zero : Gamma (-n) = 0` (`Mathlib/Analysis/SpecialFunctions/Gamma/Basic.lean`, líneas 340 y 344). Si se transcribe la fórmula de ξ(t) de Bombieri tal cual con `Complex.Gamma`, sale ξ = 0 en s = 0 y en s = −2, −4, …, es decir ceros no reales de ξ(t) en t = ±i/2, ±5i/2, … . **Esa transcripción literal hace falso el enunciado.** La forma segura es ξ(s) = ½ (s(s−1)Λ₀(s) + 1), que sale de la definición de Λ₀ de arriba (derivación propia, hay que verificarla en Lean).

### 2.3 google-deepmind/formal-conjectures

| Qué | Dato |
|---|---|
| Archivo | `FormalConjectures/Millennium/RiemannHypothesis.lean` |
| Commit de `main` consultado | `5a2fb85045c86e4a184b15ce7531ba199a3c4580` (2026-10-28) |
| Último cambio del archivo | `6fbb54f24c` (2026-09-18, «chore: modulize FormalConjectures/ (#4688)») |
| Enunciado | `theorem riemannHypothesis : RiemannHypothesis := by sorry`: usa **la misma** definición de Mathlib, no una propia |
| Afirmación documental | El docstring dice «This is the official Millennium Prize Problem as posed by the Clay Mathematics Institute» y enlaza el mismo PDF; **no hay prueba** de esa correspondencia |
| Otros | GRH para caracteres primitivos con test `implies_riemannHypothesis` (GRH para χ = 1 ↔ RH, demostrado con `aesop` y `riemannZeta_one_ne_zero`); `Paper/RiemannHypothesisEquivalents.lean` (Robin, Lagarias, Li, Beurling–Nyman como `sorry`); `Paper/RiemannZetaZeros.lean` (definiciones de N, N_d, N_s) |
| Fuente | https://github.com/google-deepmind/formal-conjectures/blob/5a2fb85045c86e4a184b15ce7531ba199a3c4580/FormalConjectures/Millennium/RiemannHypothesis.lean |

### 2.4 ¿Ya alguien probó en Lean la equivalencia Clay ↔ Mathlib?

| Repo | Qué prueba | Estado | Fuente |
|---|---|---|---|
| KXKXKXK/riemann-hypothesis-lean | `item1 : RiemannHypothesis ↔ RiemannHypothesisStrip`, con `RiemannHypothesisStrip := ∀ s, 0 < s.re → s.re < 1 → riemannZeta s = 0 → s.re = 1/2`; incondicional; incluye `TrivialZerosOnLeft` (todo cero con Re ≤ 0 es −2(n+1)) vía B₂ₖ ≠ 0. Lean v4.35.0, Mathlib `56a0058…`; dice 0 `sorry`, 0 axiomas propios | creado 2026-10-21, 0 estrellas, un autor, **sin revisión independiente** | https://github.com/KXKXKXK/riemann-hypothesis-lean (commit `55b59df`) |
| LeanPool/lean-pool | `rh_equiv_mathlib : RiemannHypothesis ↔ (∀ s, ζ s = 0 → 0 < re ∧ re < 1 → re = 1/2)` dentro del proyecto LiCriterion | 142 estrellas; no revisé si depende de hipótesis | https://github.com/LeanPool/lean-pool/blob/HEAD/LeanPool/LiCriterion/Lc/LiCriterion/RHBridge.lean |
| AxiomMath/RiemannJensen | Define `riemannXi` y una RH «forma ξ» propia (`∀ s, riemannXi s = 0 → s.re = 1/2`); **no** encontré la equivalencia con la RH de Mathlib | creado 2026-10-23 | https://github.com/AxiomMath/RiemannJensen |
| anthropics/formal-math `zeta23` | No es RH: proporción de ceros simples en la recta (Alpöge–Furman, arXiv:2608.13637). Su `Challenge.lean` define ceros no triviales como los de la franja abierta y dice explícitamente que la equivalencia con «no trivial» clásico «no hace falta» y no la prueba | 2026-08/10; usa `leanprover/comparator` | https://github.com/anthropics/formal-math/tree/main/zeta23 |

**Conclusión:** la equivalencia **Mathlib ↔ forma de franja** ya existe (dos veces, sin revisión externa). **No encontré** (búsqueda en código de GitHub y en la web, 28-oct-2026; **sin confirmar** que no exista) ninguna prueba en Lean de:
- (a) que el ζ de Clay (serie en Re > 1 + continuación analítica única) es el `riemannZeta` de Mathlib;
- (b) la forma ξ(t) de Bombieri («todos los ceros de ξ(t) son reales») ↔ `RiemannHypothesis`;
- (c) un enunciado «Clay literal» cláusula por cláusula con controles mutados.

El riesgo de repetir trabajo es **alto** para la forma de franja, **bajo** para (a), (b) y (c).

Herramienta lista para la guarda de dependencias: [leanprover/comparator](https://github.com/leanprover/comparator) (commit `865edc1`, 2026-10-14) compara que el enunciado sea idéntico y que solo use `propext`, `Classical.choice`, `Quot.sound`. Es lo que usa el registro Palomar.

---

## 3. Verificación numérica de ceros

### 3.1 Récord publicado

| Qué | Dato | Fuente |
|---|---|---|
| Récord riguroso | **H = 3 000 175 332 800**; los primeros **12 363 153 437 138** ceros no triviales tienen Re = ½ | D. Platt y T. Trudgian, *The Riemann hypothesis is true up to 3·10^12*, arXiv:2004.09765 (v1, 21-abr-2020), Bull. LMS 2021, DOI [10.1112/blms.12460](https://doi.org/10.1112/blms.12460). PDF SHA-256 `3362f66af9fa9373977eee70e2282ec33989d5d8b97e0852df9e32cc25b52885` |
| Método | Valores de Λ en la recta crítica con FFT (algoritmo de Platt, Math. Comp. 86 (2017) 2449–2467), cambios de signo + variante del método de Turing (Trudgian); aritmética de bolas con **Arb** (antes MPFI) | ídem, §2 |
| Costo | ~7,5 millones de horas-núcleo en Xeon a 3,6 GHz (Bluecrystal, Raijin, Gadi) | ídem |
| Código | **Público**: https://github.com/djplatt/arb_zeta (MIT, commit `d918aa0`, último push 2020-12-27). `arb_zeta.c`, `turing.c` (491 líneas), `parameters.h` con `T0_MIN = 1e10`, `T0_MAX = 3.01e12`. Uso: `arb_zeta <prec bits> <t0> <#iteraciones> <paso>`. El Makefile enlaza `-larb -lflint` (Arb ya está fusionado en FLINT 3; puede necesitar ajuste, **sin confirmar**) | GitHub |
| Cálculos anteriores no revisados por pares | Gourdon (2004, ~10^13 ceros, H ≈ 2,44·10^12), Wedeniwski (ZetaGrid), Franke et al. (H = 10^11). Platt–Trudgian dicen que no está claro cómo se controló el redondeo, citando a Tao y a Helfgott | arXiv:2004.09765, §1 |
| ¿Algo más nuevo? | **No encontré** un récord de altura posterior a Platt–Trudgian (búsquedas del 28-oct-2026). Quanta (19-oct-2026) sigue citando «12 trillion» con el DOI de Platt–Trudgian | https://www.quantamagazine.org/ai-proved-the-quasi-riemann-hypothesis-what-happens-now-20261019/ |

### 3.2 Tablas públicas de ceros

| Tabla | Contenido | Precisión declarada | Formato | Fuente |
|---|---|---|---|---|
| Odlyzko `zeros1` | primeros 100 000 ceros | ±3·10^-9 | texto, un γ por línea; `zeros1.gz` = 733 392 bytes, SHA-256 `0d17d50f8b2a8bd128219ea03c8bce55d7d947ec8f27d7f56f30973c2e91bad0`; 100 000 líneas, la primera `14.134725142`, la última `74920.827498994` | https://www-users.cse.umn.edu/~odlyzko/zeta_tables/index.html |
| Odlyzko `zeros2` | primeros 100 | >1000 decimales | texto | ídem |
| Odlyzko `zeros3/4/5` | ceros 10^12+1…+10^4, 10^21+1…, 10^22+1… | no declarada | texto | ídem |
| Odlyzko `zeros6` | primeros 2 001 052 | ±4·10^-9 | texto, 35 MB (14 MB gz) | ídem |
| LMFDB (Platt) | primeros **103 800 788 359** ceros | ±2^-102 en la parte imaginaria; completitud comprobada con «una versión rigurosa del método de Turing» (página de fuente). La página principal dice ±2,5·10^-31 | consulta web de 100 en 100, texto descargable; datos crudos binarios en https://beta.lmfdb.org/data/riemann-zeta-zeros/ con lector `platt_zeros.py` (sqlite + struct; el lector avisa de «basura al final» en al menos un archivo) | https://www.lmfdb.org/zeros/zeta/ , https://github.com/LMFDB/lmfdb/blob/master/lmfdb/zeros/zeta/platt_zeros.py |

Nota: el directorio de descarga masiva de LMFDB tiene una verificación anti-bots con JavaScript. No la salté: hay que bajarlo a mano desde un navegador o pedirlo a LMFDB.

---

## 4. Herramientas con garantías

| Herramienta | Versión actual | Funciones | ¿Intervalos rigurosos? | Fuente |
|---|---|---|---|---|
| FLINT (incluye Arb) | **3.6.0** (29-jun-2026); Homebrew `flint 3.6.0` | `acb_dirichlet_zeta_zeros(res, n, len, prec)`, `acb_dirichlet_hardy_z_zeros`, `acb_dirichlet_zeta_nzeros` (N(t) exacto si t es exacto), `acb_dirichlet_zeta_nzeros_gram`, `acb_dirichlet_gram_point`, `acb_dirichlet_turing_method_bound`, `acb_dirichlet_backlund_s`, `acb_dirichlet_platt_zeta_zeros` (solo 10^4 ≤ n < 10^37) | **Sí**: «All results are rigorous enclosures»; los ceros «se aíslan rigurosamente». Supone ceros simples en la recta, «verificado para cada n que manejan». Ojo: la página de docs 3.7.0-dev dice que «partes de este texto fueron generadas por un LLM» | https://flintlib.org/doc/acb_dirichlet/index.html , https://github.com/flintlib/flint/releases |
| python-flint | 0.9.0 (3-jul-2026) | enlaces de Python a FLINT | depende de qué funciones de `acb_dirichlet` exponga: **sin confirmar** que exponga `zeta_zeros` | https://pypi.org/project/python-flint/ |
| mpmath | **1.4.1** (15-mar-2026); la doc en línea sigue en 1.3.0 | `zetazero(n)`, `nzeros(t)`, `siegelz`, `grampoint` | **No**: la doc dice que «devuelve una aproximación»; usa bloques de Gram/Rosser (`info=True`) pero no da cotas | https://mpmath.org/doc/current/functions/zeta.html , https://pypi.org/project/mpmath/ |
| PARI/GP | **2.19.0**; Homebrew `pari 2.19.0` | `lfunzeros(L, T)` o `lfunzeros(L, [m, M])`, `lfunhardy`, `lfunorderzero` | **No** (punto flotante con muestreo); **sin confirmar** en la doc oficial, que no pude abrir (404 en la ruta HTML) | https://pari.math.u-bordeaux.fr/pub/pari/manuals/2.17.1/refcard-lfun.pdf |
| Lean 4 + Mathlib | Mathlib `v4.36.0-rc2` / master `8f1ecf0` | §2.2 | prueba formal, sin numérica certificada de ζ | §2 |
| Código de Platt | `arb_zeta` (2020) | verificador completo de RH para t0 ∈ [10^10, 3,01·10^12] | Sí (Arb) | §3.1 |

Nada de esto está instalado hoy en el Mac (`mpmath`, `flint` y `gp` no están).

---

## 5. Afirmaciones recientes (2025–2026) y auditorías previas

| Fecha | Qué | Estado | Fuente |
|---|---|---|---|
| ago–oct 2026 | ≥ 2/3 (luego 67,25 %) de los ceros son simples y están en la recta crítica; prueba asistida por Claude, verificada por Alpöge–Furman; formalizada en Lean | resultado aceptado; **no es RH** (Tao: ni el 100 % daría RH) | arXiv:2608.13637; https://terrytao.wordpress.com/2026/10/22/simple-and-critical-zeros-of-the-riemann-zeta-function/ ; https://github.com/anthropics/formal-math |
| sep–oct 2026 | «Hipótesis cuasi-Riemann» de OpenAI: todos los ceros no triviales con 1/12 ≤ Re ≤ 11/12 (versión anterior 1/8–7/8, esa sí verificada en Lean) | los expertos la consideran correcta; **no es RH** | Quanta, 19-oct-2026 (URL en §3.1); https://github.com/openai/math |
| jul 2026 | «A proof of Riemann's hypothesis via Hadamard–Weierstrass factorization» (A. C. Micheas) | **retirado** en v2: «Mistakes in main approach. Withdrawn.» | https://arxiv.org/abs/2607.04338 |
| 2025–2026 | «Pruebas» de RH en Lean: lihaiquan1981, ResearchGate «A Machine-Checked Proof of the Riemann Hypothesis in Lean 4», motanova84/Riemann-adelic, tonynewton79-web | sin revisión; el README de lihaiquan1981 pasa hipótesis abiertas como **parámetros** del teorema (0 `sorry` pero condicional) | https://github.com/lihaiquan1981/The-Successful-Mathematical-Derivation-of-the-Riemann-Hypothesis-LEAN |
| 2025 | Preprints en Zenodo/Figshare que dicen probar RH o «verificar» 180 o 10 000 ceros | sin valor como récord ni como prueba | https://zenodo.org/records/15334802 , https://zenodo.org/records/17993640 , https://figshare.com/articles/preprint/_b_Resolution_of_the_Riemann_Hypothesis_Analytical_b_b_and_Numerical_Studies_b_/28120496 |
| 2026-09/10 | **Auditoría previa tipo QA**: docxology/millennium_audit, auditoría forense del paquete MillenniumLean (AIX Global) que dice resolver los seis problemas del Milenio. Veredicto: compila limpio, 0 `sorry`, pero los tipos de los teoremas son implicaciones con la RH como premisa; 22 hallazgos, 15 tests, Zenodo DOI 10.5281/zenodo.22243473 | precedente directo del método (Lean); no toca la numérica | https://github.com/docxology/millennium_audit |
| 2026-08/10 | `zeta23/AUDIT.md`: registro de reproducción (toolchain fijado, `#print axioms` literal, conteo de `sorry`) | precedente de reproducibilidad en Lean | https://github.com/anthropics/formal-math/blob/main/zeta23/AUDIT.md |
| 2017–2020 | Platt–Trudgian advierten que Gourdon, Wedeniwski y Franke no documentan su control de errores | crítica de rigor, no un cero perdido | arXiv:2004.09765 |

**Errores encontrados en verificaciones numéricas:** no encontré ningún informe de un cero perdido ni una errata en Gourdon, Platt o LMFDB (**sin confirmar**; la búsqueda no fue exhaustiva). El único «error» documentado es el del enunciado de Mathlib en 2024 (valor basura en s = 1), que se detectó y se arregló antes de fusionarlo. **No encontré ninguna prueba de mutación** sobre un verificador de ceros de ζ.

---

## 6. Factibilidad para Cristian (QA, sin formación de matemático)

Máquinas: Mac M-series; WAR (RTX 5070 12 GB, 62 GB de RAM, Linux/WSL, Lean+Mathlib ya compilado). La GPU no sirve aquí: Arb/FLINT y Lean corren en CPU. Las horas son estimaciones propias, **no medidas**.

| Fase | Qué se puede hacer de verdad | Costo de cómputo / disco | Dificultad | Riesgo de repetir trabajo | Primera prueba corta (< 1 h) |
|---|---|---|---|---|---|
| **0 Inventario** | Hecha (este documento). Falta fijar el PDF de Clay en `evidence/` con su hash | nulo | baja | — | — |
| **1 Puente** | (i) Forma ζ de Clay ↔ Mathlib: la cláusula `s ≠ 1` sobra por `riemannZeta_one_ne_zero` (unas líneas). (ii) Identificar el ζ de Clay con `riemannZeta` (serie + unicidad de la continuación con el teorema de identidad; Mathlib ya tiene `zeta_eq_tsum_one_div_nat_cpow` y `analyticOn_riemannZeta`). (iii) Forma ξ(t) ↔ RH, evitando la trampa de Γ(0) = 0. Controles: quitar «no trivial» da un enunciado **demostrablemente falso** (ζ(−2) = 0); cambiar ½ por ⅓ **no se puede refutar en Lean** sin un cero no trivial certificado (Mathlib no tiene el teorema de Hardy), así que ese control se registra como «no decidible hoy» en vez de inventarle un resultado | WAR: minutos por compilación con caché; Mathlib + caché ~5–10 GB (**sin medir**) | (i) baja, horas; (ii) media, 1–3 días con IA; (iii) media-alta, días a semanas | alto para la forma de franja (KXKXKXK, LeanPool); bajo para (ii), (iii) y para los controles | Ver prueba B abajo |
| **2 Recalcular ceros** | Comparar Odlyzko `zeros1`/`zeros6` y LMFDB contra FLINT (bolas rigurosas) y mpmath (aproximado); N(T) exacto con `acb_dirichlet_zeta_nzeros` contra el conteo de las tablas. Repetir una ventana de `arb_zeta` de Platt cerca de t ≈ 10^10–3·10^11 (por ejemplo, alrededor de los ceros 10^12+1… de `zeros3`) como prueba diferencial contra su propio código | 10^5 ceros: minutos (Mac). 2·10^6 ceros: horas. `arb_zeta`: con 7,5 M h-núcleo / 3·10^12 ≈ 2,5·10^-6 h-núcleo por unidad de t, una ventana de ancho 10^6 ≈ 2–3 h-núcleo (**orden de magnitud, sin medir**). Disco: < 1 GB, salvo los binarios completos de LMFDB (**sin confirmar** su tamaño) | baja-media (FLINT en C o python-flint); media para compilar `arb_zeta` con FLINT 3 | bajo: recalcular lo ya verificado no aporta matemática nueva, pero el valor del proyecto es la reproducción independiente, y no encontré ninguna publicada | Ver prueba A abajo |
| **3 Mutar al verificador** | Mutaciones en `turing.c`/`arb_zeta.c` de Platt (signo de Z, saltar un punto de Gram, bajar `prec`, cerrar mal un intervalo, tocar la cota de Turing) y en nuestro propio arnés sobre FLINT; predicción registrada por mutante; KILLED/SURVIVED. También mutar el arnés de comparación (tolerancia, desfase de índice) | cada corrida de mutante igual a una ventana de la Fase 2; con 10–20 mutantes y ventanas chicas, < 1 día de CPU en WAR | media: hay que leer 1 100 líneas de C, aunque la mutación en sí es mecánica | **bajo**: no encontré mutación de verificadores de ζ publicada | Compilar `arb_zeta` tal cual en WAR y correr una ventana mínima en t0 = 10^10 |
| **4 Informe** | `CLAIMS.md` con cada afirmación, su evidencia y sus límites; incluye los hallazgos C1–C3 y la trampa de Γ | nulo | baja | bajo | — |

### Primera prueba propuesta (< 1 hora)

**Prueba A — numérica, en el Mac.** Recomendada para arrancar porque no depende de Lean.
1. Registrar en `prereg/` *antes* de correr: «Los 100 000 valores de Odlyzko `zeros1` (SHA-256 `0d17d50f…bad0`) están todos a ≤ 3·10^-9 del punto medio de la bola que da FLINT 3.6.0 `acb_dirichlet_zeta_zeros` (n = 1…100 000, prec = 64 bits), y `acb_dirichlet_zeta_nzeros` en t = 74 921 da exactamente 100 000.» (t = 74 921 queda entre el cero 100 000, `74920.827498994`, y el 100 001, `74921.929793960`, según `zeros6.gz`, SHA-256 `6acacb4707c429bf368f32823a8eef0e0737b6318d3e144c78975a4986d155da`, 2 001 052 líneas.) Fijar también qué hacer si falla: publicarlo tal cual, sin tocar la tolerancia.
2. `brew install flint`, un programa C de unas 40 líneas (o python-flint si expone la función), y comparar.
3. Control negativo: sembrar una tabla con un valor movido 10^-8 y otra sin una línea; ambas tienen que fallar.

**Prueba B — Lean, en WAR** (si se prefiere empezar por la Fase 1). `bridges/ClayLiteral.lean` con la frase 5 de Bombieri, `∀ s, riemannZeta s = 0 → (¬∃ n : ℕ, s = -2 * (n + 1)) → s.re = 1/2`, más la prueba de `↔ RiemannHypothesis` usando `riemannZeta_one_ne_zero`, más el mutante «sin la cláusula de no trivial» demostrado falso con `riemannZeta_neg_two_mul_nat_add_one 0`, más `#print axioms`. Es la pieza más chica del puente y la menos novedosa, pero deja montada la guarda de dependencias.

---

## 7. Fuentes (todas consultadas el 28-oct-2026)

- Clay, PDF de Bombieri: https://www.claymath.org/wp-content/uploads/2022/05/riemann.pdf
- Clay, página del problema: https://www.claymath.org/millennium/riemann-hypothesis/
- Mathlib `RiemannZeta.lean` @ `8f1ecf0`: https://github.com/leanprover-community/mathlib4/blob/8f1ecf03232700ee58912cf59daa2737c06e8134/Mathlib/NumberTheory/LSeries/RiemannZeta.lean
- Mathlib `HardyZ.lean` y `ZetaZeros.lean` (mismo commit, carpeta `Mathlib/NumberTheory/LSeries/`)
- Mathlib `Gamma/Basic.lean` (mismo commit): https://github.com/leanprover-community/mathlib4/blob/8f1ecf03232700ee58912cf59daa2737c06e8134/Mathlib/Analysis/SpecialFunctions/Gamma/Basic.lean
- Loeffler y Stoll, *Formalizing zeta and L-functions in Lean*: https://arxiv.org/abs/2503.00959
- formal-conjectures @ `5a2fb85`: https://github.com/google-deepmind/formal-conjectures/tree/5a2fb85045c86e4a184b15ce7531ba199a3c4580/FormalConjectures
- KXKXKXK/riemann-hypothesis-lean @ `55b59df`: https://github.com/KXKXKXK/riemann-hypothesis-lean
- LeanPool RHBridge: https://github.com/LeanPool/lean-pool/blob/HEAD/LeanPool/LiCriterion/Lc/LiCriterion/RHBridge.lean
- AxiomMath/RiemannJensen: https://github.com/AxiomMath/RiemannJensen
- anthropics/formal-math (zeta23) @ `16a5ce4`: https://github.com/anthropics/formal-math
- leanprover/comparator: https://github.com/leanprover/comparator
- Platt y Trudgian: https://arxiv.org/abs/2004.09765 · DOI https://doi.org/10.1112/blms.12460
- Código de Platt: https://github.com/djplatt/arb_zeta
- Tablas de Odlyzko: https://www-users.cse.umn.edu/~odlyzko/zeta_tables/index.html
- LMFDB, ceros de ζ: https://www.lmfdb.org/zeros/zeta/ y la página «Source» enlazada desde ahí
- FLINT, documentación de acb_dirichlet: https://flintlib.org/doc/acb_dirichlet/index.html · versiones: https://github.com/flintlib/flint/releases
- mpmath: https://mpmath.org/doc/current/functions/zeta.html · https://pypi.org/project/mpmath/
- PARI/GP: https://pari.math.u-bordeaux.fr/download.html · tarjeta de referencia: https://pari.math.u-bordeaux.fr/pub/pari/manuals/2.17.1/refcard-lfun.pdf
- Tao, 22-oct-2026: https://terrytao.wordpress.com/2026/10/22/simple-and-critical-zeros-of-the-riemann-zeta-function/
- Quanta, 19-oct-2026: https://www.quantamagazine.org/ai-proved-the-quasi-riemann-hypothesis-what-happens-now-20261019/
- arXiv:2607.04338 (retirado): https://arxiv.org/abs/2607.04338
- docxology/millennium_audit: https://github.com/docxology/millennium_audit
