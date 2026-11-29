# Prueba TC012 · Resultados

Registro previo: [prereg/TC012-reproducibilidad.md](../../prereg/TC012-reproducibilidad.md), commit `ba7cc8d`, hecho antes de escribir `verificar.py` y el script.
Ejecutada el 2026-11-25 en un contenedor Linux x86_64 (`Linux-6.18.44-fc-v880-x86_64-with-glibc2.39`). Corrió un asistente de IA (Claude) a pedido de Cristian Guerra. Recibo: `evidence/TC012/TC012.run.json` (commit del repo `e83723a`, `cambios_sin_commit: false`, 28,26 s). Salidas: `TC012.out`, `.err`, `.json`.

Corrección del plan que se implementa: DEF-13 de [REVISION.md](../../plan-externo/v1.0/REVISION.md). No se compara ningún binario: se compara la huella que `verificar.py` calcula de los datos.

**Commit exportado:** `e83723a8095f7dea4c81d99efc984d445d581d47`. **Versión de los datos:** `d78c9d0d26e7`. **Huella:** `F6D7-A505-EE09`.

## Declaraciones

- **Humo antes de la corrida registrada:** el script se corrió una vez sobre una copia, antes de que existiera el manifiesto de Merkle publicado. Dio exit 1 en todas las corridas (falla de Merkle esperada) y la misma huella `D60E-EE15-B6CD` en las nueve, y mostró el mismo patrón de mutantes. No forma parte de los resultados.
- **Python 3.9 sí se consiguió gratis:** `uv python install 3.9` bajó CPython 3.9.25 a una carpeta propia (no a `venv-rh`). Intérpretes usados: 3.13.18 (`venv-rh`), 3.12.3 (`/usr/bin/python3.12`) y 3.9.25 (uv). Cada uno con otra cadena `sys.version` (control C4).
- **Semilla de hash:** salvo en el eje «semilla», todas las corridas usan `PYTHONHASHSEED=0` (fija). El eje «semilla» usa `1`, `random` y `random`.
- **No comprobado aquí:** GitHub Actions (H3). No hay `git push` en esta sesión.

## Hipótesis

| | Predicción registrada | Observado | Veredicto |
|---|---|---|---|
| H1 · entre versiones | Misma huella con Python 3.13, 3.12 y 3.9; chequeos OK | `F6D7-A505-EE09` en las tres y en la repetición; 6 de 6 chequeos OK en cada una; exit 0 | **REPRODUCIBLE** |
| H2 · entre entornos | Misma huella con otra zona horaria y locale, con semillas de hash distintas y con una ruta con espacios y «ñ» | `F6D7-A505-EE09` en las 9 corridas (3 intérpretes, repetición, `TZ=Asia/Tokyo LC_ALL=C`, semillas 1, random, random, ruta con espacios y «ñ») | **REPRODUCIBLE** |
| H3 · GitHub Actions | En `ubuntu-latest`, con Python 3.9, 3.12 y 3.13, misma huella que la local para el mismo commit | no comprobable aquí | **PENDIENTE**: la comprueba el orquestador después de un push |

## Controles

| | Qué | Observado | Resultado |
|---|---|---|---|
| C1 | Un bit volteado en `evidence/C/M3.json` de la copia | huella `A496-C22A-7E4E` (cambia), recibos FALLA, exit 1 | responde |
| C2 | Solo cambia la fecha de modificación de todos los archivos | misma huella `F6D7-A505-EE09` | responde |
| C3 | Comparador: iguales y distintas | REPRODUCIBLE y DIVERGE | responde |
| C4 | Intérpretes distintos de verdad | tres cadenas `sys.version` distintas | responde |

Los cuatro respondieron: la prueba es **válida**.

## Mutantes del verificador

| Mutante | Qué se hizo | Predicción | Observado | Veredicto |
|---|---|---|---|---|
| M1 | la huella incluye `platform.python_version()` | KILLED por el eje intérprete | KILLED; diverge solo el eje intérprete (3 huellas) | coincide |
| M2 | la huella incluye `time.time_ns()` | KILLED por la repetición | KILLED; las 9 corridas dan 9 huellas distintas | coincide |
| M3 | la huella se arma iterando un `set` sin ordenar | KILLED **solo** si varía `PYTHONHASHSEED`; con semilla fija sobreviviría | KILLED; divergen los ejes semilla **e intérprete** | el veredicto coincide; la parte «con semilla fija sobreviviría» **falló**: con semilla fija 0, Python 3.9 dio otra huella que 3.12 y 3.13 |
| M4 | la huella incluye la ruta absoluta | KILLED por el eje ruta | KILLED; diverge solo el eje ruta | coincide |
| M5 | la huella incluye `platform.system()` | SURVIVED (todo es Linux) | SURVIVED; una sola huella en las 9 corridas | coincide; **punto ciego declarado** |

**Puntaje WAR:** 4 de 5 mutantes muertos; el sobreviviente (M5) es el que se predijo.

## Observaciones no previstas (se registran sin interpretar)

- **M3:** con la semilla de hash fija (`PYTHONHASHSEED=0`), el orden de iteración del `set` coincidió entre 3.12 y 3.13 y fue distinto en 3.9. La causa **no se investigó** (**sin confirmar**; una hipótesis es que cambió la función de hash de cadenas entre versiones). Lo que sí se ve: un guardián que solo variara la semilla, sin variar el intérprete, habría dejado pasar un error distinto del que se pensaba.
- **M2:** la hora no solo diverge con la repetición, sino en todos los ejes; con un mutante tan fuerte, cualquier comparación entre dos corridas lo mata.
- **M5, el sobreviviente:** una huella que dependa del sistema operativo no se ve con corridas todas Linux. Tampoco la vería el CI con solo `ubuntu-latest`. Para cerrar este punto ciego hacen falta los equipos macOS y Windows del autor; el repo hermano `scientific-qa-evidence` los corre en CI, aquí no se hace por costo (macOS cuesta 10 veces los minutos de Linux en repos privados; fuente: la indicación de Cristian en esta sesión; precio exacto **sin confirmar**).

## Qué dice y qué no dice

- **Dice:** `verificar.py` da la misma huella `F6D7-A505-EE09` con Python 3.13.18, 3.12.3 y 3.9.25, con otra zona horaria y locale, con cuatro semillas de hash y desde una ruta con espacios y «ñ»; y que esa comparación sí detecta una huella que dependa del intérprete, de la hora, de la ruta o del orden de un `set`.
- **No dice:**
  - Nada sobre la hipótesis de Riemann.
  - Que dos binarios sean idénticos (DEF-13): no se compiló nada.
  - Nada sobre ARM64, macOS o Windows: solo se corrió Linux x86_64. M5 muestra que eso sería invisible aquí.
  - Nada sobre GitHub Actions hasta que el orquestador vea el CI (H3). Riesgos que veo: versión de `actions/*` (se usó `checkout@v4`, `setup-python@v5`, `upload-artifact@v4`, `download-artifact@v4`; no se pudo comprobar que sigan vigentes), disponibilidad de Python 3.9 en el runner, un recibo que cite un archivo no versionado.
  - La huella cambia cada vez que cambian los datos (por ejemplo cuando se agregan `evidence/TC012/` o resultados de otros agentes): esta huella es la del commit `e83723a`, no la del último.

## Actualización del orquestador (25-nov-2026): H3 en GitHub Actions

Lo agregó el orquestador (un asistente de IA) después de leer los logs del CI; el agente no podía verlos. Lo de arriba no se cambió.

| Commit | Python en GitHub (Ubuntu 26.04) | Huella | Huella local en el mismo commit |
|---|---|---|---|
| `22b7758` (corrida 45567936811) | 3.12.16 y 3.13.18 | `7D27-9C54-858D` en las dos | `7D27-9C54-858D` (Python 3.13.18) |
| `a0a3c33` (corrida 45568677581) | 3.12.16 | `F99C-596A-A54D` | `F99C-596A-A54D` |
| `a4613b1` (corrida 45569665502) | 3.12.16 | `6A8C-618B-287F` | `6A8C-618B-287F` |

- **Python 3.9 no corrió, por infraestructura:** `actions/setup-python@v5` no tiene 3.9 para Ubuntu 26.04, que es `ubuntu-latest` desde noviembre de 2026. Es un INFRA_ERROR, no un veredicto. El trabajo `misma-huella` se saltó porque depende de los tres.
- **Los trabajos de 3.12 y 3.13 terminan con código 1:** `verificar.py` marca FALLA en su chequeo 2 (ver FINDINGS.md). La huella se imprime igual, y es la que se compara aquí.
- **Veredicto de H3: parcial.** En los commits revisados, las versiones que corrieron dieron en GitHub la misma huella que en este contenedor. Falta Python 3.9 en GitHub. Esa corrección del CI está pendiente de decisión.

## Actualización 2 del orquestador (25-nov-2026): H3 con las tres versiones

Se agregó después de que Cristian eligiera la opción A en las dos decisiones pendientes. Lo de arriba no se cambió.

| Commit | Python en GitHub | Huella | Huella local en el mismo commit |
|---|---|---|---|
| `e6a5acd` (corridas 45620634639 y 45620643854) | 3.9.25 en `ubuntu-24.04`; 3.12.16 y 3.13.18 en `ubuntu-latest` (Ubuntu 26.04) | `E746-4B52-7128` en las tres, en las dos corridas | `E746-4B52-7128` (Python 3.13.18) |

- **Desviación del registro previo, declarada:** H3 decía «en `ubuntu-latest`». Python 3.9 corre en `ubuntu-24.04` porque `ubuntu-latest` ya no lo trae (decisión de Cristian). Las otras dos versiones siguen en `ubuntu-latest`.
- **Los tres trabajos terminan con código 0:** el chequeo 2 dejó de fallar con el cambio [G1](../G1/RESULTADOS.md). El trabajo `misma-huella` corrió y pasó: una sola huella en las tres versiones.
- **Veredicto de H3: REPRODUCIBLE**, con la desviación de arriba. Sigue el punto ciego de M5: todo es Linux.
