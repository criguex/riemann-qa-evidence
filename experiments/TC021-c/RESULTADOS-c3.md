# TC021-c3 (TC019-c) · Resultados: con-leche confirma que `Main` demuestra exactamente los 5 enunciados del desafío

Registro previo: [prereg/TC021-c3-con-leche-comparar.md](../../prereg/TC021-c3-con-leche-comparar.md) (commit `4a33557`, antes de correr). [Read in English](RESULTADOS-c3.en.md).

Uso de IA: lo diseñó, lo escribió y lo corrió un asistente de IA (Claude Code, Opus 5.5, en la MacBook de Cristian, con ssh a war) a pedido de Cristian Guerra. **No es una reproducción independiente.**

**Estado: terminada, 4 de 4 como se predijo.** Recibo `evidence/TC021-c3/TC021-c3.run.json` (código 0, 6 595 s, sin resultados faltantes) y `TC021-c3.json` (`corrida_valida`: true; 4 de 4 coinciden; la limpieza salió con 0). Ver [`evidence/TC021-c3/LEEME.md`](../../evidence/TC021-c3/LEEME.md).

## Dónde y con qué corre

war (WSL2, 12 hilos, `memory=40GB`, `swap=64GB` en C:, 52 GB libres al empezar), 2026-12-03 de 04:10:43 a 06:00:39 UTC, tarea programada `AlpogeTC021c3` → `experiments/TC021-c/lanzar_war_c.sh` → `correr_c.sh`, commit `4a33557`. `read_ahead_kb` de `/dev/sdd` en 128; ADN deshabilitada. con-leche `f619b39` (Lean v4.36.0) sobre la build B1-b (Lean v4.33.1).

## Resultados frente al registro

| Id | Predicción | Observado | ¿Coincide? |
|---|---|---|---|
| K1 | 0 y 1 (0,85) | 0 y 1 | Sí |
| **CMP** | **0 (0,55)** | **0:** «accepted 750231 declarations, 5 axioms justified by the solution Main (2660201 declarations accepted) (--verified)», y una línea «theorem … justified by the solution» para cada uno de los 5 teoremas. 54 min 40 s, 27,7 GiB de pico (`/usr/bin/time`: 29 040 836 KB) | **Sí** |
| R | El freno no lo para (0,6) | No lo paró: C: nunca bajó de 18 GB libres; swap hasta 15,8 GB | Sí |
| CM1 | 1 (0,85) | **1:** «invalid: axiom riemannZeta_eq_zero_re is not justified by the solution: its type reads RiemannZetaZerosOnLine, which the solution does not declare alike». 50 min 39 s, 26,6 GiB de pico | **Sí** |

- Cómo se lee: con `--compare`, con-leche revisa el desafío (`Supplements.QA.Desafio`, que tiene los 5 enunciados copiados de `Statements.lean` con `sorry`) y la solución (`Main`) por separado, trata los 5 teoremas del desafío como lo que hay que justificar, y comprueba que la solución tenga teoremas con el mismo nombre y **el mismo tipo**, revisados de punta a punta. 750 231 declaraciones del lado del desafío y 2 660 201 del lado de la solución.
- En el registro no hay líneas de aviso ni de declinación (las que contienen «warn» o «unsupported» son nombres de Lean, como `Lean.Macro.throwUnsupported`).

- **CM1** usa el mutante M1 de TC019: en el desafío, `RiemannZetaZerosOnLine` dice `1 / 3` donde el original dice `1 / 2`. con-leche nota que el tipo del teorema `riemannZeta_eq_zero_re` del desafío ya no coincide con el de `Main` y lo rechaza. Es el control: muestra que `--compare` sí nota un cambio de un símbolo en el enunciado.

## Qué dice y qué no

- **Dice:** un revisor distinto del kernel de Lean confirma que `Main` demuestra **exactamente** los 5 enunciados de `Statements.lean` (la hipótesis de Riemann y sus cuatro compañeros), sin cambiar ningún tipo. Es la pregunta que Comparator no pudo contestar en war (TC019-b2).
- **No dice:** que la matemática de Alpöge esté bien, que con-leche no tenga errores, ni que el enunciado de `Statements.lean` sea la hipótesis de Riemann (eso lo comprobaron TC018 y TC023). Lo corrió una IA en la máquina del autor del repositorio.
