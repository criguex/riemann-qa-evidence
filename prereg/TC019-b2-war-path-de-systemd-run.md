# TC019-b2 · Comparator contra `Main` en war, otra vez: el PATH de `systemd-run`

Registrado el 2026-11-30, **después** de TC019-b (que no llegó a correr Comparator) y antes de lanzar TC019-b2. Complementa a [TC019-alpoge-comparator.md](TC019-alpoge-comparator.md) (con su adenda del 30-nov), que no se edita más.

Uso de IA: lo escribe y lo corre un asistente de IA (Claude Code, Opus 5.5, en la MacBook de Cristian, con ssh a war) a pedido de Cristian Guerra. **No es una reproducción independiente.**

## Qué pasó en TC019-b

`TC019-b` (tarea `AlpogeTC019b`, `lanzar_war_b.sh`, commit `4a3d294`) corrió el 2026-11-30 de 16:43:38 a 16:46:34 UTC, con `read_ahead_kb` en 128. `entorno`, `generar`, `al_dia_con_QA` y `limpiar` salieron con 0, pero **las 8 corridas de Comparator salieron con 2 en 0,00 s**: `bash: -c: line 1: syntax error near unexpected token '('`.

La causa es un error mío en `correr_b.sh`. El prefijo de `systemd-run` lleva `-E PATH=$PATH` sin comillas dentro de un `bash -c "…"`, y el PATH de WSL incluye los directorios de Windows (`/mnt/c/Program Files (x86)/NVIDIA Corporation/PhysX/Common`, entre otros). El paréntesis rompe la sintaxis del `bash -c`. En la Mac mini (TC019-a) no se vio porque allá no hay `systemd-run` y el prefijo queda vacío. **Comparator no corrió ni una vez**: no hay ningún veredicto, y `resumen.py` marcó las 8 como INFRA «sin clasificar». El árbol de B1 quedó como estaba: `limpiar` borró `src/Supplements/QA` y sus artefactos, y `lake build --no-build Main` salió con 0. FINDINGS F25.

## Qué cambia

- `experiments/TC019/correr_b2.sh`: copia de `correr_b.sh` con **un solo cambio**: `export PATH="$HOME/.elan/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin"` (solo directorios de Linux) en vez de `"$HOME/.elan/bin:$PATH"`. Ningún otro paso cambia.
- `experiments/TC019/lanzar_war_b2.sh`: copia de `lanzar_war_b.sh` con `correr_b2.sh`, este registro e id `TC019-b2`. Tarea programada `AlpogeTC019b2`.

## Ya visto antes de este registro

- Todo lo de TC019-b (arriba): ninguna corrida de Comparator, ningún export.
- **Prueba del prefijo arreglado** (war, 2026-11-30, sin recibo): con el PATH de arriba, `systemd-run --user --wait --collect --pipe --property=RestrictAddressFamilies=~AF_UNIX -E PATH=… -E COMPARATOR_LANDRUN=… --working-directory=<árbol de B1> -- lake env sh -c '…'` sale con 0. Dentro, Lake arma su PATH y `LEAN_PATH` (11 entradas), `lean` es el de v4.33.1, abrir un socket AF_UNIX da `[Errno 97] Address family not supported by protocol`, y `systemd-run` imprime `Memory peak` al terminar. No corrí Comparator.

## Predicciones

Las de [TC019-alpoge-comparator.md](TC019-alpoge-comparator.md) para TC019-b, **sin cambios**: B0 ACCEPTED (0,7), M1 a M5 KILLED en el enunciado (0,95; M5 0,9), C1 y C2 ACCEPTED (0,85 y 0,75) y R (0,5). Se mantiene lo de la adenda: el RSS de `<paso>.time` no mide Comparator (corre bajo `systemd-run`); la memoria es `Memory peak` y el vigía.

## Reglas

Las de TC019. Si TC019-b2 se cae, se repite con otro id (`TC019-b3`) y otro registro. Anotado en `experiments/G2/corridas-repetidas.tsv`.
