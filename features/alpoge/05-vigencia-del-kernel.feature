# language: es
# Registro previo: prereg/TC016-alpoge-vigencia-del-kernel.md (commit be3942f)
# Resultados: experiments/TC016/RESULTADOS.md
# Evidencia: evidence/TC016/

@HU-ALP-4 @alpoge
Característica: El kernel de Lean que aceptó la prueba de Alpöge trae los parches de solidez conocidos
  Como revisor de la prueba de Alpöge
  Quiero comparar el árbol de src/kernel de Lean entre versiones
  Para saber si el kernel que aceptó la prueba (v4.33.1) tenía algún hueco ya corregido

  Antecedentes:
    Dado la API pública de GitHub para leanprover/lean4, consultada con gh desde el MacBook Pro de Cristian
    Y el recibo "evidence/TC016/TC016.run.json" dice "cambios_sin_commit: true" por la evidencia de TC013; correr.sh sí estaba commiteado

  @CA-ALP4.1 @TC016 @cumple
  Esquema del escenario: v4.33.1 y v4.34.x tienen el mismo kernel
    Cuando leo el árbol de src/kernel de la etiqueta "<etiqueta>"
    Entonces empieza por "<árbol>"
    Y la evidencia queda en "evidence/TC016/TC016.out"
    Pero esto no dice que el kernel v4.33.1 no tenga errores: solo que tiene los parches conocidos hasta v4.36.0

    Ejemplos:
      | etiqueta                       | árbol    |
      | H1 · v4.33.1 (la de Alpöge)     | 636837af |
      | H2 · v4.34.0                    | 636837af |
      | H2 · v4.34.1                    | 636837af |

  @CA-ALP4.2 @TC016 @cumple
  Escenario: El método ve la diferencia entre v4.33.0 y v4.33.1
    Dado el control C1
    Cuando comparo el árbol de src/kernel de v4.33.0 con el de v4.33.1
    Entonces son distintos: "2de8c537…" frente a "636837af…"
    Y el método sí ve los parches
    Y la evidencia queda en "evidence/TC016/TC016.out"
    Pero no dice nada de los kernels independientes (nanoda, con-leche, con-ron)

  @CA-ALP4.3 @TC016 @medición
  Esquema del escenario: Tres cambios al kernel después de v4.33.1, ninguno de solidez según su título
    Dado el commit "<commit>" del <fecha>
    Cuando leo su título: "<título>"
    Entonces lo clasifico como "<clase>"
    Y la evidencia queda en "evidence/TC016/TC016.out"
    Pero la clasificación sale del título, no de leer el diff: queda sin confirmar

    Ejemplos:
      | commit   | fecha      | título                                                                          | clase                                                              |
      | 8af42c4e | 2026-08-25 | fix: correct lean_kernel_diag_is_enabled declaration to match generated C (#14886) | una declaración de C                                       |
      | 2a7175c7 | 2026-08-28 | feat: remove deprecated in-kernel native reduction (#14953)                     | quitar la reducción nativa del kernel: riesgo para la fase con build |
      | f03441b0 | 2026-09-22 | chore: remove unreachable C++ code (#15268)                                     | quitar código muerto                                               |
