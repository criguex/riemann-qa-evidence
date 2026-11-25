# Prueba TC012 · Reproducibilidad: la misma huella en otro intérprete y en GitHub Actions

Registrado el 2026-11-25, antes de escribir `verificar.py` y el script de la prueba, y antes de correr cualquiera de los dos.

Uso de IA: este registro y el código los escribe un asistente de IA (Claude, sesión en la nube) a pedido de Cristian Guerra.

## Qué se revisa

Caso TC-012 del plan externo, con la corrección DEF-13 de [REVISION.md](../plan-externo/v1.0/REVISION.md): el plan pide «binary digest idéntico» en x86_64, ARM64 y macOS, con `-march=native`. Binarios de arquitecturas distintas nunca son idénticos. Lo que sí debe ser idéntico es una **huella de las salidas canónicas**: lo que `verificar.py` calcula a partir de los datos. Lección del repo `scientific-qa-evidence`: la huella era frágil porque dependía del README; aquí la versión de datos sale solo de las carpetas de datos.

## La huella (diseño fijado antes de escribir `verificar.py`)

- Versión de los datos = primeros 12 hex de la raíz de Merkle **recalculada en vivo** sobre `evidence/`, `experiments/`, `prereg/` y `plan-externo/` (no la publicada). Editar README, PLAN, `docs/`, el CI o `TRAZABILIDAD.md` no la cambia.
- Huella = SHA-256 de `versión | id=OK|FALLA:valor | …` (un término por chequeo, en orden fijo), primeros 12 hex en mayúscula como `XXXX-XXXX-XXXX`. `valor` es una cadena canónica del resultado (p. ej. `19344`), nunca tiempos ni rutas.
- No entran: versión de Python, sistema operativo, fecha, ruta del repo.

## Qué se compara

Mismo código y mismos datos: se exporta un commit fijo (`git archive`) a un directorio temporal y ahí se corre `python verificar.py` con cada intérprete y entorno. Así las corridas no se contaminan unas a otras con los archivos de evidencia que se van agregando.

## Entradas fijadas

- Commit exportado: el que imprime el script al empezar (queda en el recibo y en `TC012.json`).
- Intérpretes: `/home/user/venv-rh/bin/python` (3.13.18); `/usr/bin/python3.12`; Python 3.9 descargado con `uv` en una carpeta propia si se consigue gratis (si no, se declara y la prueba entre versiones queda con dos).
- Entornos: base; `TZ=Asia/Tokyo LC_ALL=C`; `PYTHONHASHSEED=0`, `1` y `random` (dos veces); ruta con espacios y tilde (`/tmp/…/carpeta con ñ/`).
- Sistema: contenedor Linux x86_64, compartido con otros agentes. macOS, Windows y ARM64 **no** se prueban aquí (quedan para los equipos del autor).

## Hipótesis

| | Predicción registrada | Regla de veredicto |
|---|---|---|
| **H1** · entre versiones | Las huellas con Python 3.13, 3.12 y 3.9 (si se consigue) son idénticas, y los chequeos dan OK | REPRODUCIBLE si todas las huellas son iguales y exit 0; si no, DIVERGE y se publica cuál difiere y en qué chequeo |
| **H2** · entre entornos | Las huellas bajo zona horaria, locale, semilla de hash y ruta distintos son idénticas a la base | Igual que H1. Confianza media para `LC_ALL=C` con ruta con tilde |
| **H3** · GitHub Actions | En `ubuntu-latest`, con Python 3.9, 3.12 y 3.13, la huella es la misma que la local para el mismo commit | **No se puede comprobar aquí** (no hay `git push`). El orquestador lo comprueba después. Riesgos que veo: versión de `actions/*`, disponibilidad de Python 3.9 en el runner, finales de línea (en Linux no hay), un recibo que cite un archivo no versionado |

## Controles (deben responder)

| | Control | Debe responder |
|---|---|---|
| C1 | Sensibilidad: en una copia, un bit volteado en `evidence/C/M3.json` | La huella **cambia** y el chequeo de recibos da FALLA |
| C2 | Insensibilidad: en una copia, solo cambia la fecha de modificación de todos los archivos | La huella **no** cambia |
| C3 | El comparador: dos huellas distintas dan DIVERGE, dos iguales dan REPRODUCIBLE | responde las dos |
| C4 | Los intérpretes son distintos de verdad | `sys.version` distinta por intérprete, registrada |

## Mutantes del verificador (copia exportada, un cambio cada uno)

| Mutante | Qué se hace a `verificar.py` | Predicción | Quién lo atrapa |
|---|---|---|---|
| M1 | La huella incluye `platform.python_version()` | **KILLED** | comparación entre intérpretes (H1) |
| M2 | La huella incluye la hora (`time.time_ns()`) | **KILLED** | dos corridas seguidas con el mismo intérprete no coinciden |
| M3 | El texto de la huella se arma iterando un `set` de cadenas, sin ordenar | **KILLED solo si varía `PYTHONHASHSEED`**; con semilla fija sobreviviría | semillas 0, 1, random (H2) |
| M4 | La huella incluye la ruta absoluta del repo | **KILLED** | ruta distinta (H2) |
| M5 | La huella incluye `platform.system()` | **SURVIVED** aquí: todas las corridas son Linux. Es un punto ciego declarado, no un bug; solo lo vería macOS o Windows (y el CI solo con ubuntu tampoco) | nadie en este entorno |

## Qué se hace con el resultado

- Se publica la huella de cada corrida, el commit exportado y el veredicto por hipótesis. Las predicciones no se cambian.
- Si H1 o H2 divergen, se publica la divergencia y se registra una prueba nueva que explique la causa; no se arregla `verificar.py` para que «salga igual» sin entender por qué.
- El workflow `.github/workflows/verificar.yml` solo usa `ubuntu-latest`: el repo es privado, los minutos de macOS cuestan 10 veces y Cristian pidió no gastar plata. Se guarda como entrada y se deja la predicción H3.

## Evidencia que se guarda

`evidence/TC012/`: recibo de `tools/evidencia.py`, y `TC012.json` con huella, versión de datos, intérprete y entorno de cada corrida.

## Qué NO dice

- Misma huella no es mismo binario (DEF-13): no se compara nada compilado.
- No dice nada sobre ARM64, macOS ni Windows, ni sobre el CI mientras no se vea.
- No dice nada sobre la hipótesis de Riemann.

## Ya visto antes de registrar (se declara)

- Que `/usr/bin/python3.12` y `uv` existen en el contenedor (`which`). No se ha corrido ningún verificador todavía.
- Que el repo hermano `scientific-qa-evidence` usa `actions/checkout@v7` y una matriz con macOS y Windows; aquí no se copia eso por costo.
