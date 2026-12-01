Español: [CONTEXTO-ALPOGE.md](CONTEXTO-ALPOGE.md) (original). If this translation differs from the original, the original prevails.

# Context: Alpöge's Lean proof (RH and Dirichlet GRH)

Context for the oracle and for the agents who are going to break the proof with negative scenarios. I measured it locally on Nov 25, 2026. What is marked *not measured* comes from third parties.

## 1. What was published
- **Who and when:** Levent Alpöge (Anthropic), with Claude, on Nov 20, 2026. A 4-page note: https://alpo.ge/remark.pdf, SHA-256 `3fc97784b71ddd44ff8aa0a177e99622a1c61b13cfa843a0989ee4a7a0cfeb8d`, which matches the tamnd mirror.
- **Archive:** `https://alpo.ge/lean.tar.gz.part01` to `part14`, joined in order with `cat`.
  - `lean.tar.gz`: 239,275,554 bytes, SHA-256 `9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc`.
  - The 14 parts match `tamnd/riemann-lean/manifests/parts.sha256` (**measured**).
- **Size (measured):** 175,187 `.lean` files and 17,374,215 lines; 1.3 GB uncompressed. It has no `.lake` and no oleans.
- **Toolchain:** `leanprover/lean4:v4.33.1`. Official Mathlib `0df444a360eaa60ab8c11dca51a86af692955474` (2026-08-21, "chore: bump toolchain to v4.33.1"). The commit exists in `leanprover-community/mathlib4`. Every dependency in the manifest comes from `leanprover-community` or from `leanprover`.
- **Lakefile options:** `maxHeartbeats = 4000000` and `--tstack=400000`. `autoImplicit` is off.

## 2. The statements
`src/Statements.lean` (16 lines) imports **only** Mathlib. No notation from the project can touch these definitions:

```lean
def RiemannZetaZerosOnLine : Prop :=
  ∀ s : ℂ, riemannZeta s = 0 → (¬∃ n : ℕ, s = -2 * ((n : ℂ) + 1)) → s ≠ 1 → s.re = 1 / 2
def DirichletLNonvanishingRightOfHalf : Prop :=
  ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N) (s : ℂ),
    1 / 2 < s.re → (χ ≠ 1 ∨ s ≠ 1) → DirichletCharacter.LFunction χ s ≠ 0
def DirichletLZerosOnLine : Prop :=
  ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N) (s : ℂ),
    0 < s.re → s.re < 1 → DirichletCharacter.LFunction χ s = 0 → s.re = 1 / 2
def PrimitiveDirichletLZerosOnLine : Prop := ... χ.IsPrimitive → (same as the previous one)
```

`src/Main.lean` (12 lines) imports `Statements` and `Supplements.Kernels.MainTheoremsAll`:

```lean
theorem riemannHypothesis : RiemannHypothesis := rhOfAll
theorem riemannZeta_eq_zero_re : RiemannZetaZerosOnLine := rhOfAll   -- same term: they must be defeq
theorem LFunction_ne_zero_of_half_lt_re : DirichletLNonvanishingRightOfHalf := allChi
theorem LFunction_eq_zero_re : DirichletLZerosOnLine := claimAll.2.1
theorem LFunction_eq_zero_re_of_isPrimitive : PrimitiveDirichletLZerosOnLine := critAll
```

- `rhOfAll`, `allChi`, `critAll` and `claimAll` are in `Supplements/Kernels/MainTheorems.lean`.
- `rhOfAll := Formalism.VW.rh_of_every allChi` and `allChi := UpperTheory.FinalTheorems.everyCharacter`.
- **`RiemannHypothesis` is Mathlib's:** `RiemannZeta.lean:185` says `∀ s, riemannZeta s = 0 → ¬∃ n:ℕ, s = -2*(n+1) → s ≠ 1 → s.re = 1/2`. The text of the definition is identical in `0df444a` and in v4.36.0 (measured). The whole file changes only in imports and `if_true`/`ite_true`. With v4.36.0 it has SHA-256 `b20642cb…0fef`, the same as in the Oct 28 inventory.
- **Mathlib has no definition of the generalized hypothesis:** the three Dirichlet statements are the author's own and have to be reviewed by hand with the TC-001 method.

## 3. Search for shortcuts (on the text, measured)
| Pattern | Files |
|---|---|
| `sorry`, `admit`, `axiom`, `native_decide`, `implemented_by`, `@[extern`, `unsafe`, `opaque`, `set_option debug`, `skipKernelTC`, `csimp`, `ofReduceBool`, `trustCompiler`, `initialize`, `addDeclWithoutChecking` | **0** |
| `run_cmd` | 5 (`BuildAid/D1-D5`: only `nameDenyListExt` from LibrarySuggestions, with no logical effect) |
| `addDecl` | 1: `Formalism/HermitianCurvature/HermitianCurvatureProofs/CutCptCopy.lean` copies theorems by metaprogramming, substituting constants (`cpt_copy_thms`). It goes through the kernel, but **those theorems do not appear in the text**: a text audit does not see them |
| `import Lean` | 7 (the 5 in BuildAid and 2 in Formalism/LocalToGlobal) |
| `macro`, `syntax`, `notation`, `elab` | 1018 files and 1813 lines, almost all `local`/`scoped`. There are 22 global ones: tactics and `cpt_copy_thms`. None touches `RiemannHypothesis`, `riemannZeta`, `LFunction`, `DirichletCharacter`, `rhOfAll` or `allChi` |
| `export` | 10, only the project's own names (`Formalism.*`) |
| Names with "Axioms", such as `LocalFrameAxioms` and `FrameAx` | They are structures, not Lean `axiom`s: they are hypotheses that have to be discharged |

## 4. What third parties claim (not measured)
- Lean FRO and Mathlib: the statement is correct, it builds and it uses only `propext`, `Classical.choice` and `Quot.sound`.
- Three independent kernels (nanoda, con-leche and con-ron) accept it.
- Waterloo (Rubinstein): 175,187 modules build, the kernel accepts the replay and nanoda checked 1,484,729 declarations.
- Independent rebuilds come out identical.
- The tamnd mirror still has the full build and the axioms pending.

## 5. Attack surface (where it could be wrong, if it is wrong)
1. **The statement is not RH:** ruled out for Mathlib's definition. What remains is reviewing the three Dirichlet statements and Mathlib's junk values (`riemannZeta 1` and `LFunction 1 1`).
2. **Mathlib's definitions are not the classical ones:** is Mathlib's `riemannZeta` the real zeta? It is cross-checked with the FLINT and Odlyzko oracle (TC003B/TC003D).
3. **Hidden hypotheses:** if there were any, the final theorem would have premises, and it has none. This has to be confirmed with `#print axioms` and with the comparator.
4. **A bug in the kernel or the toolchain:** three independent kernels mitigate it.
5. **Supply chain:** the manifest points to the official Mathlib and the commit exists. Still to check: that `lake` does not use a poisoned cache (oleans from `cache.mathlib.org` against a build from source).
6. **Metaprogramming (`CutCptCopy`):** generated declarations that are not visible in the text.
