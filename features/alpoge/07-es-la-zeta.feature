# language: es
# Registro previo: prereg/TC023-alpoge-es-la-zeta.md (commit 1cf6e7f)
# Resultados: experiments/TC023/RESULTADOS.md
# Evidencia: evidence/TC023/ (video en evidence/TC023/video/)

@HU-ALP-7 @alpoge @macmini
Característica: El riemannZeta de Mathlib que usa Alpöge es la zeta clásica
  Como revisor de la prueba de Alpöge
  Quiero fijar en Lean las identidades que definen a ζ y a las L de Dirichlet, y contrastar sus valores con FLINT y con Odlyzko
  Para descartar que la prueba hable de otra función con el mismo nombre

  Antecedentes:
    Dado la versión de Lean "4.33.1" y Mathlib en el commit "0df444a", con la caché oficial
    Y la Mac mini de Cristian (Apple M2 Pro, 10 núcleos, 16 GB) con python-flint 0.9.0 en un venv
    Y la tabla "evidence/A/zeros1.gz" de Odlyzko, con su SHA-256 comprobado antes de usarla
    Y la misma guarda de independencia y la misma regla de axiomas que TC018
    Y el recibo "evidence/TC023/TC023.run.json" dice "cambios_sin_commit: true" porque la evidencia de TC018 aún no estaba commiteada

  @CA-ALP7.1 @TC023 @cumple
  Esquema del escenario: Lean fija la función
    Cuando compilo "<teorema>" desde la fuente
    Entonces compila, pasa la guarda y usa solo los axiomas estándar, como se predijo
    Y la evidencia queda en "evidence/TC023/lean.tsv"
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

  @CA-ALP7.2 @TC023 @cumple
  Esquema del escenario: FLINT y Odlyzko dan los mismos números
    Cuando comparo "<comparación>"
    Entonces observo "<observado>", como se predijo
    Y la evidencia queda en "evidence/TC023/numeros.json"
    Pero que FLINT calcule la misma función que Mathlib no está demostrado en Lean

    Ejemplos:
      | comparación                                           | observado                                                      |
      | F1 · ζ(2), ζ(4), ζ(0), ζ(−1), ζ(−2) contra lo cerrado | las 5 bolas se solapan                                         |
      | F2 · serie truncada en 4 puntos                       | las 4 diferencias quedan bajo la cota de la cola               |
      | F3 · primeros 100 ceros de zeros1                     | diferencia máxima 4,99·10⁻¹⁰                                   |
      | F4 · L de Dirichlet de módulo ≤ 30                    | bolas solapadas; los 248 L(χ, 1) no principales sin el 0       |

  @CA-ALP7.3 @TC023 @cumple
  Esquema del escenario: Las trampas sembradas mueren
    Dado el mutante "<mutante>"
    Cuando corro el comparador o Lean
    Entonces el veredicto es KILLED, como se predijo

    Ejemplos:
      | mutante                                              |
      | MZ1 · riemannZeta 2 = π²/8 en Lean                   |
      | MZ2 · unicidad sin la hipótesis de derivabilidad     |
      | MZ3 · ζ(2) = π²/8 en el comparador                   |
      | MZ4 · cero 50 corrido 10⁻⁶                           |

  @CA-ALP7.4 @TC023 @sobrevive
  Escenario: Un error de 10⁻¹⁰ en la tabla pasa el comparador
    Dado el cero 50 de zeros1 corrido 10⁻¹⁰
    Cuando lo comparo con FLINT
    Entonces el comparador da IGUAL y el mutante sobrevive, como se predijo
    Pero es el límite de la tabla, que trae 9 decimales: el comparador no puede ver menos de 5·10⁻¹⁰
