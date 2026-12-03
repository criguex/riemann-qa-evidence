# language: es
# Registro previo: prereg/TC021-alpoge-kernel-independiente.md (commit ef41bfd)
# Scripts: experiments/TC021/ (herramientas.sh, correr.sh en war, humo_macmini.sh)
# Evidencia: todavía no hay. Plan: docs/PLAN-fase-build.md

@HU-ALP-14 @alpoge @war
Característica: Kernels que no compilaron la prueba de Alpöge la aceptan, y rechazan un export mutado
  Como revisor de la prueba de Alpöge
  Quiero exportar el cierre de los 5 teoremas de Main y reproducirlo en nanoda, lean4lean y el kernel de Lean
  Para no depender solo del kernel que la compiló

  Antecedentes:
    Dado lean4export "v4.33.0", lean4lean "arena-v4.33.0" y nanoda "0da9f98", con Lean "v4.33.1" (no hay versión para v4.33.1)
    Y que solo nanoda es independiente del kernel de Lean: lean4lean está derivado de él y usa el mismo parser del export
    Y que con-leche y con-ron no se usan aquí: vienen con versiones posteriores de Lean

  @CA-ALP14.1 @TC021 @pendiente
  Escenario: Los tres revisores rechazan el fixture mutado
    Dado el export de "target : 0 = 0" y "wrong : True"
    Cuando le cambio a "target" el valor por el de "wrong" con mutate_export.py
    Entonces nanoda, lean4lean y el kernel de Lean aceptan la base y rechazan el mutante (0,95)

  @CA-ALP14.2 @TC021 @pendiente
  Escenario: Los tres revisores rechazan el export real mutado
    Cuando le cambio a "riemannHypothesis" el valor por el de "LFunction_ne_zero_of_half_lt_re" en el export de Main
    Entonces los tres lo rechazan con un error de tipo en "riemannHypothesis" (0,9)
    Pero un revisor que acepte el mutante no cuenta como aceptación de la base

  @CA-ALP14.3 @TC021 @pendiente
  Esquema del escenario: Cada revisor acepta el cierre de los 5 teoremas
    Cuando paso el export por "<revisor>"
    Entonces lo acepta (<confianza>)
    Pero rechazar no es refutar: un rechazo se investiga antes de concluir

    Ejemplos:
      | revisor                                    | confianza |
      | nanoda, con los axiomas impresos           | 0,75      |
      | lean4lean --import                         | 0,65      |
      | kernel de Lean desde el export             | 0,8       |

  @CA-ALP14.4 @TC021 @pendiente
  Escenario: leanchecker --fresh acepta Main
    Cuando corro "leanchecker --fresh Main" sobre los .olean de B1
    Entonces sale con 0 (0,75)

  @CA-ALP14.5 @TC021 @pendiente
  Escenario: Se mide el costo y el tamaño
    Cuando termina cada paso
    Entonces publico el tamaño del export, las declaraciones que cuenta cada revisor, el tiempo y la RAM
    Y ningún revisor muere por falta de memoria en los 30 GB de WSL (0,6)
