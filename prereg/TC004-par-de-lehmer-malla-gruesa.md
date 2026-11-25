# TC004 · El par de Lehmer 6709–6710 y la malla gruesa de un escáner de cambios de signo

Registrado el 2026-11-25, antes de escribir el escáner y de evaluar Z(t) en ninguna malla.

Uso de IA: el registro, las predicciones y los scripts los escribe un asistente de IA (Claude) a pedido de Cristian Guerra. Corrige TC-004 según [REVISION.md](../plan-externo/v1.0/REVISION.md), DEF-05: el plan dice «spacing Δt ≈ 0.00018»; la separación real es **0,03769849772614…** (R0/H1, [resultados](../experiments/R0/RESULTADOS.md): γ₆₇₀₉ = 7005.0628661749205813…, γ₆₇₁₀ = 7005.1005646726467215…, ± 6,8·10⁻²⁸). Ese valor se cita, no se vuelve a plantear como hipótesis. Lo que se prueba aquí es otra cosa: **cuándo una malla gruesa de cambios de signo se salta el par, y si el guardián de conteo N(b) − N(a) lo detecta siempre**.

## El verificador bajo prueba y su guardián

- **Escáner (el que se prueba):** evalúa Z(t) = Re(e^{iθ(t)} ζ(½ + it)), θ(t) = Im lgamma(¼ + it/2) − (t/2)·log π, con bolas de FLINT (python-flint 0.9.0, FLINT 3.6.0, 128 bits), en los puntos t = a + o + k·h ≤ b, y cuenta los pares de puntos consecutivos con signo opuesto. Un punto cuya bola contiene 0 es **indeterminado**: se cuenta y se reporta; el escáner no compara a través de él y no adivina su signo.
- **Guardianes:**
  - **G1 · conteo:** cambios de signo = N(b) − N(a) exacto, con `arb.zeta_nzeros` en a y b enteros (radio 0).
  - **G2 · θ:** |θ_FLINT − `mpmath.siegeltheta`| ≤ radio de la bola + 10⁻²⁰ (mpmath con 40 cifras) en 22 puntos: t = a + 0,25·j, j = 0…20, y t = 14,134725.
  - **G3 · determinación:** ninguna evaluación indeterminada.
  - **G4 · ubicación:** cada uno de los N(b) − N(a) ceros que da FLINT (`acb.zeta_zeros`) cae entre dos puntos con signo opuesto. Sirve para decir cuál se perdió.
- Un resultado es PASA si G1, G3 y G4 pasan (G2 se evalúa aparte, una vez por corrida).

## Ventanas y mallas

- **Ventana principal:** [a, b] = [7003, 7008]. Por la lista de ceros 6690–6729 que ya vio el asistente (se declara abajo), contiene γ₆₇₀₈ (≈ 7004,04), γ₆₇₀₉, γ₆₇₁₀ y γ₆₇₁₁ (≈ 7006,74); N(b) − N(a) = 4. Los otros ceros están a más de 1,0 uno del otro: solo el par de Lehmer puede perderse con h ≤ 0,5.
- **Ventana de control, sin pares cercanos:** [a, b] = [7016, 7021]; contiene γ₆₇₂₂ … γ₆₇₂₆, N(b) − N(a) = 5, separación mínima entre vecinos ≈ 0,647 (> 0,5 = el paso mayor).
- **Pasos:** h ∈ {0,01; 0,05; 0,1; 0,2; 0,5}. El paso 0,05 es el del escenario 1 del plan.
- **Desfases:** o = j·h/20, j = 0 … 19 (20 por paso; 100 configuraciones por ventana). Los puntos se construyen en decimal exacto y se pasan a `arb` desde texto.

## Ya visto antes de registrar (se declara)

- La lista de ceros 6690–6729 de FLINT (alturas con 15 cifras y diferencias consecutivas) y N(7003) = 6707, N(7008) = 6711, para escoger las ventanas. No se ha evaluado Z(t) en ningún punto.
- De R0: γ₆₇₀₉, γ₆₇₁₀ y su separación (arriba). De la prueba C: el contador funciona con Z de Hardy y bolas, y M5 (solo puntos de Gram) pierde ceros.

## Regla de predicción

Un par de ceros separados por w = 0,0377 queda **perdido** por una malla de paso h si y solo si **ningún punto de la malla cae en [γ₆₇₀₉, γ₆₇₁₀]**: ambos ceros quedan en la misma celda, Z no cambia de signo entre los dos extremos de la celda y el escáner no ve nada. Si un punto cae entre ellos, el escáner ve los dos cambios. Con los valores de R0 (decimal exacto, sin evaluar Z) la regla da, para la ventana principal con a = 7003:

| h | desfases j que pierden el par (de 20) |
|---|---|
| 0,01 | ninguno (0) |
| 0,05 | j = 1, 2, 3, 4, 5 (5) |
| 0,1 | j = 1 … 12 (12) |
| 0,2 | j = 0 … 6 y 11 … 19 (16) |
| 0,5 | j = 0, 1, 2 y 5 … 19 (18) |

(Con h = 0,01 > w = 0,0377 no cabe ninguna celda con ambos ceros; la fracción de desfases que pierden el par es ≈ 1 − w/h cuando h > w.)

## Hipótesis

- **H1 · cuáles se pierden.** En la ventana principal, el conjunto de configuraciones (h, j) con G1 en FALLA es **exactamente** el de la tabla de arriba (0 + 5 + 12 + 16 + 18 = 51 de 100). En cada una, N(b) − N(a) − cambios = 2 y G4 señala a γ₆₇₀₉ y γ₆₇₁₀ como los no ubicados. En las otras 49, la diferencia es 0.
- **H2 · el guardián no se calla.** Toda configuración en la que el par se pierde (G4 señala a γ₆₇₀₉ y γ₆₇₁₀) tiene G1 en FALLA: 51 de 51 (sin falsos negativos). Ninguna configuración con G4 completo tiene G1 en FALLA (sin falsas alarmas).
- **H3 · ventana de control.** En la ventana de control, las 100 configuraciones PASAN (0 pérdidas), porque la separación mínima (≈ 0,647) supera el paso mayor.
- **H4 · determinación.** 0 evaluaciones indeterminadas en las 200 configuraciones (ninguna malla toca un cero a menos de lo que resuelven 128 bits). Si aparece alguna, se reporta cuál y no se interpreta el resultado de esa configuración.
- **H5 · θ.** G2 pasa en los 22 puntos (|Δθ| ≤ radio + 10⁻²⁰).
- **H6 · aislamiento del par.** `acb.zeta_zeros(6709, 2)` da dos bolas disjuntas con separación entre 0,0376 y 0,0378 (confirma R0, no es hipótesis nueva sobre el valor).

## Controles (si no responden, esa parte es INVÁLIDA)

- **C1 · malla fina.** Con h = 0,01 (los 20 desfases) el par se ve siempre: 20 de 20 PASAN en la ventana principal.
- **C2 · guardián despierto.** La configuración h = 0,2, j = 0 (par perdido por la regla) debe dar G1 en FALLA con diferencia 2. Si G1 pasa, el guardián está dormido.
- **C3 · G2 no está ciego.** Con θ mutante (log 2π en vez de log π) G2 debe fallar en al menos 20 de los 22 puntos.

## Mutantes del escáner y del guardián (WAR)

Cada mutante se corre aislado, en la ventana principal con h = 0,01 y j = 0 (línea base: PASA con G1…G4), salvo M1. KILLED = el mutante cambia el veredicto respecto de la línea base (algún guardián falla donde la línea base pasa).

| Mutante | Qué se rompe | Predicción |
|---|---|---|
| M1 | h = 0,2 con j = 0 (malla gruesa del plan: el par se pierde) | KILLED por G1 (diferencia 2) y G4 |
| M2 | Un punto indeterminado se toma como signo positivo (en vez de reportarse) | SURVIVED: en esta ventana no hay indeterminados (H4), el mutante es equivalente aquí; es un punto ciego del conjunto de guardianes si apareciera uno |
| M3 | θ con log(2π) en vez de log π | KILLED por G2 (seguro); G1 no se predice |
| M4 | El escáner solo cuenta cambios de + a − (no los de − a +) | KILLED por G1 (cuenta la mitad: 2 de 4) |
| M5 | El escáner descarta la última celda [b − h, b] | SURVIVED: no hay ceros en [7007,99, 7008]; equivalente aquí |
| M6 | El guardián usa b′ = 7008,5 en N(b′) − N(a) (cuenta γ₆₇₁₂ ≈ 7008,11) | KILLED por G1 (da 5 ≠ 4: falsa alarma sobre un caso que debía pasar) |

## Qué se hace con el resultado

- Cada predicción se reporta tal cual; si la regla de pérdida no coincide con lo medido en alguna configuración, se publica la configuración y no se cambia la regla. Los sobrevivientes se publican y se clasifican (equivalente o punto ciego).
- Los pasos, desfases y ventanas no se cambian después de ver datos.
- Lo que dice: una malla fina (0,01) o un guardián de conteo con N exacto detecta el par; una malla de 0,05 lo pierde en una fracción de los desfases. No dice nada sobre la verdad de RH.

## Evidencia que se guarda

`evidence/TC004/`: un recibo de `tools/evidencia.py` por corrida (ventana principal, ventana de control, línea base y cada mutante), con la salida JSON de cada configuración.
