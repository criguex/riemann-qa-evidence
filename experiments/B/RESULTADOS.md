# Prueba B · Resultados: INVÁLIDA

Registro previo: [prereg/B-error-de-la-tabla.md](../../prereg/B-error-de-la-tabla.md), commit `342b44d`. Ejecutada el 2026-10-28 por un asistente de IA (Claude) bajo la dirección de Cristian Guerra, con `tools/evidencia.py` (evidencia en `evidence/B/`).

## Veredicto: la prueba no vale

El registro decía: «Con la tabla perfecta, la fracción de |dₙ| > 5·10⁻¹⁰ + radio debe ser 0 … Si no, la medición está mal hecha y B se declara inválida».

| Control | Predicción | Observado |
|---|---|---|
| C1 · tabla perfecta (FLINT redondeado a 9 decimales) | 0 casos por encima de 5·10⁻¹⁰ + radio | **156 de 100 000** (máximo 5,020·10⁻¹⁰) |

El control falló, así que B se declara inválida y sus hipótesis no se interpretan.

## Causa (encontrada después, se registra como tal)

La medición usó números de coma flotante de 64 bits. Para valores entre 65 536 y 131 072 la separación entre dos flotantes es 2⁻³⁶ ≈ 1,5·10⁻¹¹, así que redondear a 9 decimales y restar en flotante puede dar hasta unos 10⁻¹¹ más que el redondeo exacto. El umbral 5·10⁻¹⁰ + radio no lo contemplaba. Error nuestro de diseño, no de la tabla ni de FLINT.

## Lo que se midió (solo como registro, no como resultado)

Tabla real: media 2,5·10⁻¹², máximo 2,998·10⁻⁹, 23 005 casos (23 %) por encima de 5·10⁻¹⁰ + radio, Spearman(n, |d|) = 0,015. Tabla perfecta: media 1,5·10⁻¹², máximo 5,02·10⁻¹⁰, Spearman −0,0009. Estos números quedan en `evidence/B/` pero no sostienen ninguna conclusión mientras el control no pase.

## Qué sigue

La prueba B2 repite la medición con aritmética decimal exacta. Su registro previo se escribe y se commitea antes de correrla, y declara que ya se vieron estos datos.
