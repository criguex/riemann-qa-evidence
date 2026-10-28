# Prueba B · Cómo es el error de la tabla de Odlyzko

Registrado el 2026-10-28, después de la prueba A y antes de correr B. **Declaración:** la prueba A ya mostró que la mayor diferencia es 2,998·10⁻⁹ (más que el redondeo a 9 decimales, 5·10⁻¹⁰). Las predicciones de abajo se escriben sabiendo eso; B es una medición, no una confirmación a ciegas.

## Entradas fijadas

- Las mismas de la prueba A: `zeros1.gz` (SHA-256 `0d17d50f…bad0`), python-flint 0.6.0, 64 bits.
- Diferencia por cero: dₙ = γₙ(tabla) − punto medio de FLINT, para n = 1…100 000. Se guarda la lista completa.

## Hipótesis (predicciones)

- **H1 · sin sesgo.** La media de dₙ está entre −1·10⁻¹⁰ y +1·10⁻¹⁰.
- **H2 · más que redondeo.** La fracción de ceros con |dₙ| > 5·10⁻¹⁰ + radio es mayor que 0 y menor que 50 %.
- **H3 · el error crece con la altura.** La correlación de Spearman entre n y |dₙ| es mayor que 0,1.

## Control

- **C1 · tabla perfecta.** Se construye una tabla sintética redondeando a 9 decimales los propios valores de FLINT. Con ella, la fracción de |dₙ| > 5·10⁻¹⁰ + radio debe ser 0 y la media debe estar entre −1·10⁻¹⁰ y +1·10⁻¹⁰. Si no, la medición está mal hecha y B se declara inválida.

## Qué se hace con el resultado

Cada hipótesis se reporta como se cumple o no se cumple, sin cambiar umbrales. Si H1 no se cumple (hay sesgo) o H3 sí (el error crece), se registra como observación sobre la tabla, no como error de Odlyzko: la tabla declara una precisión de 3·10⁻⁹ y la prueba A mostró que la cumple.

## Qué NO dice

Nada sobre la hipótesis de Riemann. Solo describe cómo se distribuye el error de una tabla pública dentro de la precisión que ella misma declara.
