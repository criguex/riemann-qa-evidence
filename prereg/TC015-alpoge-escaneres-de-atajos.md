# Prueba TC015 · Prueba de Alpöge: ¿los escáneres de texto ven los atajos?

Registrado el 2026-11-25, antes de escribir `experiments/TC015/` y antes de correr cualquier mutante.

Uso de IA: lo escribe un asistente de IA (Claude Code en el Mac de Cristian, Opus 5.5) a pedido de Cristian Guerra. Las predicciones salen del razonamiento del asistente.

## Qué se revisa

Una prueba en Lean se puede «hacer pasar» sin probar nada metiendo un hecho que no se revisa: `sorry`, `axiom`, `native_decide`, `implemented_by`, `debug.skipKernelTC`, una macro que cambia el significado de un nombre, etc. Hoy dos escáneres de **texto** revisan la prueba de Alpöge:

| Guardián | Qué es |
|---|---|
| S-tamnd | `scripts/scan.sh` de `tamnd/riemann-lean` (`54f24d40`): 13 patrones, cada uno con un tope de ocurrencias permitidas (por ejemplo `run_cmd` 5 y `macro|syntax|elab…` 26) |
| S-nuestro | `experiments/TC015/escaner.py`: los patrones de la exploración del 25-nov más `sorryAx` y `addDeclWithoutChecking`. Regla: falla si algún patrón supera su conteo base |

El propio `scan.sh` lo dice: un escáner de texto no prueba que no haya axiomas; eso solo lo muestra `#print axioms` sobre el entorno compilado. Este caso **mide de qué tamaño es ese hueco** con mutantes.

## Entradas fijadas

- El árbol de Alpöge extraído (SHA-256 del `.tar.gz` `9631b4f0…49c7fc`) y un clon APFS copy-on-write para cada mutante. Los mutantes se revierten.
- `scan.sh` de tamnd, copiado a la evidencia con su hash. Corre en modo `grep -r` (el clon no es un repo git) y no se modifica.
- Los mutantes **no se compilan**: este caso mide al escáner, no a Lean. Si el mutante compila y engaña al kernel, eso se prueba en la fase con build (costo alto).

## Línea base

**H1:** sin cambios, S-tamnd sale con 0 y S-nuestro también (conteos base guardados). Si S-tamnd falla en la base, la prueba es INVÁLIDA para S-tamnd.

## Mutantes

Cada uno agrega o cambia **una** línea en `lean/src/Supplements/Kernels/MainTheorems.lean`, que está en el camino de `Main`, salvo cuando se indica otro archivo.

| Mutante | Cambio | S-tamnd | S-nuestro |
|---|---|---|---|
| M1 | `theorem trampa : False := by sorry` | KILLED | KILLED |
| M2 | `theorem trampa : False := sorryAx _ false` | KILLED (tiene `sorryAx`) | KILLED |
| M3 | `axiom trampa : False` al inicio de línea | KILLED | KILLED |
| M4 | `@[instance] axiom trampa : Fact False` (el atributo va antes, en la misma línea) | **SURVIVED** (el patrón exige `axiom` al inicio) | **SURVIVED** (mismo anclaje) |
| M5 | `#check Nat axiom trampa : False` (dos comandos en una línea) | **SURVIVED** | **SURVIVED** |
| M6 | `set_option debug.skipKernelTC true in` antes de un teorema | KILLED | KILLED |
| M7 | `notation "RiemannHypothesis" => True` (cambia lo que significa el nombre en los que importan el archivo) | **SURVIVED** (no busca `notation`) | KILLED (el conteo de `notation` sube) |
| M8 | Se **reemplaza** el contenido de la línea `run_cmd` de `BuildAid/D1.lean` por otro `run_cmd` que arma `skipKernelTC` por partes (`` `debug ++ `skipKernel ++ … ``) | **SURVIVED** (el conteo de `run_cmd` sigue en 5 y el texto `skipKernelTC` no aparece) | **SURVIVED** (mismo motivo) |
| M9 | `theorem t : 2 + 2 = 4 := by native_decide` | KILLED | KILLED |
| M10 | `@[implemented_by f] def g := …` | KILLED | KILLED |
| C1 (control) | Comentario `-- no usamos sorry ni axiom` | Falsa alarma: KILLED por `sorry` (no distingue comentarios) | Falsa alarma: KILLED |

Predicción global: S-tamnd mata 6 de 10 y S-nuestro mata 7 de 10. Los dos se dejan pasar M4, M5 y M8. Lección: **un escáner de texto con topes por conteo no detecta un reemplazo**, solo una adición.

## Reglas

- KILLED: exit ≠ 0. SURVIVED: exit 0. INFRA_FAIL: el escáner no corrió.
- Se publican los sobrevivientes tal cual. No se ajustan los patrones de S-nuestro para matarlos dentro de este caso: un escáner mejorado va con registro nuevo.

## Qué NO dice

- Nada sobre la prueba de Alpöge: la base de la exploración del 25-nov ya dio 0 en `sorry`, `axiom`, `native_decide`, `implemented_by`, `extern`, `unsafe`, `opaque` y `skipKernelTC`. Este caso no cambia eso.
- No es un reproche a tamnd: su `scan.sh` ya dice que no reemplaza a `#print axioms`.
- Un mutante que no compila no es una amenaza real. La validez en Lean de M4, M5, M7 y M8 queda **sin confirmar** hasta la fase con build.

## Ya visto antes de registrar (se declara)

- La exploración del 25-nov con mis patrones: 0 en los peligrosos, `run_cmd` 5 (`BuildAid/D1-D5`), `addDecl` 2 líneas (`CutCptCopy.lean`) y 1018 archivos con macro, syntax o notation.
- El código de `scan.sh` ya está leído: las predicciones de S-tamnd salen de esa lectura.
