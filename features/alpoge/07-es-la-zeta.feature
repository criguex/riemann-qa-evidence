# language: es
# Registro previo: prereg/TC023-alpoge-es-la-zeta.md
# Evidencia: evidence/TC023/

@HU-ALP-7 @alpoge @macmini
Característica: El riemannZeta de Mathlib que usa Alpöge es la zeta clásica
  Como revisor de la prueba de Alpöge
  Quiero fijar en Lean las identidades que definen a ζ y a las L de Dirichlet, y contrastar sus valores con FLINT y con Odlyzko
  Para descartar que la prueba hable de otra función con el mismo nombre

  Antecedentes:
    Dado la versión de Lean "v4.33.1" y Mathlib en el commit "0df444a", con la caché oficial
    Y la Mac mini de Cristian (M2 Pro, 10 núcleos, 16 GB) con python-flint en un venv
    Y la tabla "evidence/A/zeros1.gz" de Odlyzko, con su SHA-256 en el repo
    Y la misma guarda de independencia y la misma regla de axiomas que TC018

  @CA-ALP7.1 @TC023 @pendiente
  Esquema del escenario: Lean fija la función
    Cuando compilo "<teorema>"
    Entonces compila, pasa la guarda y usa solo los axiomas estándar
    Pero esto no dice nada sobre la verdad de RH

    Ejemplos:
      | teorema                                                              |
      | L1 · módulo 1 es ζ                                                   |
      | L2 · L(χ, 1) ≠ 0 si χ ≠ 1                                            |
      | L3 · ζ es la serie Σ n^(−s) en Re s > 1                              |
      | L4 · producto de Euler                                               |
      | L5 · unicidad: una sola f derivable en ℂ ∖ {1} coincide con la serie |
      | L6 · ζ(2), ζ(4), ζ(0), ζ(−1), ζ(−2), residuo y valor basura en 1     |
      | L7 · carácter trivial: L(1_N, s) = ∏(1 − p^(−s))·ζ(s)                |

  @CA-ALP7.2 @TC023 @pendiente
  Esquema del escenario: FLINT y Odlyzko dan los mismos números
    Cuando comparo "<comparación>"
    Entonces se cumple la regla "<regla>"
    Pero que FLINT calcule la misma función que Mathlib no está demostrado en Lean

    Ejemplos:
      | comparación                                           | regla                            |
      | F1 · ζ(2), ζ(4), ζ(0), ζ(−1), ζ(−2) contra lo cerrado | las bolas se solapan             |
      | F2 · serie truncada en 4 puntos                       | diferencia ≤ cota de la cola     |
      | F3 · primeros 100 ceros de zeros1                     | diferencia máxima < 10⁻⁹         |
      | F4 · L de Dirichlet de módulo ≤ 30                    | bolas solapadas y L(χ, 1) ≠ 0    |

  @CA-ALP7.3 @TC023 @pendiente
  Esquema del escenario: Las trampas sembradas mueren, salvo la que está bajo la resolución
    Dado el mutante "<mutante>"
    Cuando corro el comparador o Lean
    Entonces el veredicto es "<predicción>"

    Ejemplos:
      | mutante                                              | predicción |
      | MZ1 · riemannZeta 2 = π²/8 en Lean                   | KILLED     |
      | MZ2 · unicidad sin la hipótesis de derivabilidad     | KILLED     |
      | MZ3 · ζ(2) = π²/8 en el comparador                   | KILLED     |
      | MZ4 · cero 50 corrido 10⁻⁶                           | KILLED     |
      | MZ5 · cero 50 corrido 10⁻¹⁰                          | SURVIVED   |
