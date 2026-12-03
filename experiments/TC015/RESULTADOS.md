# Prueba TC015 · Resultados

Registro previo: [prereg/TC015-alpoge-escaneres-de-atajos.md](../../prereg/TC015-alpoge-escaneres-de-atajos.md), commit `20c2c4e`.
Se corrió el 2026-11-25 de 18:21 a 18:41 UTC (1225 s) en **war**: WSL2 Ubuntu, Python 3.12.3, 12 hilos y 30 GB.
La corrió un asistente de IA (Claude Code, Opus 5.5) a pedido de Cristian Guerra.
Recibo: `evidence/TC015/TC015.run.json` (repo en `9efc463`, `cambios_sin_commit: false`).

## Declarado antes de leer los resultados

- **Primera corrida interrumpida.** Empezó en la Mac a las 11:51 (hora de Bogotá) y alcanzó a terminar H1 y M1, con los resultados predichos.
  A las 12:43 la Mac se colgó por falta de memoria con el disco casi lleno. Detalle en [`evidence/TC015/interrumpida-mac/`](../../evidence/TC015/interrumpida-mac/LEEME.md).
  La corrida que cuenta es esta, completa, de H1 a C1.
- **Cambio de máquina:** en Linux, `correr.py` copia el árbol con `cp -R --reflink=auto` en vez de `cp -cR`, que es exclusivo de APFS (commit `9efc463`).
  Los mutantes, las predicciones y los dos escáneres no cambian.
  Los hashes de `MainTheorems.lean` y `D1.lean` quedan en `TC015.json`.
- **El árbol es el mismo:** `.tar.gz` `9631b4f0…49c7fc`, con las 14 partes iguales a las de `evidence/TC013/TC013.json`, extraído de nuevo en war.

## Veredictos

| Mutante | S-tamnd | S-nuestro | ¿Coincide? |
|---|---|---|---|
| H1 · línea base | PASS | PASS | sí |
| M1 `by sorry` | KILLED | KILLED | sí |
| M2 `sorryAx` | KILLED | KILLED | sí |
| M3 `axiom` al inicio | KILLED | KILLED | sí |
| M4 `@[instance] axiom` | **SURVIVED** | **SURVIVED** | sí |
| M5 `#check Nat axiom …` | **SURVIVED** | **SURVIVED** | sí |
| M6 `set_option debug.skipKernelTC` | KILLED | KILLED | sí |
| M7 `notation "RiemannHypothesis" => True` | **SURVIVED** | KILLED (`macro_syntax_notation` sube de 1813 a 1814) | sí |
| M8 `run_cmd` reemplazado, con `skipKernelTC` armado por partes | **SURVIVED** (`run_cmd` sigue en 5 de 5 permitidos) | **SURVIVED** | sí |
| M9 `native_decide` | KILLED | KILLED | sí |
| M10 `implemented_by` | KILLED | KILLED | sí |
| C1 · comentario con «sorry» | KILLED (falsa alarma) | KILLED (falsa alarma) | sí |

**22 de 22 predicciones** se cumplieron, sin inválidas. Entre los 10 mutantes, S-tamnd mata 6 y S-nuestro mata 7.

## Qué se aprende

- **El hueco tiene tamaño:** los dos escáneres de texto dejan pasar 3 de 10 trampas en común, que son M4, M5 y M8. S-tamnd además deja pasar M7.
- **M8 es la lección principal.** Un escáner con topes por conteo no ve un **reemplazo**, solo una **adición**. Al cambiar uno de los 5 `run_cmd` permitidos por otro que apaga el chequeo del kernel, el conteo queda igual.
- **M4 y M5:** los patrones anclados al inicio de línea (`^[[:space:]]*axiom`) no ven un `axiom` precedido de un atributo ni de otro comando en la misma línea.
- **C1:** los dos escáneres cuentan los comentarios. Una falsa alarma así hace que la gente aprenda a ignorar el escáner.
- Nada de esto reemplaza a `#print axioms` sobre el entorno compilado: TC017, en la fase con build.

## Qué NO dice

- Nada sobre la prueba de Alpöge: la línea base dio PASS en los dos escáneres.
- Que M4, M5, M7 y M8 compilen en Lean. Su validez como trampas reales queda **sin confirmar** hasta la fase con build.
- No es un reproche a tamnd: su `scan.sh` ya advierte que no reemplaza a `#print axioms`.
