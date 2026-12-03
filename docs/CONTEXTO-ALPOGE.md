English: [CONTEXTO-ALPOGE.en.md](CONTEXTO-ALPOGE.en.md)

# Contexto: prueba en Lean de Alpöge (RH y GRH de Dirichlet)

Contexto para el oráculo y para los agentes que van a romper la prueba con escenarios negativos. Lo medí localmente el 25-nov-2026. Lo marcado como *sin medir* viene de terceros.

## 1. Qué se publicó
- **Quién y cuándo:** Levent Alpöge (Anthropic), con Claude, el 20-nov-2026. Nota de 4 páginas: https://alpo.ge/remark.pdf, SHA-256 `3fc97784b71ddd44ff8aa0a177e99622a1c61b13cfa843a0989ee4a7a0cfeb8d`, que coincide con el espejo tamnd.
- **Archivo:** `https://alpo.ge/lean.tar.gz.part01` a `part14`, unidas en orden con `cat`.
  - `lean.tar.gz`: 239 275 554 bytes, SHA-256 `9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc`.
  - Las 14 partes coinciden con `tamnd/riemann-lean/manifests/parts.sha256` (**medido**).
- **Tamaño (medido):** 175 187 archivos `.lean` y 17 374 215 líneas; 1,3 GB descomprimido. No trae `.lake` ni oleans.
- **Toolchain:** `leanprover/lean4:v4.33.1`. Mathlib oficial `0df444a360eaa60ab8c11dca51a86af692955474` (2026-08-21, «chore: bump toolchain to v4.33.1»). El commit existe en `leanprover-community/mathlib4`. Todas las dependencias del manifiesto vienen de `leanprover-community` o de `leanprover`.
- **Opciones del lakefile:** `maxHeartbeats = 4000000` y `--tstack=400000`. `autoImplicit` está apagado.

## 2. Los enunciados
`src/Statements.lean` (16 líneas) importa **solo** Mathlib. Ninguna notación del proyecto puede tocar estas definiciones:

```lean
def RiemannZetaZerosOnLine : Prop :=
  ∀ s : ℂ, riemannZeta s = 0 → (¬∃ n : ℕ, s = -2 * ((n : ℂ) + 1)) → s ≠ 1 → s.re = 1 / 2
def DirichletLNonvanishingRightOfHalf : Prop :=
  ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N) (s : ℂ),
    1 / 2 < s.re → (χ ≠ 1 ∨ s ≠ 1) → DirichletCharacter.LFunction χ s ≠ 0
def DirichletLZerosOnLine : Prop :=
  ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N) (s : ℂ),
    0 < s.re → s.re < 1 → DirichletCharacter.LFunction χ s = 0 → s.re = 1 / 2
def PrimitiveDirichletLZerosOnLine : Prop := ... χ.IsPrimitive → (igual que la anterior)
```

`src/Main.lean` (12 líneas) importa `Statements` y `Supplements.Kernels.MainTheoremsAll`:

```lean
theorem riemannHypothesis : RiemannHypothesis := rhOfAll
theorem riemannZeta_eq_zero_re : RiemannZetaZerosOnLine := rhOfAll   -- mismo término: deben ser defeq
theorem LFunction_ne_zero_of_half_lt_re : DirichletLNonvanishingRightOfHalf := allChi
theorem LFunction_eq_zero_re : DirichletLZerosOnLine := claimAll.2.1
theorem LFunction_eq_zero_re_of_isPrimitive : PrimitiveDirichletLZerosOnLine := critAll
```

- `rhOfAll`, `allChi`, `critAll` y `claimAll` están en `Supplements/Kernels/MainTheorems.lean`.
- `rhOfAll := Formalism.VW.rh_of_every allChi` y `allChi := UpperTheory.FinalTheorems.everyCharacter`.
- **`RiemannHypothesis` es la de Mathlib:** `RiemannZeta.lean:185` dice `∀ s, riemannZeta s = 0 → ¬∃ n:ℕ, s = -2*(n+1) → s ≠ 1 → s.re = 1/2`. El texto de la definición es idéntico en `0df444a` y en v4.36.0 (medido). El archivo completo cambia solo en imports y `if_true`/`ite_true`. Con v4.36.0 tiene el SHA-256 `b20642cb…0fef`, el mismo del inventario del 28-oct.
- **Mathlib no tiene una definición de la hipótesis generalizada:** los tres enunciados de Dirichlet son del autor y hay que revisarlos a mano con el método de TC-001.

## 3. Búsqueda de atajos (sobre texto, medido)
| Patrón | Archivos |
|---|---|
| `sorry`, `admit`, `axiom`, `native_decide`, `implemented_by`, `@[extern`, `unsafe`, `opaque`, `set_option debug`, `skipKernelTC`, `csimp`, `ofReduceBool`, `trustCompiler`, `initialize`, `addDeclWithoutChecking` | **0** |
| `run_cmd` | 5 (`BuildAid/D1-D5`: solo `nameDenyListExt` de LibrarySuggestions, sin efecto lógico) |
| `addDecl` | 1: `Formalism/HermitianCurvature/HermitianCurvatureProofs/CutCptCopy.lean` copia teoremas por metaprogramación sustituyendo constantes (`cpt_copy_thms`). Pasa por el kernel, pero **esos teoremas no aparecen en el texto**: una auditoría de texto no los ve |
| `import Lean` | 7 (los 5 de BuildAid y 2 de Formalism/LocalToGlobal) |
| `macro`, `syntax`, `notation`, `elab` | 1018 archivos y 1813 líneas, casi todas `local`/`scoped`. Hay 22 globales: tácticas y `cpt_copy_thms`. Ninguna toca `RiemannHypothesis`, `riemannZeta`, `LFunction`, `DirichletCharacter`, `rhOfAll` ni `allChi` |
| `export` | 10, solo nombres propios del proyecto (`Formalism.*`) |
| Nombres con «Axioms», como `LocalFrameAxioms` y `FrameAx` | Son estructuras, no `axiom` de Lean: son hipótesis que hay que descargar |

## 4. Lo que afirman terceros (sin medir)
- Lean FRO y Mathlib: el enunciado es correcto, compila y usa solo `propext`, `Classical.choice` y `Quot.sound`.
- Tres kernels independientes (nanoda, con-leche y con-ron) lo aceptan.
- Waterloo (Rubinstein): 175 187 módulos compilan, el kernel acepta el replay y nanoda revisó 1 484 729 declaraciones.
- Los rebuilds independientes salen idénticos.
- El espejo tamnd tiene pendientes el build completo y los axiomas.

## 5. Superficie de ataque (dónde puede estar mal, si está mal)
1. **El enunciado no es RH:** descartado para la definición de Mathlib. Queda revisar los tres enunciados de Dirichlet y los valores basura de Mathlib (`riemannZeta 1` y `LFunction 1 1`).
2. **Las definiciones de Mathlib no son las clásicas:** ¿el `riemannZeta` de Mathlib es la zeta de verdad? Se cruza con el oráculo FLINT y Odlyzko (TC003B/TC003D).
3. **Hipótesis escondidas:** si las hubiera, el teorema final tendría premisas, y no las tiene. Hay que confirmarlo con `#print axioms` y con el comparator.
4. **Bug del kernel o del toolchain:** tres kernels independientes lo mitigan.
5. **Cadena de suministro:** el manifiesto apunta al Mathlib oficial y el commit existe. Falta comprobar que `lake` no use un caché envenenado (oleans de `cache.mathlib.org` frente a un build desde la fuente).
6. **Metaprogramación (`CutCptCopy`):** declaraciones generadas que no se ven en el texto.
