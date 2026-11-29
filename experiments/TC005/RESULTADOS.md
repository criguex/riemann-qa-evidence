# TC005 · Resultados: certificados de ceros y el cero falso

Registro previo: [prereg/TC005-certificados-y-cero-falso.md](../../prereg/TC005-certificados-y-cero-falso.md), commit `48fec23`, hecho antes de escribir los scripts. Scripts ([generar.py](generar.py), [validar.py](validar.py), [mutar.py](mutar.py), [correr_mutante.py](correr_mutante.py)): commit `a4019b9`, hechos antes de correr.
Ejecutada el 2026-11-25 en un contenedor Linux x86_64 en la nube, Python 3.13.18, python-flint 0.9.0 (FLINT 3.6.0); generador a 128 bits, validador a 192. Corrió un asistente de IA (Claude) a pedido de Cristian Guerra, con `tools/evidencia.py`; recibos en `evidence/TC005/` (12 recibos, todos con `cambios_sin_commit: false`).

## Entradas y producto

- Certificado: [evidence/TC005/certificado.json](../../evidence/TC005/certificado.json), K = 1000, T = 1419,919504, 88 763 bytes, SHA-256 del archivo `97a7151f07f913ec0e2657eef502615b6f6be08a991bc5a4c277407683ea7b39`; SHA-256 del contenido canónico (campo `sha256`) `92de3f2e558a5980e8a6bfd3b34c0932dc87a43c3d6f92c1a89ec5624805c972`.
- Cada intervalo tiene ancho 10⁻¹² (la bola de FLINT cabe en una celda de 12 decimales; el ancho lo fija el redondeo hacia afuera).

## Declaraciones

- **Prueba de humo** con K = 600 (valor que no es el registrado), en el directorio temporal de la sesión: generación, validación y los 10 mutantes, todos con el resultado predicho. Los mutantes que tocan las entradas 500 y 501 se probaron ahí sobre otro certificado.
- **M1:** el registro dice t_inf = t_sup = "14.134725"; el mutador escribe "14.134725000000" (el mismo número, completado a 12 decimales) para que V2 (formato) no lo rechace antes y se mida el resto.
- Dos mutantes extra no pedidos en la tarea pero sí en el registro: M1b (solo σ), M3b (borra la última), M7 (cambio sin recalcular el hash).
- FLINT genera y valida: no hay motor independiente (DEF-08). El validador no importa código del generador; comparten el formato.

## Hipótesis

| | Predicción registrada | Observado | Veredicto |
|---|---|---|---|
| H1 · línea base | el certificado pasa V1…V6; intervalos de ancho ≤ 3·10⁻¹² | PASS en V1…V6 (`TC005-ninguno`); ancho 10⁻¹² en los 1000 | ✓ se cumple |
| H2 · determinismo | dos generaciones idénticas byte a byte | mismo SHA-256 de archivo (`97a7151f…`) en `certificado.json` y `certificado2.json` | ✓ se cumple |
| H3 · el cero falso | M1 es rechazado | KILLED (V3, V4, V5) | ✓ se cumple |

## Controles

| | Predicción | Observado | Veredicto |
|---|---|---|---|
| C1 | línea base: código 0; mutantes KILLED: código distinto de 0 | línea base 0; los 9 mutantes devuelven código 1 del validador (campo `codigo_validador` de cada reporte) | ✓ |
| C2 | V4 falla con el intervalo corrido 10⁻⁶ (M2) | V4 falla | ✓ |

## Mutantes (WAR)

| Mutante | Qué se rompió | Chequeos que debían fallar | Observado | Veredicto |
|---|---|---|---|---|
| M1 | el cero falso: σ = 0,500001, t = 14,134725 | V3, V4, V5 | V3, V4, V5 | KILLED, como se predijo |
| M1b | solo σ = 0,500001 | V3 | V3 | KILLED |
| M2 | entrada 500 corrida +10⁻⁶ | V4 | V4 | KILLED |
| M3 | se borra la entrada 500 y se renumera | V6 | V6 | KILLED |
| M3b | se borra la entrada 1000 | V6 | V6 | KILLED |
| M4 | entrada 500 duplicada | V5, V6 | V5, V6 | KILLED |
| M5 | entradas 500 y 501 intercambiadas | V5 | V5 | KILLED |
| M6 | t_sup₅₀₀ := t_inf₅₀₁ (intervalos que se tocan) | solo V5 | V5 (V4 pasa, como se razonó) | KILLED |
| M7 | un dígito cambiado sin recalcular el hash | V1 | V1 | KILLED |

Línea base: PASS. 9 de 9 mutantes KILLED; 9 de 9 con el conjunto de chequeos que fallan **exactamente** igual al predicho (`coincide_con_prediccion: true`). Ningún sobreviviente.

## Qué chequeo atrapa cada error

| Error | Lo atrapa |
|---|---|
| σ ≠ 1/2 | V3 (solo V3, si el intervalo es verdadero: M1b); V4 y V5 solo si además el t es falso |
| intervalo que no encierra el cero | V4 |
| cero borrado o añadido | V6 (conteo contra N(T) exacto y contra K de la línea de comandos) |
| duplicado, desorden o solapamiento | V5 |
| archivo alterado sin rehacer el hash | V1 |

## Observaciones no previstas (sin interpretar)

- Que 9 de 9 mutantes coincidan con el conjunto exacto predicho es un resultado limpio, pero solo prueba que los chequeos no se solapan de forma inesperada en estos casos; no se probaron mutantes que combinen dos errores.
- Un certificado truncado con cabecera y hash recalculados para K = 999 pasaría V1…V6 contra un K = 999 en la línea de comandos: la completitud depende de que K lo fije quien valida, no el archivo. Por eso `--K` es argumento obligatorio. No se corrió como mutante.

## Qué dice y qué no dice

- **Dice:** el certificado de los primeros 1000 ceros se valida con código separado del generador; la cadena (signos opuestos + intervalos disjuntos + N(T) = 1000 exacto) implica que cada intervalo contiene exactamente un cero y que no falta ninguno hasta T = 1419,919504; el cero falso del plan (σ = 0,500001, t = 14,134725) es rechazado por tres chequeos, y cada uno de los otros 8 errores sembrados por su chequeo previsto.
- **No dice:** nada sobre la verdad de la hipótesis de Riemann: que estos 1000 ceros estén en la recta ya se sabía. FLINT genera y valida, así que un error compartido por FLINT no se vería. No es una reproducción independiente: la corrió su autor con ayuda de IA.
