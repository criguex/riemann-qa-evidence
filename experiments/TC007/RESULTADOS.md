# TC-007 · Desigualdad de Robin hasta 10⁹ · Resultados

Registro previo: [prereg/TC007-robin-hasta-1e9.md](../../prereg/TC007-robin-hasta-1e9.md), commit `7ce2e98`, hecho antes de escribir el código.
Código commiteado antes de correr: `b2df5f4`. Ejecutada el 2026-11-25 por un asistente de IA (Claude) a pedido de Cristian Guerra, con `tools/evidencia.py` (recibos en `evidence/TC007/`, todos con `cambios_sin_commit: false`).
Entorno: contenedor Linux x86_64 (kernel 6.18.44), Xeon 2,30 GHz, 2 hilos, `nice -n 10`; rustc 1.97.0, Python 3.13.18, python-flint 0.9.0, sympy 1.14.0.

Robin para todo n > 5040 equivale a RH (Robin, 1984): una comprobación hasta N **no** la establece (DEF-11). La parte formal está BLOQUEADA (DEF-02). R0 ya midió que 5040 falla por 106,94 y que los 27 fallos ≤ 5040 coinciden con MathWorld; aquí solo se cita (y se usa la lista como control C2).

## Declaraciones

- **Pruebas de humo no registradas:** el programa y el script completos con N = 10⁷ (hipótesis y los cuatro mutantes) y el control C1 con N = 10⁸, antes de la corrida registrada. Vi en ellas que el máximo era n = 10080 con 1,7558…: **H2 no es una predicción ciega** (ya estaba escrita en el registro por cálculo a mano, pero la corrida de humo la mostró antes de la registrada). No se cambió nada después.
- N = 10⁹ como se registró (no hizo falta reducir: 41,9 s en total). Con ese tiempo, 10¹⁰ cabría (estimo ~10 min, con restos de 64 bits); **no se hizo** y queda pendiente si se quiere.
- En la corrida principal el margen ε = 10⁻⁹ no dejó **ningún caso dudoso**: la ruta de bolas no se ejercitó ahí; se ejercita en C1 (N = 10⁸, ε = 0,02). La mayor cercanía a la cota en [5041, 10⁹] es el máximo del cociente, 1,7558 contra e^γ = 1,7811 (1,4 % de holgura relativa): mucho mayor que ε.
- Los chequeos de la corrida principal usan el mismo programa de Rust que calcula σ; el contraste independiente de σ es sympy (110 000 valores) y la suma global exacta (H4).

## Hipótesis

| | Predicción registrada | Observado | Veredicto |
|---|---|---|---|
| H1 · Robin en [5041, 10⁹] | 0 violaciones | 0 violaciones en f64, 0 dudosos, 0 indeterminados | **PASS** |
| H2 · máximo | entre 1,7550 y 1,7570, en n = 10080 | máx σ(n)/(n·ln ln n) = 1,7558143389252967 (f64) en n = 10080 | **PASS** (con la salvedad de la declaración) |
| H3 · oráculo sympy | 0 discrepancias | 110 000 n comparados (todos ≤ 10⁵ y 10 000 de la muestra con semilla 20261125), 0 discrepancias | **PASS** |
| H4 · suma global | Σσ(n), n ≤ 10⁹ = fórmula exacta | 822467034112360628 en ambas | **PASS** |

Archivos: `evidence/TC007/tc007.json` (y `tc007.json.rust.json` con la salida cruda del programa).

## Controles

| Control | Predicción | Observado | Responde |
|---|---|---|---|
| C1 · ruta de bolas | con ε = 0,02 y N = 10⁸, ≥ 1 dudoso, todos «cumple» con bolas; 0 violaciones; mismo máximo y n que con ε = 10⁻⁹ | 2 dudosos (n = 10080 y 55440), ambos «cumple»; 0 violaciones; máx 1,7558143389252967 en n = 10080 en los dos | sí |
| C2 · 27 fallos | N = 10⁵ desde n = 2: exactamente los 27 de MathWorld | 27 encontrados; 0 faltan, 0 de más | sí |

## Mutantes WAR (N = 10⁷, muestra de 10⁴ de [5041, 10⁷])

| Mutante | Predicción | Observado | Guardianes que fallaron | Veredicto |
|---|---|---|---|---|
| M1 · e^γ = 1,70 | KILLED por H1 y H2 | 29 violaciones (primera n = 7560); H2 sigue PASS (el máximo del cociente no depende de la constante) | H1, C2 | **KILLED** (H2 no falló: error de mi predicción; C2 sí) |
| M2 · σ sin n | KILLED por H3 y H4; H1 no lo ve | H1 PASS; H2, H3, H4 y C2 fallan | H2, H3, H4, C2 | **KILLED**, como se predijo (H1 no lo vio; H2 y C2 de más) |
| M3 · σ − 1 en el primer entero de cada segmento (76 segmentos) | KILLED solo por H4; H3 sobrevive | solo H4 falla (suma 82 246 711 794 720 contra 82 246 711 794 796: diferencia 76) | H4 | **KILLED** solo por la suma global; el oráculo de muestra **no lo vio** (punto ciego como se predijo) |
| M4 · sin el factor del primo grande | KILLED por H3 y H4 | H3 y H4 fallan | H3, H4 | **KILLED**, como se predijo |

Puntaje WAR: 4 de 4 muertos, 0 sobrevivientes. M3 muestra que la muestra de sympy (10⁴ valores) no atrapa un error en los bordes de segmento; solo la suma global exacta lo atrapa.

## Observaciones no previstas (sin interpretar)

- M1: mi predicción de que H2 también fallaría estaba mal: la constante no entra en el cociente. Lo atrapan H1 y C2.
- Con ε = 0,02 solo hay dos n dudosos hasta 10⁸ (10080 y 55440): el cociente se acerca a e^γ muy despacio.
- Un error en un solo elemento por segmento (M3) cambia la suma global en el número de segmentos: es un guardián barato y fuerte.

## Qué dice y qué no dice

- **Dice:** en 5041 ≤ n ≤ 10⁹ no hay violaciones de σ(n) < e^γ·n·ln ln n; el máximo del cociente es 1,7558 en n = 10080. El programa de σ coincide con sympy y con una suma exacta, y los mutantes se detectan.
- **No dice:** nada sobre la verdad de la hipótesis de Riemann: Robin para todo n > 5040 equivale a RH y una comprobación finita no la establece. No es una reproducción independiente (un solo programa y una sola máquina; sympy y la suma exacta son los contrastes).
