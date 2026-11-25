# Cambio G1 · Guardián de recibos (chequeo 2 de `verificar.py`): lo que no se versiona por diseño y los scripts con su versión en git

Registrado el 2026-11-25, antes de correr las trampas de abajo.

Uso de IA: este registro, el cambio del guardián y el script de trampas los escribe un asistente de IA (Claude, sesión en la nube) a pedido de Cristian Guerra. Las predicciones salen del razonamiento del asistente y de leer los recibos; por eso se ponen a prueba.

## Por qué se cambia un guardián después de ver su falla

Desde el commit `22b7758`, el chequeo 2 de `verificar.py` da FALLA en local y en el CI. En `06c347c` eran 46 problemas:

- **42** son archivos que por diseño no están en git: los binarios de Rust bajo `target/`, la tabla `zeros6.gz` de Odlyzko (14 MB), y las cachés y salidas grandes de FLINT y del motor propio. El recibo guarda su SHA-256, pero en otra máquina no existen.
- **4** son los recibos `TC009-a` a `TC009-d`: su script, `experiments/TC009/tc009.py`, cambió después de correr (hallazgo F2 de [FINDINGS.md](../FINDINGS.md)).

El orquestador no cambió el guardián por su cuenta: propuso opciones el 25-nov (07:24 y 07:31 UTC), y Cristian respondió «A en las dos, dale». Eso fija:

1. **CI:** solo el trabajo de Python 3.9 corre en `ubuntu-24.04`. No es parte de este registro; va en `.github/workflows/verificar.yml`.
2. **Guardián, opción A:** lo que no se versiona por diseño da aviso, y todo archivo versionado sigue dando FALLA, con trampas que lo prueben. Para TC009, también la opción A: buscar en git la versión exacta que corrió; si no la encuentra, sigue siendo FALLA.

Cambiar un guardián después de ver su falla es justo lo que el método pide no hacer a escondidas. Por eso hay este registro, trampas que deben fallar y una entrada en FINDINGS.md.

## La regla nueva

Para cada archivo que cita un recibo (salidas, entradas y resultados) y que falta o no coincide con su SHA-256:

1. **Fuera de los datos** (no empieza por `evidence/`, `experiments/`, `prereg/` ni `plan-externo/`): aviso. Esta regla ya existía y no cambia.
2. **Lo deja fuera de git un `.gitignore` que está dentro de los datos:** aviso, con la regla (archivo:línea) y el SHA-256 del recibo. Esos `.gitignore` están en el manifiesto de Merkle, así que cambiarlos se nota en el chequeo 3. El lector de reglas acepta solo el subconjunto que usa el repo (nombre o comodín, barra final, barra inicial). Una regla que no entiende, como una negación `!`, `**` o una barra en el medio, da FALLA.
3. **Una entrada que existe pero cambió, fuera de `evidence/`** (scripts de `experiments/`, `prereg/` o `plan-externo/`): se busca con `git cat-file` el archivo en el commit que guarda el recibo (`repo.commit`). Si tiene el mismo SHA-256, da aviso: «la versión que corrió está en git». Si no hay git, falta el historial o no coincide, da FALLA.
4. **Todo lo demás da FALLA**, como antes. En particular: un archivo versionado que falta (aunque git lo tenga), cualquier cambio en `evidence/`, y cualquier salida o resultado distinto.

La huella no cambia de fórmula: sigue usando OK o FALLA y el mismo «valor» del chequeo 2. Los avisos no entran en la huella.

## Declaraciones

- **El código del guardián se escribió antes que este registro**, y se corrió una vez como prueba de humo sobre el repo real (`06c347c` más los cambios sin commitear), con Python 3.13.18 y 3.9.25:
  - El chequeo 2 dio OK, con 67 avisos: 42 no versionados por diseño, 4 versiones encontradas en git (TC009-a a TC009-d), 2 de «código fuera de los datos» (los recibos de TC011-datos y TC012 citan `verificar.py`, que acaba de cambiar), 11 recibos con cambios sin commit y 8 archivos fuera del repo.
  - Antes de agregar `experiments/G1/`, la huella fue `06F0-23CF-368B`. Con el script nuevo y sin manifiesto nuevo, fue `03E2-5754-D37C` en las dos versiones de Python.
  - Por eso la línea base C0 **no es una predicción ciega: es un control**. Las trampas C1 y M1 a M7 no se corrieron antes de este registro.
- Para fijar las predicciones se leyeron los recibos (qué archivos cita cada uno) y git (si la versión de cada entrada está en el commit de su recibo):
  - `TC010-b` y `TC010-c` citan `experiments/TC010/tc010.py`, y git lo tiene igual en `971d684` y `6b6b580`.
  - `evidence/TC009/primos_1024.txt` está igual en `c6bd29c`, el commit de TC009-c.
  - `evidence/TC006/tc006.json` lo citan TC006, TC008 y TC008-M1.
  - `experiments/TC003D/datos/zeros6.gz` lo citan TC003D-M6, TC003D-M7 y TC003D-real.
  - Ninguno de los archivos de las trampas está en una lista `SHA256SUMS` ni `.sha256`.
- No se cambia ningún recibo, resultado ni archivo de evidencia que ya exista. El manifiesto de Merkle se regenera en el mismo commit que este registro, para incluirlo junto con el script.

## Copias

Las trampas se aplican sobre copias del commit de la corrida, nunca sobre el repo:

- **Con git:** `git worktree add --detach`, que ve el historial. Es lo que ve el CI con `fetch-depth: 0`.
- **Sin git:** `git archive` del mismo commit, sin `.git`, como un ZIP bajado de GitHub.

En ninguna de las dos están los archivos ignorados, igual que en el CI.

## Casos

| Caso | Copia | Trampa | Chequeo 2 | `verificar.py` completo |
|---|---|---|---|---|
| C0 | con git | ninguna (control) | OK, 0 problemas. Avisos: 42 no versionados, 4 en git, 2 código fuera de los datos, 11 sin commit, 8 fuera del repo | exit 0; los 6 chequeos OK |
| C1 | sin git | ninguna | FALLA, 4 problemas: los recibos TC009-a a d con `experiments/TC009/tc009.py`, «no se pudo buscar en git». Avisos como C0, con 0 en git | exit 1; solo falla el chequeo 2 |
| M1 | con git | 1 bit volteado en `evidence/TC006/tc006.json` | FALLA, 3 problemas que lo nombran (TC006 como resultado; TC008 y TC008-M1 como entrada) | exit 1; fallan el 2 y el 3 (Merkle) |
| M2 | con git | 1 bit volteado en `evidence/TC009/primos_1024.txt`. Git tiene la versión que leyó TC009-c, pero es evidencia | FALLA, 2 problemas (TC009-a como resultado, TC009-c como entrada): la búsqueda en git no se aplica a `evidence/` | exit 1; fallan el 2 y el 3 |
| M3 | sin git | 1 bit volteado en `experiments/TC010/tc010.py` | FALLA, 6 problemas: los 4 de C1 más TC010-b y TC010-c, todos con «no se pudo buscar en git» | exit 1; fallan el 2 y el 3 |
| M4 | con git | el mismo bit volteado | OK, 0 problemas, 6 en git (4 de TC009 y 2 de TC010). **Sobrevive por diseño** (opción A): la versión que corrió está en git con el mismo SHA-256 | exit 1: lo atrapa el chequeo 3 (Merkle). En el total, KILLED |
| M5 | con git | se borra la regla `datos/` de `experiments/TC003D/.gitignore` | FALLA, 3 problemas «falta experiments/TC003D/datos/zeros6.gz» (TC003D-M6, M7 y real); 39 no versionados | exit 1; fallan el 2 y el 3 |
| M6 | con git | se agrega `!zeros6.gz` a `evidence/TC003/.gitignore` | FALLA por error: «no sabe leer esta regla de .gitignore» | exit 1; fallan el 2 y el 3 |
| M7 | con git | se borra `experiments/TC010/tc010.py` | FALLA, 2 problemas «falta experiments/TC010/tc010.py» (TC010-b y c), aunque git lo tenga: lo versionado que falta no se busca en git | exit 1; fallan el 2 y el 3 |

En todos los casos, los chequeos 1, 4, 5 y 6 dan OK.

## Controles (si no responden, G1 es INVÁLIDA y se publica así)

| | Control | Debe responder |
|---|---|---|
| C0 | Línea base con git (tabla de arriba) | Los 6 chequeos OK |
| C2 | Árbol real intacto | La raíz de Merkle del árbol real (sin `evidence/G1/`) es igual antes y después de las trampas |
| C3 | El lector de `.gitignore` contra git | Para cada ruta de los datos que cita un recibo, más 8 rutas de prueba, `no_versionado()` dice lo mismo que `git check-ignore -q --no-index`: 0 diferencias |

## Regla de veredicto

- Cada trampa es **KILLED** si el chequeo predicho da FALLA y sus problemas nombran lo predicho. Si no, es **SURVIVED**. M4 se predice SURVIVED en el chequeo 2 y KILLED en el total.
- Cada caso se compara campo por campo con la tabla: código de salida, estado de los 6 chequeos, número de problemas, líneas que nombran cada archivo y avisos por tipo. Una diferencia se publica como predicción fallida. El código no se cambia para que coincida.
- Si G1 falla en algo, el guardián nuevo no se adopta en silencio: se publica y la decisión vuelve a Cristian.

## Qué NO dice

- No demuestra que el guardián atrape cualquier cambio: prueba los 7 de la tabla.
- Lo que da aviso por no estar versionado no se puede comprobar en otra máquina: el recibo guarda su SHA-256 y nada más.
- Sin git, por ejemplo en un ZIP bajado de GitHub, los 4 recibos de TC009 dan FALLA. Es lo que eligió la opción A.

## Evidencia que se guarda

`evidence/G1/`: el recibo de `tools/evidencia.py` (`G1.run.json`, `.out`, `.err`) y `G1.json`, con cada caso, lo predicho, lo observado y las diferencias, y los controles C2 y C3.
