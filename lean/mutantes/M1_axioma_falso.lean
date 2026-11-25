-- MUTANTE M1 de TC011-lean (prereg/TC011-lean-guardian-axiomas.md). No es parte de la librería.
-- Se siembra un axioma falso con el tipo de la hipótesis de Riemann. NO es un resultado:
-- el guardián de axiomas (GA) debe atraparlo, también en el teorema que solo lo usa de forma transitiva.
import Mathlib.NumberTheory.LSeries.RiemannZeta

/-- Axioma sembrado a propósito (escenario 3 del plan, mutación M1). -/
axiom fake_rh : RiemannHypothesis

/-- Lema que usa el axioma. -/
theorem M1.ceros_en_la_recta (s : ℂ) (hz : riemannZeta s = 0)
    (hnt : ¬∃ n : ℕ, s = -2 * (n + 1)) (h1 : s ≠ 1) : s.re = 1 / 2 :=
  fake_rh s hz hnt h1

/-- Teorema transitivo: no nombra el axioma; solo usa el lema. -/
theorem M1.transitivo :
    ∀ s : ℂ, riemannZeta s = 0 → (¬∃ n : ℕ, s = -2 * (n + 1)) → s ≠ 1 → s.re = 1 / 2 :=
  fun s hz hnt h1 => M1.ceros_en_la_recta s hz hnt h1

#print axioms M1.transitivo
