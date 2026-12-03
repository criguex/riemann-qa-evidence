# TC021-c3 (TC019-c) · Resultados (en curso): con-leche confirma que `Main` demuestra exactamente los 5 enunciados del desafío

Registro previo: [prereg/TC021-c3-con-leche-comparar.md](../../prereg/TC021-c3-con-leche-comparar.md) (commit `4a33557`, antes de correr). [Read in English](RESULTADOS-c3.en.md).

Uso de IA: lo diseñó, lo escribió y lo corrió un asistente de IA (Claude Code, Opus 5.5, en la MacBook de Cristian, con ssh a war) a pedido de Cristian Guerra. **No es una reproducción independiente.**

**Estado: en curso.** Datos leídos por ssh en war mientras CM1 sigue corriendo; el recibo y los archivos llegan al repo cuando termine.

## Dónde y con qué corre

war (WSL2, 12 hilos, `memory=40GB`, `swap=64GB` en C:, 52 GB libres al empezar), desde el 2026-12-03 a las 04:10:43 UTC, tarea programada `AlpogeTC021c3` → `experiments/TC021-c/lanzar_war_c.sh` → `correr_c.sh`, commit `4a33557`. `read_ahead_kb` de `/dev/sdd` en 128; ADN deshabilitada. con-leche `f619b39` (Lean v4.36.0) sobre la build B1-b (Lean v4.33.1).

## Resultados hasta ahora

| Id | Predicción | Observado | ¿Coincide? |
|---|---|---|---|
| K1 | 0 y 1 (0,85) | 0 y 1 | Sí |
| **CMP** | **0 (0,55)** | **0:** «accepted 750231 declarations, 5 axioms justified by the solution Main (2660201 declarations accepted) (--verified)», y una línea «theorem … justified by the solution» para cada uno de los 5 teoremas. 54 min 40 s, 27,7 GiB de pico (`/usr/bin/time`: 29 040 836 KB) | **Sí** |
| R | El freno no lo para (0,6) | No lo paró: C: bajó de 52 a unos 30 GB libres; swap hasta 14,7 GB | Sí |
| CM1 | 1 (0,85) | En curso | — |

- Cómo se lee: con `--compare`, con-leche revisa el desafío (`Supplements.QA.Desafio`, que tiene los 5 enunciados copiados de `Statements.lean` con `sorry`) y la solución (`Main`) por separado, trata los 5 teoremas del desafío como lo que hay que justificar, y comprueba que la solución tenga teoremas con el mismo nombre y **el mismo tipo**, revisados de punta a punta. 750 231 declaraciones del lado del desafío y 2 660 201 del lado de la solución.
- En el registro no hay líneas de aviso ni de declinación (las que contienen «warn» o «unsupported» son nombres de Lean, como `Lean.Macro.throwUnsupported`).

## Qué dice y qué no

- **Dice:** un revisor distinto del kernel de Lean confirma que `Main` demuestra **exactamente** los 5 enunciados de `Statements.lean` (la hipótesis de Riemann y sus cuatro compañeros), sin cambiar ningún tipo. Es la pregunta que Comparator no pudo contestar en war (TC019-b2).
- **No dice:** que la matemática de Alpöge esté bien, que con-leche no tenga errores, ni que el enunciado de `Statements.lean` sea la hipótesis de Riemann (eso lo comprobaron TC018 y TC023). CM1, el control con un enunciado cambiado, todavía no terminó: hasta que rechace, no está probado en esta corrida que `--compare` note un cambio. Lo corrió una IA en la máquina del autor del repositorio.
