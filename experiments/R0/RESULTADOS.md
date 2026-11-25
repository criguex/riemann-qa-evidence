# Prueba R0 · Resultados

Registro previo: [prereg/R0-revision-plan-externo.md](../../prereg/R0-revision-plan-externo.md), commit `1873f7f`, subido a GitHub antes de escribir el script. Script: [verificar_afirmaciones.py](verificar_afirmaciones.py), commit `1153c6a`, SHA-256 `1e1c4caf98a4403a4f47596ce09b2663a123d30d0d2fe8c090681b5d4f301b9b`.

Ejecutada el 2026-11-25 en un contenedor Linux x86_64 en la nube (Ubuntu 24.04.5, 4 vCPU), Python 3.13.18, python-flint 0.9.0 (FLINT 3.6.0), precisión 128 bits. Corrió un asistente de IA (Claude) a pedido de Cristian Guerra, con `tools/evidencia.py`; la evidencia está en `evidence/R0/` (`R0.run.json`, `R0.out`, `R0.err`, `R0.json`). Duración: 3,07 s. Código de salida: 0 (los cuatro controles respondieron).

## Declaraciones

- **Prueba de humo antes de la corrida.** Para conocer la API de python-flint se calcularon los ceros 100 y 101, el cero 100 000 y N(74 921), valores que no están en el registro. Mostró que los ceros 100 y 101 tienen parte real exacta: eso anticipaba H4 en 2 de sus 1000 casos.
- **`cambios_sin_commit: true` en el recibo.** Se debe a la carpeta `lean/`, que se estaba instalando en paralelo y todavía no estaba en git; R0 no la usa. Los archivos que R0 sí usa (script, registro, plan y tabla) estaban commiteados, y sus SHA-256 en el recibo coinciden con los commiteados.

## Hipótesis

| | Predicción registrada | Observado | Veredicto |
|---|---|---|---|
| H1 · par de Lehmer | separación entre 0,03 y 0,05; γ₆₇₀₉ a ≤ 0,0005 de 7005.0628 | γ₆₇₀₉ = 7005.0628661749205813…, γ₆₇₁₀ = 7005.1005646726467215…, separación **0,0376984977261401884** (± 6,8·10⁻²⁸); γ₆₇₀₉ está a 6,6·10⁻⁵ de 7005.0628 | ✓ se cumple. **El dato del plan (0,00018) es un defecto: la separación real es 209 veces mayor** |
| H2 · cero un millón | γ₁₀₀₀₀₀₀ entre 600 269,676 y 600 269,678; N(600 269,677) = 999 999 (confianza baja) | γ₁₀₀₀₀₀₀ = **600 269,6770124449555…**; N(600 269,677) = **999 999** (exacto) | ✓ se cumple. **El intervalo del plan (t ≤ 600 269,677) deja fuera el cero un millón por 1,24·10⁻⁵** |
| H3 · Robin | 5040 falla por más de 50 (no es igualdad); 5039, 5041 y 10⁸ cumplen; los fallos entre 2 y 5040 son los 27 de MathWorld | σ(5040) = 19 344 supera a e^γ·5040·ln ln 5040 por **106,94**; 5039 (σ = 5040), 5041 (σ = 5113) y 10⁸ (σ = 249 511 591) cumplen; los 27 fallos medidos son exactamente los de MathWorld; ningún caso indeterminado | ✓ se cumple. **En 5040 no hay «igualdad»: es una violación estricta** |
| H4 · parte real | los 1000 primeros ceros con parte real exactamente ½ | 1000 de 1000 con parte real ½ exacta (radio 0); radio máximo de la parte imaginaria 6,0·10⁻³⁶ | ✓ se cumple. **«Re(ρₙ) = 0.5 ± 2⁻¹²⁸» no describe lo que se calcula: la incertidumbre está solo en la parte imaginaria** |

## Controles

| | Qué se probó | Predicción | Observado | Veredicto |
|---|---|---|---|---|
| C1 | comparador de H1 con separaciones sintéticas | 0,00018 → «plan correcto»; 0,0379 → «defecto» | igual | ✓ responde |
| C2 | detector de H4 con bolas sintéticas | 0,5 ± 2⁻¹²⁸ → «no exacta»; 0,5 → «exacta» | igual | ✓ responde |
| C3 | comparador de H3 con la constante mutada | e^γ → 1,70: al menos un fallo en 5041–100 000; e^γ → 2,0: 5040 deja de fallar | 12 fallos (el primero en 7560); 5040 cumple | ✓ responde |
| C4 | otra fuente para H1 | Odlyzko a ≤ 3·10⁻⁹ + radio de FLINT | 6709: 7,9·10⁻¹¹; 6710: 1,35·10⁻⁹ | ✓ responde |

## Observaciones (no registradas como hipótesis)

- **El script del plan informa mal su propio tamaño.** Imprime «16249 bytes»; el archivo pesa 16 273 bytes. Cuenta caracteres antes de `strip()`, no bytes. Es pequeño, pero es la clase de dato que se repite sin verificar.
- **Robin entre 5041 y 100 000** con la constante real: ningún fallo ni caso indeterminado. No estaba registrado; se anota solo como dato.
- **Posible errata externa, sin confirmar.** El resumen de búsqueda del 25-nov atribuye a Wikipedia la altura 7005.06266 para γ₆₇₀₉. FLINT y Odlyzko coinciden en 7005.06287 (a 7,9·10⁻¹¹). No se abrió la página: queda pendiente verificarla antes de afirmar nada.

## Qué dice y qué no dice

- **Dice:** de las cuatro cifras revisadas, tres del plan externo v1.0 están mal o mal planteadas: la separación del par de Lehmer (209 veces menor que la real), el límite del intervalo del millón de ceros (deja fuera el último) y la «parte real ± 2⁻ᴾ» (no es lo que se calcula). La cuarta (Robin en 5040) es correcta en lo esencial, pero no es una igualdad. Las cuatro predicciones del asistente se cumplieron, y los cuatro controles respondieron.
- **No dice:** nada sobre la verdad de la hipótesis de Riemann. Tampoco valida el resto del plan: los defectos que no son cifras (lógica, alcance, fuentes) están en [plan-externo/v1.0/REVISION.md](../../plan-externo/v1.0/REVISION.md). No es una reproducción independiente: la corrió un asistente de IA con FLINT, que también es la herramienta de las pruebas A, B2 y C.
