# TC017-b · La parte de la Mac mini otra vez, con los nombres de archivo corregidos

Registrado el 2026-11-25 (hora de Colombia; 2026-11-26 03:5x UTC), **después** de parar la primera corrida `TC017-macmini` y antes de correr `TC017-macmini-b`. Complementa a [TC017-alpoge-axiomas.md](TC017-alpoge-axiomas.md), que no se edita.

Uso de IA: lo escribe y lo corre un asistente de IA (Claude Code, Opus 5.5, subagente en la MacBook de Cristian, con ssh a la Mac mini) a pedido de Cristian Guerra. **No es una reproducción independiente.**

## Qué pasó en TC017-macmini

`experiments/TC017/correr_macmini.sh` tiene dos pasos donde el comando escribe en el **mismo archivo** que el log sellado de su paso (`sellar.py` escribe en `$OUT/<paso>.tsv`):

- `paso h6_cache … --volcar $OUT/h6_cache.tsv` (y lo mismo con `h6_fuente`): `axiomas-entorno` abre ese archivo con `IO.FS.Handle.mk f .write` (lo trunca) y escribe el volcado de 771 134 líneas, mientras `sellar.py` sigue escribiendo el tiempo y la salida de `/usr/bin/time -l` en su propia posición. El volcado y el log quedan mezclados: es el error F15 de TC022a, repetido.
- `paso h6_diferencias … > $OUT/h6_diferencias.tsv`: el mismo choque con la salida de `comm`.

Lo vi a los 40 s de la corrida, mirando la carpeta por ssh (el primer paso pesado todavía no había escrito el volcado), y la paré con `kill -TERM` (a las 03:45:21 UTC). `tools/evidencia.py` murió con ella: **no hay recibo** (`TC017-macmini.run.json` no existe). La carpeta `evidence/TC017-macmini/` queda como estaba, con una nota. No se había creado `~/Projects/tc017-control`.

El error es mío: la prueba de humo de TC017 corrió `axiomas-entorno` suelto sobre el juguete, nunca `correr_macmini.sh` entero, y no revisé los nombres al lanzar.

## Ya visto antes de este registro

Solo dos líneas del primer paso pesado, sobre la copia con caché: `importado Statements: 10499 módulos en 37 s` y `771134 constantes`. El paso `entorno` (versiones y SHA-256). Nada de axiomas, ni de la fuente, ni de los controles.

## Qué se corre

- `experiments/TC017/correr_macmini_b.sh`: copia de `correr_macmini.sh` con **tres cambios de nombre**, nada más: los volcados van a `h6_cache_volcado.tsv` y `h6_fuente_volcado.tsv`, y el paso que compara se llama `h6_comm` (su salida sigue siendo `h6_diferencias.tsv`, que es lo que lee `resumen.py`). Los pasos `h6_cache` y `h6_fuente` conservan el nombre porque `resumen.py` mira sus códigos. `correr_macmini.sh` y `resumen.py` no se tocan.
- Mismas copias (TC018 con caché y TC022a/B desde la fuente, solo lectura), misma herramienta (`axiomas-entorno`, el mismo binario), mismas constantes `--extra`, mismo `LEAN_NUM_THREADS=4` y la carpeta de los controles en el mismo lugar (`~/Projects/tc017-control`, que no llegó a existir).
- Recibo: `tools/evidencia.py --id TC017-macmini-b`, con la terminal grabada por asciinema, desde `experiments/TC017/lanzadores-macmini/tc017-macmini-b-lanzar.sh`, en la Mac mini, sobre el clon `~/Projects/riemann-qa-evidence-macmini` con este registro ya commiteado.

## Predicciones

Las de H6, K1 y K2 en [TC017-alpoge-axiomas.md](TC017-alpoge-axiomas.md), **sin cambios**: H6, axiomas recalculados iguales en todas las constantes comunes de caché y fuente, también en las 4 declaraciones de TC022a con otra prueba (0,9); K1 y K2 responden. Lo demás de TC017 (H1 a H5, H7, K3, M) es de war.
