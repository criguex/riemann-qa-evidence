# Prueba B2 · El error de la tabla de Odlyzko, medido en decimal exacto

Registrado el 2026-10-28, después de que la prueba B se declarara inválida y antes de correr B2. **Declaración:** ya se vieron los datos de B (en flotante): media 2,5·10⁻¹², 23 % por encima de 5·10⁻¹⁰, Spearman 0,015. Las predicciones de abajo se escriben sabiendo eso; B2 corrige la medición, no busca confirmar.

## Qué cambia respecto de B

- FLINT guarda el punto medio de cada cero como texto decimal con 25 cifras significativas (no como flotante) y el radio de la bola.
- La tabla se lee como texto y se convierte con `decimal.Decimal` (precisión de 40 cifras). Todas las restas y comparaciones se hacen en `Decimal`.
- La tabla perfecta del control es el punto medio de FLINT redondeado a 9 decimales en `Decimal` (ROUND_HALF_EVEN).

## Hipótesis

- **H1 · sin sesgo.** La media de dₙ está entre −1·10⁻¹⁰ y +1·10⁻¹⁰.
- **H2 · más que redondeo.** La fracción de |dₙ| > 5·10⁻¹⁰ + radio es mayor que 0 y menor que 50 %.
- **H3 · el error crece con la altura.** La correlación de Spearman entre n y |dₙ| es mayor que 0,1.

## Control

- **C1 · tabla perfecta.** Fracción de |dₙ| > 5·10⁻¹⁰ + radio igual a 0, y media entre −1·10⁻¹⁰ y +1·10⁻¹⁰. Si falla, B2 es inválida.

## Qué se hace con el resultado

Igual que en B: cada hipótesis se reporta tal cual; no se cambian umbrales; si el control falla, la prueba no vale.

## Qué NO dice

Nada sobre la hipótesis de Riemann. Describe el error de una tabla pública dentro de la precisión que ella declara (3·10⁻⁹).
