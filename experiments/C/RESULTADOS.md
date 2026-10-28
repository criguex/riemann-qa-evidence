# Prueba C · Resultados

Registro previo: [prereg/C-mutar-el-contador.md](../../prereg/C-mutar-el-contador.md), commit `342b44d`, hecho antes de escribir el contador.
Ejecutada el 2026-10-28 en un Mac (Apple Silicon), python-flint 0.6.0. Corrió un asistente de IA (Claude) bajo la dirección de Cristian Guerra. Cada corrida pasó por `tools/evidencia.py`; la evidencia está en `evidence/C/` (`<id>.run.json`, `.out`, `.err`, `.json`).

**Declaración:** durante el desarrollo se hizo una prueba de humo del contador sin mutar a T = 100 (29 ceros, coincidió con los tres conteos). No forma parte de los resultados; la prueba registrada es a T = 1000.

## Línea base

| | Contador | FLINT riguroso | Tabla de Odlyzko | Indeterminados | Guardias |
|---|---|---|---|---|---|
| Sin mutar | 649 | 649 | 649 | 0 | ✓ los cuatro pasan |

## Mutantes

| Mutante | Qué se rompió | Predicción | Observado | Guardias que fallaron | Veredicto |
|---|---|---|---|---|---|
| M1 | Z(t) × −1 | SURVIVED | 649 cambios de signo | ninguno | ✓ **SURVIVED, como se predijo** (mutante equivalente) |
| M2 | se salta el intervalo de Gram del cero 100 | KILLED por K1, K2, K4 | 648 | K1, K2, K4 | ✓ KILLED |
| M3 | precisión de 6 bits | KILLED por K3 | 1 cambio, 5 896 evaluaciones indeterminadas | K1, K2, K3, K4 | ✓ KILLED |
| M4 | θ(t) con log(2π) | KILLED por K1 o K2 | 738 | K1, K2, K4 | ✓ KILLED |
| M5 | solo puntos de Gram (k = 1) | KILLED por K1 | 605 | K1, K2, K4 | ✓ KILLED |

6 de 6 resultados coinciden con lo registrado. Puntaje WAR: 4 de 5 mutantes muertos; el sobreviviente es el equivalente que se predijo.

## Observaciones no previstas (se registran sin interpretar)

- **M5:** contar solo en los puntos de Gram pierde 44 de los 649 ceros por debajo de T = 1000. La cifra de cuántos se pierden no estaba en el registro; solo se predijo que se perderían.
- **M3:** con 6 bits casi todas las evaluaciones quedaron indeterminadas (5 896) en vez de dar signos falsos: la aritmética de bolas avisa en lugar de mentir. Por eso K3 lo detecta.
- **M1:** el sobreviviente muestra un límite real de estos guardias: todos miran dónde están los ceros, ninguno mira el valor de Z. Un error que no mueve los ceros no se puede ver así; haría falta un guardia que compare Z(t) contra un valor de referencia.

## Qué dice y qué no dice

- **Dice:** los cuatro guardias detectan cuatro de cinco errores sembrados en un contador de ceros, y el que no detectan es uno que no cambia el resultado que vigilan.
- **No dice:** nada sobre la hipótesis de Riemann. FLINT es herramienta y guardia a la vez (K1): un error compartido por FLINT no se vería aquí. No es una reproducción independiente.
