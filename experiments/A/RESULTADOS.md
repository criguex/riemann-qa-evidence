# Prueba A · Resultados

Registro previo: [prereg/A-odlyzko-zeros1.md](../../prereg/A-odlyzko-zeros1.md), commit `8e9e56a`, hecho antes de descargar la tabla y de correr.
Ejecutada el 2026-10-28 en un Mac (Apple Silicon), Python 3.9.6, python-flint 0.6.0, precisión 64 bits. Corrió un asistente de IA (Claude) bajo la dirección de Cristian Guerra.

## Entradas

- `zeros1.gz` de Odlyzko: SHA-256 `0d17d50f8b2a8bd128219ea03c8bce55d7d947ec8f27d7f56f30973c2e91bad0`, igual al registrado. 100 000 líneas.
- Comparador: [comparar.py](comparar.py), hash en `evidence/A/comparar.py.sha256`.

## Hipótesis

| | Predicción | Observado | Veredicto |
|---|---|---|---|
| H1 | Los 100 000 valores a ≤ 3·10⁻⁹ + radio de la bola de FLINT | 0 fallos; mayor diferencia 2,998·10⁻⁹ | ✓ se cumple |
| H2 | `zeta_nzeros(74921)` = 100 000 | `100000.000000000000` | ✓ se cumple |
| H3 | 100 000 líneas estrictamente crecientes | 100 000, crecientes | ✓ se cumple |

## Controles

| | Qué se rompió | Predicción | Observado | Veredicto |
|---|---|---|---|---|
| C1 | Un solo valor alterado en 10⁻⁶ (índice 81 009, semilla 20261028) | Falla solo en ese índice | 1 fallo, en el índice 81 009 | ✓ el comparador lo detecta |
| C2 | Índices corridos en uno (sin la primera línea) | Falla masiva | 99 999 de 99 999 fallan; diferencia máxima 6,89 | ✓ el comparador lo detecta |
| C3 | Tolerancia de 10⁻¹², por debajo del redondeo de la tabla | Falla la mayoría | 99 465 de 100 000 fallan | ✓ el comparador mide lo que creemos |

Los tres controles fallaron como estaba previsto, así que el comparador no está dormido. Códigos de salida: real 0, C1 1, C2 1, C3 1 (`evidence/A/codigos.txt`). Cada corrida tardó unos 10 minutos.

## Observación (no prevista, se registra sin interpretar)

La mayor diferencia entre la tabla y FLINT es 2,998·10⁻⁹, muy cerca del margen de 3·10⁻⁹ que se fijó a partir de la precisión que declara Odlyzko. Con 9 decimales el redondeo solo explicaría 5·10⁻¹⁰. No es un fallo, porque cumple lo registrado, pero sugiere que algunos valores de la tabla tienen un error real del orden de lo que la tabla declara. Una prueba siguiente puede medir la distribución completa de las diferencias, con su predicción escrita antes.

## Qué dice y qué no dice

- **Dice:** la tabla pública de Odlyzko con los primeros 100 000 ceros coincide con un cálculo independiente y riguroso (FLINT, aritmética de bolas) dentro de la precisión declarada, y hay exactamente 100 000 ceros hasta t = 74 921. El comparador detecta un error de 10⁻⁶ en un solo valor.
- **No dice:** nada sobre la hipótesis de Riemann. Que estos ceros estén en la recta crítica ya se sabía; aquí solo se comprueba que una tabla publicada y una herramienta independiente coinciden. Tampoco es una reproducción por otra persona: la corrió su autor con ayuda de IA.
