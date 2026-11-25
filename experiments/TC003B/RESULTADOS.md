# Prueba TC003B · Resultados

Registro previo: [prereg/TC003B-motor-riemann-siegel.md](../../prereg/TC003B-motor-riemann-siegel.md), commit `22853f8`, hecho antes de escribir el motor. Código: commit `2b245cd`, antes de correr. Ejecutada el 2026-11-25 en un contenedor Linux x86_64 en la nube (Ubuntu 24.04.5, 4 vCPU compartidas, `nice -n 10`, un hilo). Corrió un asistente de IA (Claude) a pedido de Cristian Guerra. Cada corrida pasó por `tools/evidencia.py`; la evidencia está en `evidence/TC003B/` y los nueve recibos dicen `cambios_sin_commit: false`.

## El motor

| Qué | Dato |
|---|---|
| Lenguaje | Rust, solo la biblioteca estándar, sin crates (`Cargo.lock` sin dependencias). No usa FLINT, Arb, MPFR ni mpmath |
| Fuente | [src/main.rs](src/main.rs), SHA-256 `13287606d6180f3eadd083d84c79b701b7af169a51d0b94e985b8db0ada902ae` |
| Compilación | rustc 1.97.0 (2d8144b78 2026-07-07), cargo 1.97.0, LLVM 22.1.6, `--release --locked`, sin `target-cpu=native` (`evidence/TC003B/TC003B-build.*`) |
| Binario | `tc003b-motor`, SHA-256 `9e4714bf858e3e3de081d7d61aff3726746a68a19bbe212491041357198d5916`. Depende de la máquina y del compilador (DEF-13): lo reproducible es el código fuente y las salidas, no este hash |
| Método | Z(t) por Riemann–Siegel con C₀…C₄; Ψ por su serie de Taylor alrededor de p = ½ (integral de Cauchy, 256 puntos, 100 coeficientes); θ(t) asintótica con Bernoulli exactos; fase θ − t ln n en doble-doble; búsqueda por bloques de Gram (4 a 1024 subpasos) y bisección |
| Oráculo | python-flint 0.9.0 (FLINT 3.6.0), 128 bits, Python 3.13.18: solo N(t), Z(t) y ceros de referencia (`evidence/TC003B/oraculo.json`, 5,3 s) |

## Declaraciones

- **Fuentes sin confirmar.** Desde la sesión no se pudo abrir ninguna fuente primaria (Wikipedia, arXiv, AMS, Göttingen). Las fórmulas de C₁ a C₄ y de θ son de memoria; la cota de Gabcke (0,017·t^{−11/4}) viene de resúmenes de dos artículos que la citan. Antes de registrar, el asistente corrigió la constante de C₄ (de 5096079360 a 24·96⁴ = 2038431744) contrastando a mano con otra tabla recordada. Todo esto está en el registro previo y lo pone a prueba el piloto.
- **Pruebas de humo antes de las corridas registradas, en valores no registrados** (scripts del scratchpad, sin recibo; no son resultados):
  - Z en t = 75 000,25, 80 000,125, 100 000,5, 75 123,375 y 90 001,0625 contra FLINT: diferencias ≤ 2,6·10⁻¹⁵. Con el mutante M1 en esos puntos: 5·10⁻⁶ a 9·10⁻⁶.
  - Ceros en [75 000, 75 400]: 598 de 598, a ≤ 1,5·10⁻¹¹ de FLINT, en 0,14 s.
  - Un arnés que corrió `correr.py` sobre [75 000, 75 600] con una tabla falsa hecha con FLINT: los controles respondieron y los cinco mutantes ya morían allí; M2, M3, M4 y M5 también por conteo, M1 no. Las predicciones estaban fijadas antes (commit `22853f8`).
- **Una diferencia menor con el registro.** En H0 y P2 la cota usada es 0,017·t^{−11/4} + 10⁻¹² **más el radio de la bola de FLINT**. El radio máximo fue 4,4·10⁻³²: no cambia ningún veredicto.
- **Sin otras desviaciones.** Ninguna corrida pasó de 30 s; no hubo que achicar el rango.

## Piloto (fuera del rango registrado; `evidence/TC003B/piloto.json`)

| | Criterio registrado | Observado | Veredicto |
|---|---|---|---|
| P1 · cada término ayuda, t ∈ [100, 200) (10 puntos) | mediana e_K/e_{K−1} ≤ 0,5 | e₁/e₀ = 0,114; e₂/e₁ = 0,0096; e₃/e₂ = 0,205; e₄/e₃ = 0,063 | Se cumple |
| P1 · cada término ayuda, t ∈ [200, 1000) (80 puntos) | mediana e_K/e_{K−1} ≤ 0,5 | e₁/e₀ = 0,059; e₂/e₁ = 0,0051; e₃/e₂ = 0,137; e₄/e₃ = 0,025 | Se cumple |
| P2 · cota de Gabcke, t ∈ [200, 1000) | e₄ ≤ 0,017·t^{−11/4} + 10⁻¹² | 80 de 80; el mayor e₄ es 0,70 de la cota | Se cumple |
| P3 · ceros en [200, 1000) | 570 = N(1000) − N(200) = 649 − 79, y cada uno a ≤ 10⁻⁷ del archivo B2 | 570; peor diferencia 2,89·10⁻⁹ | Se cumple |

Error mediano de Z en [200, 1000) según los términos usados: 2,4·10⁻⁴ (solo C₀), 1,4·10⁻⁵, 6,4·10⁻⁸, 7,5·10⁻⁹ y 1,6·10⁻¹⁰ (C₀…C₄).

**Corrección al registro (error propio).** El registro decía que P1 atraparía un coeficiente mal escrito «como 5096079360 en C₄». Revisado después de correr, con una cuenta a mano que **no se midió**: esa constante cambia C₄ en un 4 % cerca de p = ½, así que e₄/e₃ seguiría muy por debajo de 0,5. P1 solo atrapa coeficientes muy mal escritos. Lo que acota un error así es P2 (y H0): según la misma cuenta, en t ≈ 500 ese error superaría la cota de Gabcke. Medirlo exige un mutante nuevo con su propio registro.

## Hipótesis (rango [1000, 74 921]; `evidence/TC003B/real.json`)

| | Predicción registrada | Observado | Veredicto |
|---|---|---|---|
| H0 · valor de Z | 296 puntos con \|Z_motor − Z_FLINT\| ≤ 0,017·t^{−11/4} + 10⁻¹² | 296 de 296; mayor diferencia 3,6·10⁻¹¹; el peor punto usa 0,68 de la cota | Se cumple |
| H1 · conteo | 99 351 ceros = N(74 921) − N(1000) = 100 000 − 649 | 99 351 | Se cumple |
| H2 · tabla de Odlyzko | todos a ≤ 4·10⁻⁹ | 0 fallos de 99 351; peor 2,994·10⁻⁹ (cero 42 358) | Se cumple |
| H3 · FLINT en vivo (S, 301 índices) | todos a ≤ 10⁻⁹ + radio | 0 fallos de 301; peor 6,43·10⁻¹¹ (cero 694) | Se cumple |
| H4 · FLINT archivado (B2), todos | todos a ≤ 10⁻⁹ + radio | 0 fallos de 99 351; peor 6,43·10⁻¹¹ (cero 694) | Se cumple |

El motor tardó 14,1 s para los 99 351 ceros: 4 083 919 evaluaciones de Z, 88 312 bloques de Gram, 296 bloques refinados (hasta 32 subpasos), ningún bloque incompleto y ningún cambio de signo de más.

## Controles

| | Qué se rompió | Debía pasar | Observado | Veredicto |
|---|---|---|---|---|
| C1 | un cero corrido 10⁻⁷ (j = 1247, cero 1896, semilla 20261125) | H2 y H4 fallan solo ahí | H2 y H4 fallan solo en ese índice | Responde |
| C2 | lista sin el primer cero | H2 falla en > 99 % | 99 350 de 99 350 | Responde |
| C3 | H2 con tolerancia 10⁻¹² | falla > 50 % | 99 112 de 99 351 | Responde |
| C4 | lista sin un cero | H1 falla | 99 350 ≠ 99 351 | Responde |
| C5 | archivo B2 contra FLINT 3.6.0 en vivo, en S | coinciden dentro de los radios | peor diferencia 7,2·10⁻¹⁵, dentro de los radios | Responde |
| C6 | autoprueba del motor | pasa | π: parte alta igual a `f64::consts::PI`, parte baja a 4,9·10⁻³² de sin(PI); ln 6 − ln 2 − ln 3 = 0; serie de Ψ contra la fórmula directa: 1,9·10⁻¹⁵; coeficientes de θ: 1/48, 7/5760, 31/80640, 127/430080, 511/1216512 | Responde |

Los seis controles respondieron: la corrida es válida (código de salida 0).

## Mutantes (WAR)

Guardianes del encargo: G1 = conteo (H1) y G2 = tabla (H2). Cada mutante corrió el rango registrado completo (`evidence/TC003B/M1.json` … `M5.json`).

| Mutante | Predicción | G1 conteo | G2 tabla (fallan) | H0 / H3 / H4 | Veredicto |
|---|---|---|---|---|---|
| Línea base | PASS | 99 351 | 0 | pasan | **PASS** |
| M1 · sin C₁ | KILLED por G2; G1 no lo ve | 99 351: pasa | 99 213 de 99 351; corrimiento mediano 1,7·10⁻⁶, máximo 4,6·10⁻⁴ | fallan los tres | **KILLED** por G2, como se predijo; sobrevive al conteo, como se predijo |
| M2 · sin corrección | KILLED por G2; G1 probable | 98 529 (822 menos): falla | 98 529 de 98 529 | fallan | **KILLED** por G1 y G2 |
| M3 · θ con signo cambiado | KILLED por G1 y G2 | 138 480 (39 129 más): falla | 138 480 de 138 480 | fallan | **KILLED** por G1 y G2 |
| M4 · f32 en la suma principal | KILLED por G2; G1 probable | 99 385 (34 más): falla | 99 385 de 99 385 | fallan | **KILLED** por G1 y G2 |
| M5 · suma hasta N − 1 | KILLED por G1 y G2 | 95 875 (3476 menos): falla | 95 875 de 95 875 | fallan | **KILLED** por G1 y G2 |

6 de 6 resultados coinciden con lo registrado. Puntaje WAR: 5 de 5 mutantes muertos, ninguno sobrevive. El único que esquiva un guardián es M1, que pasa el conteo: es un **punto ciego del conteo**, previsto, que la tabla cubre.

En M2 a M5 la comparación con la tabla es por índice, así que después del primer cero que falta o sobra todo queda desalineado: por eso sus diferencias máximas son de unidades a miles. El corrimiento real de cada cero se ve en el primero del rango: 0,029 en M2, 1,2 en M3, 1,1·10⁻⁵ en M4 y 0,075 en M5.

## Observaciones no previstas (sin interpretar, salvo donde se dice)

- **El motor es mucho más preciso que la tolerancia.** Contra FLINT, en los 99 351 ceros: mediana 2,5·10⁻¹², percentil 99 1,4·10⁻¹¹, máximo 6,4·10⁻¹¹ (cero 694, t ≈ 1055,0) y ninguno por encima de 10⁻¹⁰. La tolerancia registrada (10⁻⁹) quedó 15 veces por encima del peor caso.
- **El peor caso de H2 es de la tabla, no del motor.** En el cero 42 358, Odlyzko da 34913.194702637, FLINT 34913.1947026340069 y el motor 34913.194702634006. Casi todo el margen de H2 (4·10⁻⁹) lo consume el error propio de la tabla, que B2 ya había medido en 2,99311·10⁻⁹.
- **La cota de Gabcke es ajustada en t ≈ 200–1055.** El error real de Z llegó a 0,70 de la cota en el piloto y a 0,68 en H0. La cota, vista en fuentes secundarias, se cumplió, pero con menos de un factor 2 de margen.
- **M1 pasa la tabla en 138 ceros (0,14 %)** y queda a ≤ 10⁻⁹ de FLINT en 46. Sin verificar: posiblemente son ceros donde C₁(p) ≈ 0 (C₁ es impar alrededor de p = ½). Un guardián que mirara pocos ceros podría no ver este mutante; H3 (301 de 301 fallan) sí lo vio.
- **El chequeo interno del motor también vio a M2, M3, M4 y M5**, aunque no estaba registrado como guardián: bloques de Gram incompletos en M2 (411) y M5 (1738), y cambios de signo de más en M3 (39 128) y M4 (34). Con M1, ese chequeo no vio nada (0 y 0).
- **El supuesto |Z′(γ)| ≥ 0,1 se cumplió en todo el rango:** la menor pendiente estimada fue 0,148 (cero 95 248, t ≈ 71 732,90). En el par de Lehmer 6709–6710 las pendientes son 0,415 y −0,427, y el motor da 7005.062866174921 y 7005.100564672647, a menos de 10⁻¹² de los valores de FLINT de R0.

## Qué dice y qué no dice

- **Dice:** un motor escrito desde cero en Rust, sin FLINT, Arb, MPFR ni mpmath, encuentra los 99 351 ceros de Z(t) entre t = 1000 y 74 921, la misma cantidad exacta que da FLINT, y cada uno coincide con la tabla de Odlyzko a ≤ 4·10⁻⁹ y con FLINT a ≤ 6,4·10⁻¹¹. Con eso, la coincidencia de la prueba A deja de depender de una sola implementación (DEF-08). Los guardianes de conteo y tabla matan los cinco mutantes; el conteo solo no ve la falta de C₁.
- **No dice:** nada sobre la verdad de la hipótesis de Riemann. Ubicar ceros hasta una altura es evidencia, no prueba. El motor no es riguroso: usa f64 y doble-doble sin intervalos, y su cota de error depende de una constante vista solo en fuentes secundarias y del supuesto |Z′| ≥ 0,1. Que no haya ceros fuera de la recta en este tramo lo dice el conteo de FLINT, no el motor. Los ceros con t < 1000 no están cubiertos. No es una reproducción independiente por otra persona: lo escribió y lo corrió un asistente de IA, y FLINT siguió siendo el árbitro del conteo.

## Pendiente

- Confirmar en la fuente primaria las fórmulas de C₁…C₄, θ y la constante de Gabcke (tesis de Gabcke 1979; Arias de Reyna, Math. Comp. 80 (2011) 995–1009) cuando haya acceso.
- TC-003 completo (un millón de ceros contra `zeros6`) no se corrió: `zeros6` no está en el repo y el tiempo del motor a esas alturas está sin medir.
