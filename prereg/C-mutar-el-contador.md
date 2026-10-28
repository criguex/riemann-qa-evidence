# Prueba C · Mutar a nuestro contador de ceros (WAR Paradigm)

Registrado el 2026-10-28, antes de escribir el contador y de correrlo.

## El verificador bajo prueba

Un contador propio (`experiments/C/contador.py`) que cuenta los ceros de ζ en la recta crítica hasta T = 1000 por cambios de signo de la función Z de Hardy, Z(t) = Re(e^{iθ(t)} ζ(1/2 + it)), con θ(t) = Im log Γ(1/4 + it/2) − (t/2) log π, evaluada con bolas de FLINT (python-flint 0.6.0) en los puntos de Gram g₋₁ … y en k = 8 subpuntos dentro de cada intervalo de Gram.

## Los guardias (lo que debe darse cuenta)

- **K1 · conteo riguroso:** el número de cambios de signo es igual a `arb.zeta_nzeros(T)` de FLINT.
- **K2 · tabla:** el número de cambios de signo es igual al número de ceros de Odlyzko `zeros1` menores que T.
- **K3 · precisión:** ninguna evaluación de Z da una bola que contenga el 0 (signo indeterminado).
- **K4 · ubicación:** cada cero de Odlyzko menor que T cae dentro de un intervalo donde el contador vio un cambio de signo.

Línea base (sin mutar): los cuatro guardias pasan. Si la línea base no pasa, C se detiene y se corrige el contador antes de mutar.

## Mutantes y predicción (una sola cosa rota en cada uno)

| Mutante | Qué se rompe | Predicción |
|---|---|---|
| M1 | Z(t) cambia de signo en todo t (se multiplica por −1) | **SURVIVED**: los ceros no se mueven; es un mutante equivalente para este contador |
| M2 | Se salta el intervalo de Gram que contiene al cero número 100 | **KILLED** por K1, K2 y K4 |
| M3 | Precisión de 6 bits en vez de 64 | **KILLED** por K3 |
| M4 | θ(t) usa log(2π) en vez de log π | **KILLED** por K1 o K2 (cambia el patrón de signos) |
| M5 | k = 1: solo se evalúa en los puntos de Gram (la "ley de Gram") | **KILLED** por K1: la ley de Gram falla antes de T = 1000 y se pierden ceros |

## Qué se hace con el resultado

Se reporta PASS (línea base) y KILLED / SURVIVED por mutante, con el guardia que lo vio. Un mutante que sobreviva sin estar previsto se publica como hallazgo (punto ciego de los guardias). Las predicciones no se cambian después de correr.

## Qué NO dice

Nada sobre la hipótesis de Riemann. Mide si los guardias de un contador de ceros detectan errores sembrados. FLINT es a la vez herramienta y guardia (K1): un error compartido por FLINT no se detectaría aquí.
