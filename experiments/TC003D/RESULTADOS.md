# Prueba TC003D · Resultados

Registro previo: [prereg/TC003D-motor-hasta-el-cero-un-millon.md](../../prereg/TC003D-motor-hasta-el-cero-un-millon.md), commit `257496d`, hecho antes del código nuevo y antes de abrir `zeros6`. Código: commit `ba08098`, antes de correr. Ejecutada el 2026-11-25 en un contenedor Linux x86_64 en la nube (Ubuntu 24.04.5, 4 vCPU compartidas con otros agentes, `nice -n 10`, dos procesos). Corrió un asistente de IA (Claude) a pedido de Cristian Guerra. Cada paso pasó por `tools/evidencia.py`; la evidencia está en `evidence/TC003D/` y los seis recibos dicen `cambios_sin_commit: false`. Las listas de ceros (más de 5 MB) están en `experiments/TC003D/salidas/`, ignoradas en git, con su SHA-256 en los recibos.

## El motor

| Qué | Dato |
|---|---|
| Fuente | [src/main.rs](src/main.rs), SHA-256 `a23053c63b10663a1abde0bfc11000898c99715cce8302ee229e314fe3df84d7`. Copia de `experiments/TC003B/src/main.rs` (`13287606…`, sin tocar) con los tres cambios registrados: tabla de 400 términos, ceros en [t₀, t₁) y los mutantes M6 y M7. El diff completo está en `evidence/TC003D/TC003D-build.out` |
| Compilación | rustc 1.97.0 (2d8144b78 2026-07-07), cargo 1.97.0, `--release --locked`, sin crates |
| Binario | `tc003d-motor`, SHA-256 `b15581fb0adcce531ea0963c77d055d89ba719fab75de335e38f9e50a3cb6511`. Depende de la máquina (DEF-13) |
| Tabla | `zeros6.gz`, copiada de la worktree de ceros a `experiments/TC003D/datos/` (ignorada); SHA-256 `6acacb4707c429bf368f32823a8eef0e0737b6318d3e144c78975a4986d155da`, igual al esperado |
| Oráculo | python-flint 0.9.0 (FLINT 3.6.0), 128 bits: N(t) en las 102 fronteras de bloque, Z en H0 y los 199 ceros de S (`evidence/TC003D/oraculo.json`, 5,3 s). N(1000) = 649 y N(600 270) = 1 000 000 |

## Declaraciones

- **Pruebas de humo antes de las corridas registradas, en valores no registrados** (scripts del scratchpad, sin recibo; no son resultados):
  - Z en t = 600 500,5, 650 123,375, 700 000,25 y 900 000,125 contra FLINT: diferencias ≤ 3,7·10⁻¹⁵. Con M7 en esos puntos: 2,1·10⁻¹⁰ a 1,4·10⁻⁹. Con M6, en t = 50,5 y 60,25 el error pasa de 2,5·10⁻⁷ y 1,5·10⁻⁷ a 7,9·10⁻⁷ y 1,3·10⁻⁶.
  - Ceros en [600 300, 601 300): 1823 de 1823, a ≤ 1,17·10⁻¹⁰ de FLINT, en 0,79 s.
  - Un arnés corrió `correr_d.py` en ese mismo tramo con la `zeros6` real (B1 y B2 desactivados para no ver valores registrados). Los controles respondieron. La línea base quedó a ≤ 2,885·10⁻⁹ de la tabla. M6 dio lo mismo que la línea base. M7 **pasó** la tabla allí (peor 3,379·10⁻⁹) y falló H0. Todo esto fue después del registro (`257496d`): las predicciones ya estaban fijadas.
- **Formato de `zeros6`:** antes de escribir el lector se miraron solo sus dos primeras líneas (9 decimales, alineadas a la derecha).
- **Un error propio al redactar el registro:** el asistente escribió primero, de memoria, un SHA-256 inventado para la lista de ceros de TC003B. Lo reemplazó por el del recibo (`f096a1dd…`) antes de commitear el registro.
- **Sin desviaciones del procedimiento.** Ninguna corrida pasó de 3 min.

## Regresión (`evidence/TC003D/regresion.json`)

| | Criterio registrado | Observado | Veredicto |
|---|---|---|---|
| P · mismo motor | texto idéntico a las 99 351 líneas de TC003B en [1000, 74 921) | 99 351 de 99 351 líneas iguales. La lista comprimida tiene el mismo SHA-256 que la de TC003B (`f096a1dd…`) | Se cumple |

## Hipótesis (rango [1000, 600 270); `evidence/TC003D/real.json`)

| | Predicción registrada | Observado | Veredicto |
|---|---|---|---|
| H0 · valor de Z | 100 puntos con \|Z_motor − Z_FLINT\| ≤ cota de Gabcke + 10⁻¹² + radio | 100 de 100; mayor diferencia 3,2·10⁻¹²; el peor punto usa 0,57 de la cota | Se cumple |
| H1 · conteo por bloques | los 101 bloques coinciden con FLINT; total 999 351 | 101 de 101; 999 351 ceros | Se cumple |
| H2 · zeros6 | todos a ≤ 5·10⁻⁹ | 0 fallos de 999 351; peor 3,061·10⁻⁹ (cero 991 045) | Se cumple |
| H3 · FLINT en vivo (S, 199 índices) | todos a ≤ 10⁻⁹ + radio | 0 fallos; peor 1,14·10⁻¹⁰ (cero 999 924) | Se cumple |
| B1 · P1 de TC003B | medianas e_K/e_{K−1} ≤ 0,5 | mismos valores que el piloto de TC003B | Se cumple |
| B2 · P2 de TC003B | e₄ ≤ cota de Gabcke en 80 puntos | 80 de 80; 0,70 de la cota, como en TC003B | Se cumple |

El motor tardó 152 s de reloj (dos procesos; 4 min 59 s de CPU) para los 999 351 ceros, con 37,9 millones de evaluaciones de Z. Hubo 3422 bloques de Gram refinados (hasta 128 subpasos), ningún bloque incompleto y ningún cambio de signo de más.

## Controles

| | Qué se rompió | Debía pasar | Observado | Veredicto |
|---|---|---|---|---|
| C1 | un cero corrido 10⁻⁷ (cero 886 267, semilla 20261125) | H2 falla solo ahí | falla solo en el cero 886 267 | Responde |
| C2 | lista sin el primer cero | H2 falla en > 99 % | 999 350 de 999 350 | Responde |
| C3 | H2 con tolerancia 10⁻¹² | falla > 50 % | 997 013 de 999 351 | Responde |
| C4 | lista sin el cero de C1 | H1 falla solo en su bloque | solo falla [534 000, 540 000): 10 843 contra 10 844 | Responde |
| C5 | `zeros6` contra FLINT en S | ≤ 4·10⁻⁹ + radio | peor 2,47·10⁻⁹ | Responde |
| C6 | autoprueba del motor | pasa | pasa en los tres procesos | Responde |
| C7 | SHA-256 de `zeros6.gz` | igual al esperado | igual | Responde |

Los siete controles respondieron: la corrida es válida.

## Mutantes (WAR)

Guardianes del veredicto: G1 = conteo por bloques (H1) y G2 = `zeros6` (H2). Cada mutante corrió el rango completo (`evidence/TC003D/M6.json`, `M7.json`).

| Mutante | Predicción registrada | G1 | G2 | Otros guardianes | Veredicto |
|---|---|---|---|---|---|
| Línea base | PASS | 101 de 101 bloques | 0 fallos | todos pasan | **PASS** |
| M6 · constante de C₄ mal escrita | **SURVIVED**: G1 y G2 pasan; B1 pasa; B2 falla en ≥ 1 punto; H0 falla en t = 3000 y no arriba de 15 000; H3 pasa | pasa | **falla en 2 ceros**: 693 (dif. 6,83·10⁻⁹) y 694 (7,31·10⁻⁹), ambos en t ≈ 1055 | B1 pasa (medianas e₄/e₃ 0,439 y 0,316, contra 0,5); B2 falla en 79 de 80 puntos (hasta 115 veces la cota); H0 falla en t = 3000, 9000 y 21 000; H3 pasa | **KILLED**. **La predicción falló** |
| M7 · fase en f64 | **KILLED por G2** (confianza baja), en pocos ceros con t > 10⁵ y \|Z′\| chico; G1 pasa; H0 falla arriba; B1 y B2 pasan | pasa | **falla en 2 ceros**: 711 138 (t ≈ 439 935, \|Z′\| = 0,119, dif. 9,4·10⁻⁹) y 999 405 (t ≈ 599 943, \|Z′\| = 0,121, dif. 5,3·10⁻⁹) | H0 falla en 98 de 100 puntos (desde t = 15 000; Z con error de hasta 1,9·10⁻⁹); H3 pasa (peor 6,3·10⁻¹⁰); B1 y B2 pasan | **KILLED**, como se predijo |

Puntaje WAR: 2 de 2 mutantes muertos. Predicciones: la de M7 se cumplió; **la de M6 falló**. G1, B1, B2 (en dirección) y H3 salieron como se predijo; G2 no, y H0 falló también en t = 21 000.

Corrimiento de cada mutante respecto de la línea base, en los ceros que fallan (las tres listas tienen recibo): M6, +6,614·10⁻⁹ (cero 693) y −7,056·10⁻⁹ (cero 694); M7, −9,080·10⁻⁹ (cero 711 138) y +4,191·10⁻⁹ (cero 999 405). En la línea base esos cuatro ceros estaban a ≤ 1,14·10⁻⁹ de la tabla.

## Observaciones no previstas

- **La cuenta a mano para M6 se quedó corta unas 30 veces.** En el cero 694, el corrimiento de 7,06·10⁻⁹ con |Z′| = 0,886 da ΔZ ≈ 6,3·10⁻⁹ en t ≈ 1055. La cuenta del registro daba ~2·10⁻¹⁰ en t = 1000. Interpretación, sin verificar: la cuenta usó el valor del término Ψ⁽¹²⁾ en p = ½, pero en t ≈ 1055, p = √(t/2π) − N ≈ 0,96, cerca del borde, donde esa derivada alta es mucho mayor. Lo mismo explicaría que B2 falle en 79 puntos y no en «al menos uno».
- **G2 mató a M6 solo por los dos ceros más bajos del rango** (t ≈ 1055). Con un t₀ apenas mayor, G2 probablemente no lo habría visto (inferencia, no medida). B1 tampoco lo ve, aunque quedó cerca de su umbral (0,439 contra 0,5).
- **TC003B también lo habría atrapado** (inferencia, no medida): sus H3 y H4 comparaban todos los ceros desde t = 1000 con FLINT a 10⁻⁹, y M6 corre los ceros de t ≈ 1055 unas 7 veces eso.
- **El doble-doble sí hace falta para esta tolerancia.** Con la fase en f64, Z tiene un error de hasta 1,9·10⁻⁹ arriba. Dos ceros con |Z′| ≈ 0,12 cruzan la tolerancia. La mediana de la diferencia con la tabla casi no cambia: 3,20·10⁻¹⁰ en M7 contra 3,18·10⁻¹⁰ en la línea base. Sin esos ceros de pendiente chica, M7 habría sobrevivido, como pasó en el arnés de [600 300, 601 300).
- **El supuesto |Z′(γ)| ≥ 0,1 se cumplió con poco margen.** La menor pendiente fue 0,110 (cero 839 026, t ≈ 511 464,90), y los dos fallos de M7 están en 0,119 y 0,121.
- **El peor caso de la línea base contra `zeros6` (3,061·10⁻⁹, cero 991 045) es, con toda probabilidad, error de la tabla.** El motor está a ≤ 1,14·10⁻¹⁰ de FLINT en S. Pero en ese cero no hay valor de FLINT para confirmarlo.
- **La regresión es idéntica bit a bit.** El binario nuevo produjo, en la misma máquina, la misma lista comprimida que TC003B (SHA-256 `f096a1dd…`).

## Qué dice y qué no dice

- **Dice:** el motor propio, sin FLINT, Arb, MPFR ni mpmath, encuentra los 999 351 ceros entre t = 1000 y el cero 10⁶. Coinciden bloque por bloque con el conteo exacto de FLINT y cada uno está a ≤ 5·10⁻⁹ de `zeros6` (peor 3,061·10⁻⁹) y a ≤ 1,14·10⁻¹⁰ de FLINT en 199 ceros. Los guardianes matan los dos mutantes nuevos, pero M6 solo por dos ceros en el borde inferior y contra la predicción. Sin el doble-doble (M7), dos ceros de pendiente chica salen de tolerancia.
- **No dice:** nada sobre la verdad de la hipótesis de Riemann: ubicar ceros hasta una altura es evidencia, no prueba. El motor no es riguroso (f64 y doble-doble sin intervalos; su cota supone |Z′| ≥ 0,1, y ese supuesto quedó justo). Que no haya ceros fuera de la recta lo dice el conteo de FLINT. Los ceros con t < 1000 no están cubiertos. No es una reproducción independiente por otra persona: lo escribió y lo corrió un asistente de IA.

## Pendiente

- Comparar los 999 351 ceros del motor con los de FLINT cuando el agente de FLINT termine el millón; en particular el cero 991 045.
- Confirmar en la fuente primaria las fórmulas de C₁…C₄, θ y la constante de Gabcke (sigue pendiente desde TC003B).
- Un guardián del valor de Z cerca de t₀ hace falta para errores como el de M6; con la tabla sola, su detección depende de dónde empiece el rango.
