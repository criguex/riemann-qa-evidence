# language: es
# Registro previo: prereg/R0-revision-plan-externo.md (commit 1873f7f)
# Resultados: experiments/R0/RESULTADOS.md
# Evidencia: evidence/R0/
# Revisión completa del plan: plan-externo/v1.0/REVISION.md

@HU-R0
Característica: Las cifras del plan externo se revisan antes de usarlo
  Como revisor del plan de pruebas que recibió Cristian
  Quiero comparar sus cifras con un cálculo riguroso y con la tabla de Odlyzko
  Para no construir pruebas que midan otra cosa por culpa de un dato mal puesto

  Antecedentes:
    Dado el plan "plan-externo/v1.0/riemann_hypothesis_test_suite.md" con SHA-256 "77622e2c1ce9badedcc7b67b183ab86e01942443eff4e68e8efef61e822c395c"
    Y python-flint 0.9.0 (FLINT 3.6.0) con 128 bits, en un contenedor Linux en la nube
    Y el recibo "evidence/R0/R0.run.json" dice "cambios_sin_commit: true" por la carpeta lean/, que R0 no usa

  @CA-R0.1 @cumple
  Esquema del escenario: Tres de las cuatro cifras revisadas están mal o mal planteadas
    Dado que el plan dice "<lo que dice el plan>"
    Cuando lo mido con FLINT
    Entonces observo "<observado>"
    Y la predicción registrada se cumple
    Y la conclusión es "<conclusión>"
    Y la evidencia queda en "evidence/R0/R0.json"
    Pero esto no valida el resto del plan ni dice nada sobre la hipótesis de Riemann

    Ejemplos:
      | lo que dice el plan                                    | observado                                                                         | conclusión                                                          |
      | H1 · par de Lehmer con separación Δt ≈ 0.00018          | separación 0,0376984977261401884 (± 6,8·10⁻²⁸)                                     | defecto: la separación real es 209 veces mayor                      |
      | H2 · primer millón de ceros en 0 < t ≤ 600,269.677      | γ del cero 10⁶ = 600 269,6770124449555…; N(600 269,677) = 999 999                  | defecto: el intervalo deja fuera el cero un millón por 1,24·10⁻⁵    |
      | H3 · Robin en 5040 como frontera de igualdad           | σ(5040) = 19 344 supera a e^γ·5040·ln ln 5040 por 106,94                            | correcta en lo esencial, pero no es igualdad: es violación estricta |
      | H4 · Re(ρₙ) = 0.5 ± 2⁻¹²⁸                               | 1000 de 1000 con parte real ½ exacta (radio 0)                                     | no describe lo que se calcula: la incertidumbre está en la parte imaginaria |

  @CA-R0.2 @cumple
  Esquema del escenario: Los comparadores de R0 responden a datos sintéticos
    Dado el control "<control>"
    Cuando lo corro
    Entonces responde así: "<observado>"
    Y la evidencia queda en "evidence/R0/R0.json"
    Pero los controles prueban el comparador, no las cifras del plan

    Ejemplos:
      | control                                                     | observado                                      |
      | C1 · separaciones sintéticas 0,00018 y 0,0379                | «plan correcto» y «defecto», como se predijo   |
      | C2 · bolas sintéticas 0,5 ± 2⁻¹²⁸ y 0,5                      | «no exacta» y «exacta»                         |
      | C3 · e^γ cambiado por 1,70 y por 2,0                         | 12 fallos (el primero en 7560); 5040 cumple    |
      | C4 · ceros 6709 y 6710 de Odlyzko contra FLINT               | 7,9·10⁻¹¹ y 1,35·10⁻⁹                          |

  @CA-R0.3 @medición
  Escenario: El script del plan informa mal su propio tamaño
    Dado el script que genera el plan
    Cuando lo corro
    Entonces imprime «16249 bytes»
    Pero el archivo pesa 16 273 bytes, porque cuenta caracteres antes de strip() y no bytes
    Y lo registran "prereg/R0-revision-plan-externo.md" y "experiments/R0/RESULTADOS.md", sin recibo propio en evidence/R0/
    # Observación vista antes de registrar R0, no hipótesis.
