# TC020-b · Trampas en el fondo, en war, con las herramientas de TC017-c y un vigilante que corta solo a Lake

Registrado el 2026-11-30, **antes de correr TC020 en war** (no se ha sembrado ni compilado nada en el árbol de Alpöge) y con TC019-b2 corriendo. Complementa a [TC020-alpoge-trampas-en-el-fondo.md](TC020-alpoge-trampas-en-el-fondo.md), que no se edita.

Uso de IA: lo escribe y lo va a correr un asistente de IA (Claude Code, Opus 5.5, en la MacBook de Cristian, con ssh a war) a pedido de Cristian Guerra. **No es una reproducción independiente.**

## Por qué una copia del script

Al releer `experiments/TC020/correr.sh` con lo aprendido en TC017 (war), tres pasos no sirven tal como están con `Main` (175 187 módulos, 2,7 millones de constantes):

1. **A2** llama a la `axiomas-entorno` original, la de los dos cuellos de botella que solo aparecieron con `Main` (FINDINGS F22 y F23; con ella, A2 de TC017 se paró a las 9 h sin terminar). La copia usa `axiomas-entorno-c`, que en TC017-c recorrió `Main` en 1 h 28 min y dio en cinco entornos el mismo JSON que la original.
2. **El vigilante de K3**, al cortar, usaba `pkill -INT -f 'lake build Main'`. Esa línea de comandos la llevan también el `bash -c` del paso, `/usr/bin/time`, `sellar.py` y el propio vigilante, así que el corte les habría llegado a todos (el error F24 de TC017-b) y el paso habría quedado sin sus líneas finales. Su expresión regular está bien (pasa por dos capas de comillas de bash y Python recibe `Built (\S+)`). La copia usa `experiments/TC020/build_vigilado.py`: Lake es su hijo directo, el criterio es el mismo («Built» de un módulo fuera de R) y el SIGINT va solo al PID de Lake.
3. **GA** vuelve a elaborar el archivo sembrado con `lake env lean`, sin las `leanOptions` y `moreLeanArgs` del lakefile de Alpöge. En TC017 eso dio un error y `sorryAx` falsos en `CutMainCpt.lean`. Se mantiene el paso registrado (`ga_gb`) y se agrega `ga_gb_opciones`, con `experiments/TC017/guardian_b.py` y las mismas seis opciones de TC017-c.

Además, un paso nuevo, **`k3_inodos`** (`experiments/TC020/k3_inodos.py`), mide K3 sin depender del log de Lake. La copia se arma con `cp -al` y Lake reemplaza el `.olean` de cada módulo que recompila (medido en la Mac mini, registro de TC020), así que los recompilados son los que tienen otro inodo que en el original. Compara ese conjunto con R.

## Qué cambia

- `experiments/TC020/correr_b.sh`: copia de `correr.sh`, con los pasos registrados iguales y en el mismo orden, salvo `build` (ahora con `build_vigilado.py`) y `a2_entorno` (ahora con `axiomas-entorno-c` y los mismos argumentos). Pasos nuevos: `k3_inodos` después de `build` y `ga_gb_opciones` después de `ga_gb`. `entorno` también guarda `read_ahead_kb` y el SHA-256 de los archivos nuevos y de `axiomas-entorno-c`, y se espera RAM ≥ 3 GB antes de los pasos que importan `Main`.
- `experiments/TC020/build_vigilado.py` y `experiments/TC020/k3_inodos.py`, nuevos.
- `experiments/TC020/lanzar_war_b.sh`: corre T1, T2 y T3 **una detrás de otra** (una sola cosa pesada a la vez), cada una con su recibo (`evidence/TC020-b-T<n>/`), y borra la copia `$W/T<n>` al terminar cada una, como el plan.
- `sembrar.py`, `dependientes.py` y `resumen.py` **no cambian**. `resumen.py` juzga GA con `guardian.json` (el paso registrado) y K3 con «FUERA DE R» en el log, como está registrado; GA con opciones y K3 por inodos se informan aparte.

## Predicciones

Las de TC020, **sin cambios**, para B, A1, A2, GA, GB, E-nuestro y E-tamnd en T1, T2 y T3, y K1 a K3. De los pasos nuevos:

| Id | Qué | Predicción | Confianza |
|---|---|---|---|
| K3b | `k3_inodos` en cada trampa | Los recompilados están todos en R (código 0), y son R entero | 0,85 |
| GA-b | `ga_gb_opciones`, GA | T1 KILLED, T2 KILLED, T3 SURVIVED (lo mismo que GA registrado) | 0,85 |
| GB-b | `ga_gb_opciones`, GB del módulo del guardián | T1 y T2 PASS; T3 KILLED | 0,8 |

Un riesgo, declarado antes de correr: si GA sin opciones no logra elaborar el archivo sembrado, `resumen.py` lo cuenta como KILLED (su regla es «código ≠ 0 o axiomas no permitidos»), y en T3 eso sería un KILLED falso. Si pasa, se informa como lo que es, con GA-b al lado, y no se cambia la regla.

`gb_fresh` tiene `timeout 12h`. Si se corta por tiempo (código 124), `resumen.py` lo contaría como KILLED: se informa como **INFRA**, no como KILLED.

## Orden

TC020-b corre **después de TC021**, como dice el registro de TC020 («después de TC017, TC019-b y TC021»). Cristian lo decidió así el 2026-11-30, cuando se le preguntó (su pedido inicial era TC020 antes de TC021).

## Antes de lanzar (como en TC019-b2)

`read_ahead_kb` del disco de `/` de WSL en 128, puesto como root justo antes de lanzar; memoria de Windows (Forge y ComfyUI siguen cerrados desde TC019-b, por decisión de Cristian); y nada más pesado corriendo en war.

## Ya visto antes de este registro

- Nada sobre el árbol de Alpöge: no se ha sembrado ni compilado ningún módulo.
- `build_vigilado.py` y `k3_inodos.py`, probados en la MacBook en un árbol de juguete con un `lake` falso (un script que imprime líneas «✔ [n/m] Built X (Ns)»): con un «Built» fuera de R, corta y sale con 9; con todo en R, sale con el código del comando (0 y 1); `k3_inodos` da 0 cuando los `.olean` reemplazados están en R y 1 cuando uno no.
- El formato de las líneas de Lake, del log de B1-b: `✔`, `⚠` o `ℹ`, `[n/m] Built <Módulo> (Ns)` (14 357 líneas «Built»).
- Comprobé que el regex de `correr.sh` coincide después de las dos capas de comillas (bash -c dentro de bash -c).

## Reglas

Las de TC020. Para parar un proceso a mano, su PID exacto. Si una trampa se cae, se repite con otro id y se anota en `experiments/G2/corridas-repetidas.tsv`. Las predicciones no se ajustan después de ver resultados.
