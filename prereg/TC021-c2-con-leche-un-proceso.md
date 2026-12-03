# TC021-c2 · con-leche otra vez: X en un solo proceso, limitado a los 5 teoremas

Registrado el 2026-12-03 (UTC), **después** de que TC021-c se cortara y **antes** de correr TC021-c2. Complementa a [TC021-c](TC021-c-con-leche.md), que no se edita.

Uso de IA: lo escribe y lo corre un asistente de IA (Claude Code, Opus 5.5, en la MacBook de Cristian, con ssh a war). **No es una reproducción independiente.**

## Qué pasó en TC021-c

`TC021-c` (tarea `AlpogeTC021c`, commit `95e679a`) empezó el 2026-12-03 a las 01:42 UTC.

- **Salieron como se predijo:** C0 (con-leche lee los `.olean` de v4.33.1: `Statements`, código 0), K0 (export JSON: base 0, mutante 1) y K1 (`.olean`: el módulo bueno 0, el de la declaración que se saltó el kernel 1).
- **X (`--schedule`, todo el cierre de `Main`) no podía terminar a tiempo:** a los 1 562 s llevaba 405 módulos (0,2 %), con 9 procesos y 16 GB de RSS en total, y el propio con-leche estimaba **8 días y 11 horas** (`x_main.tsv`). Cada proceso carga todas las importaciones de su módulo.
- **WSL se reinició** el 2026-12-03 a las 02:13:56 UTC (21:13:56 en Colombia; `uptime -s` y `journalctl --list-boots` en war), con X corriendo. La última muestra del vigía es de las 02:12:11 UTC (28 GB disponibles, 1,7 GB de swap). Unos dos minutos antes yo había parado y deshabilitado la tarea de Windows `ADN-Generation-Server` (otro proyecto; Cristian pidió apagarla hasta el viernes). **No sé si una cosa causó la otra:** el código de ADN no llama a `wsl`, y los registros de Windows de esos minutos solo muestran que el conmutador de Hyper-V volvió a crear la red de la máquina nueva. Todos los procesos de la corrida murieron: `x_main.tsv` no tiene líneas de cierre y no hay recibo de `evidencia.py`. El árbol de B1 no se tocó (X solo lee y `generar` no había corrido).

## Qué cambia

- **X se reemplaza por X2:** `con-leche --olean --progress --constant=riemannHypothesis --constant=riemannZeta_eq_zero_re --constant=LFunction_ne_zero_of_half_lt_re --constant=LFunction_eq_zero_re --constant=LFunction_eq_zero_re_of_isPrimitive --search-path=… -- Main`: un solo proceso que revisa los 5 teoremas y todo lo que mencionan, que es lo que también revisaron TC021 y Comparator. Corre con el mismo freno (`freno_b.py`: swap libre bajo 2 GB durante 30 min, o log sin crecer en 60 min).
- `experiments/TC021-c/correr_b.sh`: copia de `correr.sh` con ese único cambio en el paso de X (que pasa a llamarse `x2_cinco`); los demás pasos, iguales y en el mismo orden (C0, K0, K1, X2, generar, CMP, CM1, limpiar, resumen). `resumen_b.py`: copia de `resumen.py` que lee `x2_cinco` en vez de `x_main`. `lanzar_war_b.sh`: id `TC021-c2`, tarea `AlpogeTC021c2`.
- Mismo límite: todo termina antes del viernes 2026-12-04 a las 23:00 hora de Colombia.

## Predicciones

Las de TC021-c para C0, K0, K1, CMP, CM1 y R, **sin cambios**. Para X2:

| Id | Qué | Predicción | Confianza |
|---|---|---|---|
| X2 | con-leche sobre los 5 teoremas de `Main` y todo lo que mencionan, en un proceso | Código 0 | 0,65 |
| R-X2 | Memoria de X2 | No lo frena el swap | 0,6 |

## Ya visto antes de registrar

Todo lo de TC021-c (arriba). No he corrido con-leche con `--constant` ni en modo de un solo proceso sobre nada de Alpöge.

## Adenda 1 · 2026-12-03, antes de correr

Después de registrar lo de arriba encontré la causa inmediata de la caída de TC021-c: **C: de war se llenó** (evento Volsnap 24 a las 02:13:04 UTC), el swap de WSL (un disco virtual en C:) dio errores de lectura y el kernel de WSL entró en pánico a las 02:13:45 UTC (`evidence/TC021-c/infra-kernel-panic.txt`; F31). No sé qué llenó el disco. Cambios, ninguno en las predicciones:

- Los pasos corren con `experiments/TC021-c/freno_c.py` (copia de `freno_b.py`) en vez de `freno_b.py`. Agrega una sola condición: si `/mnt/c` tiene menos de 8 GB libres, manda SIGTERM al grupo del paso, SIGKILL a los 5 s si queda algo, y sale con 75 (INFRA). Revisa cada 5 s en vez de cada 60 (las otras dos condiciones siguen midiendo en minutos). Probado en la MacBook: con un umbral imposible frena al instante (75); con uno bajo devuelve el código del comando (3 y 0).
- El vigía de `lanzar_war_b.sh` agrega una columna, `c_libre_gb` (GB libres de `/mnt/c`).
- Con unos 33 GB libres en C: y el freno en 8 GB, el swap de WSL puede crecer unos 25 GB. Si X2 necesita más, el freno la para y es INFRA, no un rechazo.
