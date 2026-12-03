# TC017-b · La parte de war otra vez, con `axiomas-entorno` arreglada (una línea)

Registrado el 2026-11-30 (UTC), **después** de parar el paso A2 de la corrida `TC017` en war y antes de correr `TC017-b`. Complementa a [TC017-alpoge-axiomas.md](TC017-alpoge-axiomas.md), que no se edita. No confundir con [TC017-b-macmini-nombres-de-archivo.md](TC017-b-macmini-nombres-de-archivo.md) (la repetición de la Mac mini, con id `TC017-macmini-b`).

Uso de IA: lo escribe y lo corre un asistente de IA (Claude Code, Opus 5.5, subagente en la MacBook de Cristian, con ssh a war y a la Mac mini) a pedido de Cristian Guerra. **No es una reproducción independiente.**

## Qué pasó en TC017 (war)

La corrida `TC017` (tarea programada `AlpogeTC017`, `experiments/TC017/lanzar_war.sh`, commit `9814b37`) empezó el 2026-11-29 a las 19:50 UTC.

- **A1 terminó** (código 0, 59 min, la mayor parte en importar `Main`).
- **A2 no podía terminar.** `axiomas-entorno` importó `Main` (186 200 módulos en 2 638 s), contó 2 701 132 constantes y armó el grafo (236 322 623 aristas, 15 axiomas en el entorno, a los 7 570 s). Después pasó **más de 7 h** en el paso 3 (el grafo hacia atrás) sin escribir nada más, al 100 % de un núcleo, con unas 5 000 fallas de página menores por segundo: lo que cuesta reservar un arreglo nuevo de 2,7 millones de casillas (21,6 MB) por segundo.
- **La causa, comprobada en la Mac mini:** en el paso 3, `cnt := cnt.modify (i + 1) (· + cnt[i]!)`. La función que se le pasa a `modify` nombra a `cnt`, así que `cnt` no queda único y **cada vuelta copia el arreglo entero**. El paso tarda en proporción a n². Medido con la herramienta original en la Mac mini: 14 s con 125 472 constantes, 38 s con 208 503, 96 s con 289 661 y 699 s con 771 134 (TC017-macmini-b), un exponente de 2,0 a 2,2. Con las 2 701 132 constantes de `Main` y una copia por segundo, el paso tardaría unos 2,7 millones de segundos (un mes). En la Mac mini y en el humo no se notó porque los entornos eran chicos.
- Paré `axiomas-entorno` con `kill -TERM` el 2026-11-30 a las 05:57:56 UTC (el paso `a2_entorno` quedó con código 143). `correr.sh` siguió solo con A3, `copiadas` y `resumen`, como dice su regla («ningún paso se salta»). Su recibo queda como está y la corrida se anota en `experiments/G2/corridas-repetidas.tsv`.

El error es mío: escribí ese `modify` y lo probé solo en entornos chicos, donde lo cuadrático no se ve.

## Qué cambia

- **`experiments/TC017/axiomas-entorno-b/`**: copia de `axiomas-entorno/` con **un solo cambio de código**, en el paso 3: se lee `cnt[i]!` antes de modificar (`let previo := cnt[i]!; cnt := cnt.modify (i + 1) (· + previo)`), más los comentarios que lo explican. La regla de dependencias, la búsqueda, las listas guardadas, el JSON y el volcado son los mismos.
- **`experiments/TC017/correr_b.sh`**: copia de `correr.sh` con dos cambios: el paso `a2_entorno` llama a `$H/axiomas-entorno-b/…/axiomas-entorno`, y el paso `entorno` guarda además el SHA-256 de la fuente y del binario de `axiomas-entorno-b`. Los demás pasos (A1, A3 con `guardian.py` sin cambios, `copiadas` y `resumen.py` sin cambios) son los mismos, y se corren otra vez enteros para que el recibo tenga todo.
- **`experiments/TC017/lanzar_war_b.sh`**: copia de `lanzar_war.sh` con este registro previo, `correr_b.sh` y la fuente de `axiomas-entorno-b` como entradas del recibo. Id `TC017-b`, salida `evidence/TC017-b/`, tarea programada `AlpogeTC017b`.
- `axiomas-entorno-b` se compila en war en `$H/axiomas-entorno-b` (`cp -R` de la carpeta del repo y `lake build`, mismo toolchain), como `herramientas.sh` compiló la original.
- Los archivos de TC017 (`correr.sh`, `axiomas-entorno/`, `lanzar_war.sh`) no se tocan.

## Ya visto antes de este registro

- **A1 de TC017:** los 5 teoremas dan `[propext, Classical.choice, Quot.sound]` (`evidence/TC017/a1_print_axioms.tsv`).
- **A2 de TC017, hasta donde llegó:** 186 200 módulos, 2 701 132 constantes, 236 322 623 aristas y **15 axiomas en el entorno** (la misma cantidad que en el entorno de `import Statements` en la Mac mini). No se vieron sus nombres, ni ningún axioma recalculado, ni las listas guardadas.
- **A3 de TC017, hasta este registro:** en `src/Main.lean`, GA marcó solo `GUARDIAN_RHTIPO riemannHypothesis` (lo esperado), K3 respondió y GB dio PASS. Los otros dos archivos seguían corriendo.
- **Equivalencia de `axiomas-entorno-b` con la original, en la Mac mini** (mismo toolchain v4.33.1, binario `eb5a89bd…46fe`): con los mismos argumentos, el JSON (sin el campo `segundos`) sale **idéntico** en el control de K1 y K2 (`TrampaUsa`, contra `evidence/TC017-macmini-b/control.json`), en `import Statements` de la copia con caché (771 134 constantes, contra `evidence/TC017-macmini-b/h6_cache.json`) y en `Mathlib.Logic.Basic`, `Mathlib.Topology.Basic` y `Mathlib.Analysis.Normed.Field.Basic`. El volcado de `Statements` tiene el mismo SHA-256 que el de TC017-macmini-b (`b64a60e5…432c`). Tiempos del grafo y los axiomas: 3, 7 y 15 s en las tres de Mathlib (antes 14, 38 y 96 s) y 250 s en `Statements` (antes 699 s). Estas pruebas no tienen recibo: son la comprobación previa, y se declaran aquí.
- **Cambios en el entorno de war durante TC017** (solo de rendimiento; no cambian ningún resultado): `read_ahead_kb` del disco de WSL (`/dev/sdd`) bajado de 8 192 a 128 el 2026-11-29 a las 22:52 UTC (sigue así para TC017-b); `vm.swappiness` en 10 entre las 01:05 y las 01:07 UTC (volvió a 60); `drop_caches` una vez a las 02:57 UTC. Los tres se hicieron con TC017 corriendo, para entender por qué A2 no avanzaba.

## Predicciones

Las de [TC017-alpoge-axiomas.md](TC017-alpoge-axiomas.md), **sin cambios**: H1 (0,85), H2 (0,9), H3a (0,95), H3b (0,85), H3c (0,85), H4 (0,8), H5a (0,7), H5b (0,9), H5c (0,85), H7 (0,75), K3 y M. H6, K1 y K2 son de la Mac mini y ya están hechos (TC017-macmini-b).

Además, sin confianza numérica: A1 de TC017-b da lo mismo que A1 de TC017.

## Reglas

Las de TC017. Antes de lanzar se miran la RAM libre de WSL y la de Windows (memoria comprometida incluida: en TC017, con WSL lleno, Windows quedó con unos 3 GB de memoria virtual libre y sshd cortó conexiones durante 9 min). Si TC017-b se cae, se repite con otro id (`TC017-c`) y otro registro. Las predicciones no se ajustan después de ver resultados. Ningún archivo de un recibo se mueve.

## Qué NO dice

Lo mismo que TC017. Además: que la herramienta original diera resultados equivocados. Daba los mismos, solo que en un tiempo que crece con n²; lo que se arregla es el tiempo.
