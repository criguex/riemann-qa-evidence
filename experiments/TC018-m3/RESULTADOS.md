# TC018-m3 · Resultados: M3d en Lean, el valor basura `LFunction 1 1` para todo N

Registro previo: [prereg/TC018-m3-caso-N-mayor-que-1.md](../../prereg/TC018-m3-caso-N-mayor-que-1.md), commit `92bd255`, hecho antes de escribir la prueba en Lean y antes de compilar nada para este caso. Prueba y scripts: commit `0ea5b18`. Evidencia: commit `a353216`.
Sigue a [TC018](../TC018/RESULTADOS.md), que dejó M3 como «EQUIVALENT matemáticamente; INDECIDIDO en Lean». Allí va una nota fechada que apunta aquí.

Uso de IA: lo diseñó, lo escribió y lo corrió un asistente de IA (Claude Code, Opus 5.5, como subagente en la MacBook de Cristian) a pedido de Cristian Guerra. **No es una reproducción independiente.**

## Resultado

**M3 queda EQUIVALENT demostrado en Lean.** Con Mathlib `0df444a` (la de Alpöge), Lean v4.33.1 y solo los axiomas estándar:

```lean
theorem TC018.M3N.m3d_valor_basura_ne_cero :
    ∀ (N : ℕ) [NeZero N], DirichletCharacter.LFunction (1 : DirichletCharacter ℂ N) 1 ≠ 0

theorem TC018.M3N.m3_equivalente :
    TC018.M3.DirichletLNonvanishingRightOfHalf ↔ DirichletLNonvanishingRightOfHalf
```

Además, Lean calcula el valor basura para todo N (`valor_basura`):

L(1_N, 1) = P·(γ − log 4π)/2 + Σ_{p|N} (∏_{q|N, q≠p} (1 − 1/q))·(log p)/p + P·log N, con P = ∏_{p|N} (1 − 1/p),

y demuestra que es positivo para N ≥ 2 (`valor_pos`). Para N = 1 es ζ(1) = (γ − log 4π)/2 ≈ −0,977 de Mathlib, ya demostrado en TC018 (`m3c_modulo_uno`).

| Id | Qué | Predicción | Observado | Veredicto |
|---|---|---|---|---|
| F | Fórmula del valor basura, para todo N (`valor_basura_complejo` y `valor_basura`) | Demostrada (70 %) | Compila desde la fuente; guarda OK; `[propext, Classical.choice, Quot.sound]` | Demostrada, como se predijo |
| M3d | `∀ N [NeZero N], LFunction (1 : DirichletCharacter ℂ N) 1 ≠ 0` (con `valor_pos` para N ≥ 2) | Demostrado (75 %) | Ídem | Demostrado, como se predijo |
| M3 | `M3 ↔ original` (`m3_equivalente`) | EQUIVALENT demostrado | Ídem | **EQUIVALENT demostrado**, como se predijo |

**3 de 3 filas como se predijo** (`evidence/TC018-m3/TC018-m3.json`, `todo_como_se_predijo: true`). Los 5 teoremas auditados pasan `#guard_alpoge` (entre 27 446 y 58 265 constantes en su cierre, ninguna llamada `rhOfAll`, `allChi`, `claimAll` ni `critAll`, todas de módulos permitidos) y dan exactamente `[propext, Classical.choice, Quot.sound]` en el paso `m3n`, que compila `TC018/M3N.lean` desde la fuente con `lake env lean`. El resumen buscó en la fuente, sin comentarios, `sorry`, `admit`, `native_decide`, `decide` y `axiom`: ninguno.

## Dónde y con qué corrió

Mac mini de Cristian (`Mac-mini-de-CRIS.local`, Apple M2 Pro, 10 núcleos, 16 GB, Darwin 25.2.0 arm64), con Lean `4.33.1` (commit `819816b2e0a3`), Lake `5.0.0-src+819816b` y Mathlib `0df444a360eaa60ab8c11dca51a86af692955474` de la caché oficial, la misma que usó TC018. `LEAN_NUM_THREADS=4`, porque otro agente usaba la Mac mini (carga media entre 9 y 21 durante el trabajo; RAM libre 76 % al empezar).

| Recibo | Qué corre | Código | Duración | `cambios_sin_commit` |
|---|---|---|---|---|
| `evidence/TC018-m3/TC018-m3.run.json` | `asciinema rec … -c "bash experiments/TC018-m3/correr.sh evidence/TC018-m3"` | 0 | 1 005,17 s | false |

Pasos (`codigos.txt`, todos 0): `entorno`, `limpiar` (borra `.lake/build` de la copia), `build` (`lake build Statements QAGuard TC018`, 791 s; `TC018.Puentes` tardó 421 s y `TC018.M3N` 226 s), `m3n` (213 s) y `resumen`. Cada paso quedó sellado línea por línea (`*.tsv`, con `experiments/B0/sellar.py`) y la terminal grabada con asciinema 3.2.1. La evidencia se trajo a la MacBook con `tar` sobre ssh. El lanzador, que vive fuera del repo, se copió en `lanzador-macmini/`.

**Video:** `evidence/TC018-m3/video/TC018-m3.gif` y `.mp4`, hechos en la MacBook con `tools/video_cast.py` (agg 1.9.0 y ffmpeg): velocidad 1×, pausas recortadas a 1,5 s y último cuadro fijo 8 s. Dura 22,1 s y **no muestra el tiempo real** (1 005,1 s, en `TC018-m3.video.json`).

## Declaraciones

- **Copia aparte en la Mac mini.** Para no tocar lo que TC018 dejó para repetir (`~/Projects/riemann-qa-evidence-tc018`, con `evidence/TC018-b/` sin commit), se clonó la rama en `~/Projects/riemann-qa-evidence-tc018m3` y se clonaron los paquetes de `.lake` con `cp -c` (copia APFS, sin bajar ni recompilar Mathlib). Ningún archivo de TC018 cambió: `M3N.lean` es un módulo nuevo que importa `TC018.Puentes` para reusar `m3a_implica_original`, `m3b_original_y_basura` y `m3c_modulo_uno`.
- **Ensayos de humo antes de la corrida registrada** (después de commitear el registro previo y antes de commitear la prueba). Compilé `M3N.lean` tres veces con `lake env lean`:
  1. Un error: después de `.mul`, el límite quedó escrito con `Gammaℝ⁻¹ x` (inverso de funciones) y el `rw [Gammaℝ_one]` no encontró el patrón. Se cambió por `simp only [Pi.inv_apply, …]`.
  2. Un error: `ring` no cerró `Q s * (−1 + s)⁻¹ * (Gammaℝ s)⁻¹ = Q s * (s·Gammaℝ s − Gammaℝ s)⁻¹`. Se cambió por `rw [← div_eq_mul_inv, div_div]`.
  3. Sin errores ni avisos; los 5 teoremas con los 3 axiomas estándar.
  En los dos primeros, los teoremas afectados mostraban `sorryAx` en `#print axioms`, como debe ser. Después corrí `correr.sh` una vez con la evidencia fuera del repo (`~/Projects/tc018m3-ensayo`): 3 de 3 como se predijo. Y probé el resumen en la MacBook con dos entradas trucadas: un `sorryAx` agregado a mano en la salida de un teorema (lo marca INDECIDIDO y `todo_como_se_predijo: false`) y una fuente con `sorry` (lo marca en `palabras_prohibidas_en_la_fuente` y da `false`).
- **TC018 había estimado mal el costo.** Allí se juzgó que M3d pedía más de 90 minutos y no se intentó. Aquí la prueba se escribió en unos 20 minutos y compiló al tercer intento: Mathlib `0df444a` ya trae casi todo lo necesario (la forma completada del carácter par, los dos residuos en s = 1, `riemannZeta_one`, la derivada de un producto finito y las cotas de γ).
- **Un detalle cosmético del paso `entorno`:** el `grep -A1 "\"name\": \"mathlib\""` imprimió la línea `manifestFile`, no el `rev`. El `rev` de Mathlib (`0df444a…`) sale en la línea siguiente, del otro `grep`, y es el primero del manifiesto.

## Cómo se prueba (ideas clave)

1. **El carácter trivial es par**, así que para s ≠ 0 Mathlib da L_M(s) = Λ_M(s)/Γℝ(s), con Λ_M(s) = Λ₀(s) − M^(−s)·χ(0)/s − M^(−s)·c_M/(1 − s) y c_M = Σ_j χ(j) (`LFunction_eq_completed_div_gammaFactor` y `ZMod.completedLFunction_eq`).
2. **De dónde sale el valor basura.** En s = 1 el término `c_M/(1 − s)` es `c_M/0 = 0` por la convención de Mathlib. Entonces L_M(1) es el valor en 1 de la «parte regular» `regular M s = (Λ₀(s) − M^(−s)·χ(0)/s)/Γℝ(s)`, que es continua en 1 (`regular_uno` y `continuousAt_regular`). Fuera de 0 y 1, L_M(s) = regular M s + M^(−s)·c_M/((s − 1)·Γℝ(s)). Ojo: ese valor **no** es el término constante de la serie de Laurent. Difiere en la derivada de Γℝ en 1, por eso ζ(1) de Mathlib es (γ − log 4π)/2 y no γ.
3. **Lo mismo con M = 1 es ζ**, con c_1 = 1 y regular 1 1 = ζ(1).
4. **Producto de Euler** (`LFunctionTrivChar_eq_mul_riemannZeta`): L_N(s) = P(s)·ζ(s) para s ≠ 1, con P(s) = ∏_{p|N}(1 − p^(−s)). Despejando, regular N s = P(s)·regular 1 s + Q(s)/((s − 1)·Γℝ(s)), con Q(s) = P(s) − N^(−s)·c_N (`linear_combination`).
5. **Los dos residuos coinciden.** `ZMod.LFunction_residue_one` da c_N/N y `LFunctionTrivChar_residue_one` da ∏(1 − 1/p). Por unicidad del límite, c_N/N = P(1), o sea Q(1) = 0. Así no hace falta la fórmula de φ(N).
6. **El límite.** Como Q(1) = 0, Q(s)/((s − 1)·Γℝ(s)) es la pendiente de Q dividida por Γℝ(s), y tiende a Q′(1)/Γℝ(1) = Q′(1) (`hasDerivAt_iff_tendsto_slope`, `HasDerivAt.fun_finsetProd`, `HasDerivAt.const_cpow`). Por continuidad de las partes regulares, L_N(1) = P(1)·ζ(1) + Q′(1) (`valor_basura_complejo`), y pasando a ℝ se obtiene la fórmula de arriba (`valor_basura`).
7. **Positividad para N ≥ 2.** Sea p el menor primo de N y E = ∏_{q|N, q≠p}(1 − 1/q) > 0. Como P = (1 − 1/p)·E, log N ≥ log p y la suma tiene el término de p, el valor es ≥ E·[(1 − 1/p)·(γ − log 4π)/2 + log p]. Si p = 2, eso es positivo porque γ > 0 y 4π < 16. Si p ≥ 3, porque γ > 1/2, log(4π/9) ≤ 4π/9 − 1 < 0,4 (con π < 3,15) y log p ≥ log 3 = (log 9)/2.

**La fórmula es la de TC018**, escrita de otra forma: ∏_{q≠p}(1 − 1/q)/p = P/(p − 1), así que la suma es P·Σ_{p|N} log p/(p − 1). Evaluada en coma flotante (cálculo a mano, sin registro), da −0,976904 para N = 1 y 0,204695 para N = 2, igual que FLINT en `evidence/TC018-b/premisa_flint.json`.

## Qué dice y qué NO dice

- **Dice:** con Mathlib `0df444a`, el toolchain de Alpöge y solo los axiomas estándar, quitar `(χ ≠ 1 ∨ s ≠ 1)` de `DirichletLNonvanishingRightOfHalf` da un enunciado **equivalente** al original: la cláusula sobra. El valor basura `LFunction 1 1` nunca es 0: es negativo para N = 1 y positivo para N ≥ 2. Ningún teorema depende de `rhOfAll`, `allChi`, `claimAll` ni `critAll`, ni de algo fuera de Mathlib y de este proyecto.
- **No dice:**
  - Nada sobre si la prueba de Alpöge es correcta ni sobre la verdad de RH o de GRH. Se mide el **enunciado**.
  - Que la cláusula sea un error del autor: es inofensiva. Si se puso para cubrir el valor basura, no hacía falta (pregunta 3 de `docs/alpoge/REVISION-remark.md`).
  - Que el valor tenga sentido matemático: depende de la convención de Mathlib x/0 = 0 y de cómo `0df444a` define `LFunction` en el polo. Otra versión de Mathlib podría definirlo distinto.
  - Los axiomas de las declaraciones de Mathlib se leen de la caché oficial (TC022a).
  - Lo corrió una IA: no es una reproducción independiente.

## Tiempo

Desde las 21:03 (hora de Colombia, inicio de la sesión) hasta la corrida registrada (21:35 a 21:52), unos 50 minutos; con este informe y la integración, menos de 1 h 30 min de las 3 h del presupuesto.
