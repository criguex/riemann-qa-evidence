# Prueba R0 · Las cifras del plan externo v1.0, contra FLINT y la tabla de Odlyzko

Registrado el 2026-11-25, antes de escribir el script de comprobación y antes de calcular cualquiera de los valores de abajo.

Uso de IA: este registro, las predicciones y el script los escribe un asistente de IA (Claude, sesión en la nube) a pedido de Cristian Guerra. Las predicciones salen de la memoria del asistente y de búsquedas web del 25-nov-2026; por eso se ponen a prueba y no se dan por ciertas.

## Qué se revisa

Cristian entregó el 25-nov-2026 un plan de pruebas en inglés (*Comprehensive Verification & QA Test Plan: Riemann Hypothesis…*, v1.0), con el script de Python que lo genera. Origen del texto: **sin confirmar** (el mensaje que lo acompaña dice «He generado el archivo Markdown completo…»). Antes de ejecutar el plan, se revisa si sus cifras son correctas. Un plan con datos inventados produce pruebas que miden otra cosa.

## Entradas fijadas

- Plan: `plan-externo/v1.0/riemann_hypothesis_test_suite.md`, SHA-256 `77622e2c1ce9badedcc7b67b183ab86e01942443eff4e68e8efef61e822c395c` (16 273 bytes), regenerado con `plan-externo/v1.0/generar_plan.py` (SHA-256 `b0632515aac2015e78f316a045173dbbf3d639c3e0a3575910ae0586da194f32`), copia del script pegado en el chat (se pegó cuatro veces; se fijó la primera copia).
- Tabla: Odlyzko `zeros1.gz`, ya en el repo (`evidence/A/zeros1.gz`, SHA-256 `0d17d50f8b2a8bd128219ea03c8bce55d7d947ec8f27d7f56f30973c2e91bad0`).
- Calculadora: python-flint 0.9.0 (FLINT 3.6.0), Python 3.13.18, Linux x86_64 (contenedor en la nube). Precisión: 128 bits salvo que se diga otra cosa.

## Ya visto antes de registrar (se declara)

- Al regenerar el plan, el script imprimió «Generated riemann_hypothesis_test_suite.md (16249 bytes)»; el archivo pesa 16 273 bytes. Se registra como observación, no como predicción.
- Búsquedas web del 25-nov: Wikipedia da para el par de Lehmer las alturas 7005.06266 y 7005.10056; MathWorld lista 27 enteros donde falla la desigualdad de Robin (2, 3, 4, 5, 6, 8, 9, 10, 12, 16, 18, 20, 24, 30, 36, 48, 60, 72, 84, 120, 180, 240, 360, 720, 840, 2520, 5040). Ningún valor de FLINT se ha calculado todavía.

## Hipótesis

| | Afirmación del plan | Predicción registrada | Regla de veredicto |
|---|---|---|---|
| **H1** · TC-004 | Par de Lehmer ρ₆₇₀₉, ρ₆₇₁₀ con «t ≈ 7005.0628, spacing Δt ≈ 0.00018» | La separación γ₆₇₁₀ − γ₆₇₀₉ medida con FLINT está entre 0,03 y 0,05; la altura de γ₆₇₀₉ está a ≤ 0,0005 de 7005.0628 | El dato del plan es **correcto** solo si la separación medida está entre 0,00009 y 0,00036 (factor 2 del valor del plan); si no, es un **defecto** del plan |
| **H2** · TC-003 | «first 10⁶ non-trivial zeros (0 < t ≤ 600,269.677)» | γ₁₀₀₀₀₀₀ está entre 600 269,676 y 600 269,678, y N(600 269,677) = **999 999**: el límite del plan queda justo debajo del cero un millón (confianza baja) | Se publica el N medido. Si es 999 999, el intervalo del plan deja fuera el cero 10⁶ (defecto de frontera); si es 1 000 000, el plan es correcto y la predicción falló |
| **H3** · TC-007 | Robin «fails as expected at n = 5040 (equality/violation boundary)» y pasa en 5039, 5041 y 10⁸ | En 5040 falla **estrictamente** (σ(5040) supera a e^γ·5040·ln ln 5040 por más de 50; no es igualdad); 5039, 5041 y 10⁸ la cumplen; los fallos entre 2 y 5040 son exactamente los 27 de MathWorld | Cada desigualdad se decide con bolas de 128 bits; si una bola no decide, se reporta INDETERMINADO. La lista se compara como conjunto exacto |
| **H4** · AC-02-POS y TC-003 | Cada cero cumple «Re(ρₙ) ∈ [0.5 − 2⁻ᴾ, 0.5 + 2⁻ᴾ]» y «Re(ρₙ) = 0.5 ± 2⁻¹²⁸» | En los primeros 1000 ceros que da FLINT, la parte real es **exactamente** ½ (radio 0): los ceros se ubican por cambios de signo de Z(t) sobre la recta, y la incertidumbre está solo en la parte imaginaria | Si alguna parte real tiene radio distinto de 0, la predicción falla y la formulación del plan tiene sentido |

## Controles (deben responder como se indica; si no, la parte que controlan se declara inválida)

- **C1 · comparador de H1.** Con una separación sintética de 0,00018, el comparador debe declarar «correcto» el dato del plan; con una sintética de 0,0379 debe declarar «defecto».
- **C2 · detector de H4.** Una bola sintética con parte real 0,5 ± 2⁻¹²⁸ debe salir «no exacta»; una con parte real 0,5 exacta debe salir «exacta».
- **C3 · comparador de H3.** Con e^γ cambiado por 1,70 (constante más chica, mutante), debe haber al menos un «fallo» de Robin entre 5041 y 100 000. Con e^γ cambiado por 2,0 (más grande), n = 5040 debe dejar de fallar.
- **C4 · otra fuente.** Los ceros 6709 y 6710 de la tabla de Odlyzko deben estar a ≤ 3·10⁻⁹ + radio de los de FLINT (la misma tolerancia de la prueba A).

## Qué se hace con el resultado

- Cada hipótesis se publica tal cual, también las predicciones del asistente que fallen: eso mide cuánto se puede confiar en cifras dichas de memoria por una IA, incluida esta.
- Los defectos del plan pasan a `plan-externo/v1.0/REVISION.md`, cada uno con su evidencia y su corrección propuesta. El plan original no se edita.
- Las tolerancias y rangos de arriba no se cambian después de ver los datos.
- Esta prueba no dice nada sobre la verdad de la hipótesis de Riemann: solo si las cifras de un plan de pruebas coinciden con un cálculo riguroso y con una tabla publicada.

## Evidencia que se guarda

`evidence/R0/`: recibo de `tools/evidencia.py` (prereg, commit, entradas con hash, entorno, código de salida, duración), salida completa, `R0.json` con cada valor medido y el hash del script.
