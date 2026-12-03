# TC017-c · La parte de war por tercera vez: `axiomas-entorno` sin el segundo cuello de botella, y A3 con las opciones del lakefile

Registrado el 2026-11-30 (UTC), **después** de parar el paso A2 de `TC017-b` en war y antes de correr `TC017-c`. Complementa a [TC017-alpoge-axiomas.md](TC017-alpoge-axiomas.md) y a [TC017-b-war-axiomas-entorno-lineal.md](TC017-b-war-axiomas-entorno-lineal.md), que no se editan.

Uso de IA: lo escribe y lo corre un asistente de IA (Claude Code, Opus 5.5, subagente en la MacBook de Cristian, con ssh a war y a la Mac mini) a pedido de Cristian Guerra. **No es una reproducción independiente.**

## Qué pasó en TC017-b (war)

`TC017-b` (tarea `AlpogeTC017b`, `lanzar_war_b.sh`, commit `ce4e6b5`) empezó el 2026-11-30 a las 06:35 UTC, con `read_ahead_kb` en 128 (ver TC017-b).

- **A1 terminó** en 7,5 min (en TC017 fueron 59 min; la diferencia es el `read_ahead_kb`): los 5 teoremas, `[propext, Classical.choice, Quot.sound]`, igual que en TC017.
- **A2 tampoco podía terminar.** `axiomas-entorno-b` importó `Main` en 335 s, contó 2 701 132 constantes y armó el grafo (236 322 623 aristas, 15 axiomas) a los 2 015 s, y después pasó **más de 70 min** sin escribir nada, con unas 10 000 fallas de página menores por segundo.
- **La causa, medida en la Mac mini:** `moduloDe` (el módulo de una constante) usa `env.header.moduleNames`, y en Lean v4.33.1 eso es una función, no un campo: `EnvironmentHeader.moduleNames header = header.modules.map (·.module)` (`Lean/Environment.lean`, línea 182). **Arma un arreglo con todos los módulos en cada llamada**, y `moduloDe` se llama una vez por constante en cada recorrido (contar por origen para cada axioma, el cierre, los módulos generados, el conteo por origen y el volcado). Medido con un recorrido de todas las constantes: `getModuleIdxFor?` solo, 17 ms con 289 661 constantes y 70 ms con 771 134; con `moduloDe`, 5 980 ms y 90 243 ms. En `Main` hay 186 200 módulos: cada llamada copia 186 200 punteros, y un recorrido de 2,7 millones de constantes tardaría días.
- Paré `axiomas-entorno-b` el 2026-11-30 a las 08:29:31 UTC. **Error mío al pararlo:** el `pgrep -f` que usé encontró cuatro procesos (el binario y, por su línea de comandos, también `/usr/bin/time`, `sellar.py` y `lake env`) y `kill -TERM` les llegó a los cuatro. Por eso `a2_entorno.tsv` de TC017-b no tiene las líneas finales (`# fin_s`, `# codigo_salida`) y `a2_entorno.time` quedó vacío; `codigos.txt` sí dice 143. `correr_b.sh` siguió con A3, `copiadas` y `resumen`.

En la Mac mini no se notó porque `Statements` tiene 10 499 módulos y el humo menos: con 186 200, el costo por llamada es 18 veces mayor y el número de llamadas, 3,5 veces.

## Qué cambia

- **`experiments/TC017/axiomas-entorno-c/`**: copia de `axiomas-entorno-b/` con **un cambio más**, en `main`, justo después de importar: `let nombresMod := env.header.moduleNames` (una sola vez) y un `moduloDe` local que tapa al global y usa ese arreglo (`match env.getModuleIdxFor? c with | some i => nombresMod[i.toNat]! | none => .anonymous`, lo mismo que el global). Ningún otro cambio de código.
- **`experiments/TC017/guardian_b.py`**: copia de `experiments/TC011-lean/guardian.py` que acepta `--opcion=<arg>` (repetible) y pasa esos argumentos a `lean` en el paso GA. Nada más. El original no se toca.
- **`experiments/TC017/correr_c.sh`**: copia de `correr_b.sh`. El paso `a2_entorno` usa `axiomas-entorno-c`; el paso `entorno` guarda el SHA-256 de su fuente y su binario y el de `guardian_b.py`; y hay **un paso nuevo, `a3b_guardian_opciones`**, después de `a3_guardian`: `guardian_b.py` sobre los mismos tres archivos con las opciones del lakefile de Alpöge (`-DautoImplicit=false -DrelaxedAutoImplicit=false -DmaxSynthPendingDepth=3 -Dpp.unicode.fun=true -DmaxHeartbeats=4000000 --tstack=400000`), en `$HOME/tc017-guardian-tmp-b`. Los pasos de `correr.sh` siguen iguales y en el mismo orden; `resumen.py` no cambia y no lee el paso nuevo.
- **`experiments/TC017/lanzar_war_c.sh`**: copia de `lanzar_war_b.sh` con este registro, `correr_c.sh`, `axiomas-entorno-c` y `guardian_b.py` como entradas, y `a3b_guardian.json` como resultado. Id `TC017-c`, salida `evidence/TC017-c/`, tarea programada `AlpogeTC017c`.

### Por qué el paso nuevo

En TC017, A3 dio en `CutMainCpt.lean` un error de elaboración en la línea 862 (`norm_nonneg`: «Application type mismatch», `SeminormedAddGroup.toNorm` contra `ContinuousLinearMap.hasOpNorm`) y, por ese error, `sorryAx` en 4 declaraciones `…Cpt`. B1-b compiló ese mismo archivo sin errores. La diferencia: `guardian.py` elabora con `lake env lean`, que **no aplica** las `leanOptions` del lakefile de Alpöge (entre ellas `maxSynthPendingDepth = 3`), y `lake build` sí. El paso nuevo mide A3 con esas opciones. A3 tal cual (sin opciones) se sigue corriendo y H7 se juzga con él, como está registrado.

## Ya visto antes de este registro

- Todo lo de TC017 y TC017-b (ver sus registros): A1 de las dos corridas; A2 hasta el grafo (2 701 132 constantes, 236 322 623 aristas, 15 axiomas; ningún nombre ni axioma recalculado); A3 de TC017 entero: `Main.lean`, GA marca solo `riemannHypothesis` (tipo RH) y GB PASS; `MainTheorems.lean`, GA marca solo `rhOfAll` (tipo RH) y GB PASS; `CutMainCpt.lean`, el error de la línea 862 y `sorryAx` en `…block_growth_bound_of_compact_coefCpt`, `…germ_data_top_levelCpt`, `…germ_truncation_positiveCpt` y `…GT.germDataTopAll_of_partsCpt`. Con eso, H7 tal como está registrada **ya se sabe que falla**. `copiadas` de TC017: «copied 21 declarations» en el log de B1-b y 24 teoremas `…Cpt` escritos a mano.
- **Diagnóstico sin recibo (war, 2026-11-30 06:3x UTC):** el mismo `Guardian/F2.lean` que armó `guardian.py` (la copia de `CutMainCpt.lean` con el epílogo), elaborado con las seis opciones de arriba: código 0, 0 errores, 82 declaraciones auditadas, ningún `sorryAx` (75 con los tres axiomas permitidos y 7 solo con `propext`), en 15 s; sin las opciones: código 1, el error de la línea 862 y `sorryAx` en 4. `leanchecker -v Guardian.F2` sobre el `.olean` elaborado con opciones: código 0 en 62 s.
- **Equivalencia de `axiomas-entorno-c`, en la Mac mini** (binario `2d7c053d…dfd5`): con los mismos argumentos, el JSON (sin `segundos`) sale idéntico al de la original en el control de K1 y K2, en `import Statements` (contra `evidence/TC017-macmini-b/h6_cache.json`) y en `Mathlib.Logic.Basic`, `Mathlib.Topology.Basic` y `Mathlib.Analysis.Normed.Field.Basic`; el volcado de `Statements` tiene el mismo SHA-256 (`b64a60e5…432c`). `Statements` tarda 94 s en total (la original, 926 s; la `-b`, 474 s).

## Predicciones

Las de [TC017-alpoge-axiomas.md](TC017-alpoge-axiomas.md), **sin cambios**, para A1, A2 y A3 (H1 a H5, H7, K3 y M). Del paso nuevo, A3-b, con lo ya visto:

| Id | Qué | Predicción | Confianza |
|---|---|---|---|
| H7b-1 | `Main.lean` y `MainTheorems.lean` con opciones | GA marca solo la declaración de tipo RH de cada uno (`riemannHypothesis`, `rhOfAll`), sin errores ni axiomas no permitidos; GB PASS | 0,9 |
| H7b-2 | `CutMainCpt.lean` con opciones | GA: código 0, 0 errores, 82 declaraciones, solo axiomas permitidos; GB PASS | 0,9 |
| H7b-3 | Código de `guardian_b.py` | 2, porque su control de línea base exige que no haya marcas y hay dos de tipo RH | 0,9 |

## Reglas

Las de TC017 y TC017-b. Esta vez, para parar un proceso se usa su PID exacto, no `pgrep -f`. Si TC017-c se cae, se repite con otro id (`TC017-d`) y otro registro. Las predicciones no se ajustan después de ver resultados. Ningún archivo de un recibo se mueve.

## Qué NO dice

Lo mismo que TC017. Además: que las herramientas originales dieran resultados equivocados (dan los mismos, en un tiempo que no sirve con 2,7 millones de constantes y 186 200 módulos), ni que `guardian.py` esté mal en el proyecto para el que se hizo (TC011, que no tiene `leanOptions`).
