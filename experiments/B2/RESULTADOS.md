# Prueba B2 · Resultados

Registro previo: [prereg/B2-error-de-la-tabla-decimal.md](../../prereg/B2-error-de-la-tabla-decimal.md), commit `90ad8ca`, escrito después de que B se declarara inválida y antes de correr B2 (declara que ya se habían visto los datos de B). Ejecutada el 2026-10-28 en un Mac (Apple Silicon), python-flint 0.6.0, `decimal` con 40 cifras. Corrió un asistente de IA (Claude) bajo la dirección de Cristian Guerra, con `tools/evidencia.py` (evidencia en `evidence/B2/`).

## Control

| Control | Predicción | Observado | Veredicto |
|---|---|---|---|
| C1 · tabla perfecta (FLINT redondeado a 9 decimales en `Decimal`) | 0 casos por encima de 5·10⁻¹⁰ + radio; media entre ±10⁻¹⁰ | 0 casos; máximo 4,99989·10⁻¹⁰; media 1,6·10⁻¹² | ✓ la medición es válida |

## Hipótesis

| | Predicción | Observado | Veredicto |
|---|---|---|---|
| H1 · sin sesgo | media de dₙ entre ±10⁻¹⁰ | 2,5·10⁻¹² | ✓ se cumple |
| H2 · más que redondeo | fracción con \|dₙ\| > 5·10⁻¹⁰ + radio entre 0 y 50 % | 22 955 de 100 000 (23,0 %) | ✓ se cumple |
| H3 · el error crece con la altura | Spearman(n, \|dₙ\|) > 0,1 | 0,015 | ✗ no se cumple |

Mayor diferencia: 2,99311·10⁻⁹ (en flotante, la prueba A había medido 2,998·10⁻⁹; la diferencia es el error de la coma flotante que invalidó B). Radio máximo de las bolas de FLINT: 7,3·10⁻¹⁵, despreciable frente a las diferencias.

## Observaciones no previstas (sin interpretar)

- La diferencia media en valor absoluto es de unos 4,9·10⁻¹⁰ en casi todos los deciles de altura (4,3·10⁻¹⁰ en el primero), frente a 2,5·10⁻¹⁰ de la tabla perfecta: el error típico de la tabla es del orden del doble del que dejaría el solo redondeo, y es casi igual a lo largo de los 100 000 ceros.
- Que el error no crezca con la altura (H3) no estaba previsto.

## Qué dice y qué no dice

- **Dice:** la tabla `zeros1` de Odlyzko no tiene sesgo, cumple la precisión que declara (3·10⁻⁹) y en el 23 % de los ceros su error supera lo que explicaría el redondeo a 9 decimales; ese error no crece con la altura en este rango. Quien use la tabla como exacta a 9 decimales debe saberlo.
- **No dice:** nada sobre la hipótesis de Riemann, ni que la tabla esté mal (cumple lo que declara). Tampoco explica de dónde sale el error extra. No es una reproducción independiente.
