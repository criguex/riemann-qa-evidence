# Prueba TC022a-y · Exploratoria: ¿el número de hilos de `lean` explica las diferencias de TC022a?

Registrado el 2026-11-25, después de ver TC022a y TC022a-x, antes de correr esto. Exploratoria.

Uso de IA: lo diseña y lo corre un asistente de IA (Claude Code, Opus 5.5, como subagente) a pedido de Cristian Guerra. **No es una reproducción independiente.**

## Lo que ya vi (se declara)

- TC022a: 10 `.olean.private` (y 11 `.ilean`) de la caché difieren de los que compila la Mac mini. Los lemas auxiliares privados (`_simp_1_N`, `_abel_1_N`) salen con otra numeración y B tiene 6 de más.
- TC022a-x y TC022a-x-b: en la Mac mini, 6 repeticiones de cada uno de los 11 módulos dan siempre lo mismo que B, nunca lo de A. El build es determinista **en esta máquina** con los hilos por defecto (10).

## Qué se hace

Los mismos 11 módulos, una vez cada uno, con `LEAN_NUM_THREADS` = 1, 2, 4, 16 y 64 (`experiments/TC022a/reelaborar_hilos.py`, copia de `reelaborar.py` que solo agrega esa variable). Se compara cada salida con A (caché) y con B.

## Predicciones

| Id | Qué | Predicción | Confianza |
|---|---|---|---|
| Y1 | ¿Algún número de hilos cambia el `.olean.private` de algún módulo respecto de B? | Sí | 0,55 |
| Y2 | ¿Algún número de hilos reproduce el `.olean.private` de A (la caché) en algún módulo? | Sí | 0,45 |
| Y3 | `.olean` público | Igual a A y B en todos los casos | 0,9 |

## Qué NO dice

- Si Y2 sale, dice que la diferencia **puede** venir de los hilos, no que el CI de Mathlib haya usado ese número. Si no sale, no descarta la plataforma (Linux x86_64) ni otra cosa del CI.
- Nada sobre la prueba de Alpöge.
