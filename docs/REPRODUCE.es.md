# Cómo reproducir esta auditoría

Cómo repetir los chequeos de este repositorio, qué resultados se recalculan y cuáles solo se verifican por hash, y cómo se hicieron las corridas pesadas sobre la prueba de Alpöge. Traducción de [REPRODUCE.md](REPRODUCE.md); si difieren, vale el original en inglés. Los términos se explican en el [glosario](GLOSSARY.es.md).

**En palabras simples:** `verificar.py` es una revisión de un minuto de que los archivos de esta caja son los que quedaron registrados, más tres cuentas pequeñas hechas otra vez. No compila la prueba de Alpöge; eso tomó unas 81 horas en una computadora grande.

## 1. La revisión de un minuto: `verificar.py`

Requisitos: Python 3.9 o más reciente, solo la biblioteca estándar. git es opcional pero recomendado (ver el chequeo 2).

```sh
git clone https://github.com/criguex/riemann-qa-evidence.git
cd riemann-qa-evidence
python3 verificar.py                      # en algunos sistemas: python verificar.py
python3 verificar.py --informe out.txt    # además escribe un informe de texto
```

El repositorio es privado: para clonarlo hace falta acceso. Los mensajes están en español (OK, FALLA, aviso).

Qué revisa (según la cabecera de [`verificar.py`](../verificar.py)):

| # | Chequeo | ¿Se recalcula o se verifica? |
|---|---|---|
| 1 | Las listas SHA-256 que ya existen (`SHA256SUMS*.txt` y `*.sha256`) | Se verifica por hash |
| 2 | Cada recibo `*.run.json` de `evidence/`: hashes de sus salidas, entradas y resultados. Lo que por diseño no va en git (lo declara un `.gitignore` dentro de los datos) y un script que cambió después de correr, si git tiene la versión que corrió, dan aviso en vez de FALLA (cambio G1, decidido por Cristian) | Se verifica por hash |
| 3 | El manifiesto y la raíz de Merkle publicados en `trazabilidad/` (ver [`tools/merkle.py`](../tools/merkle.py)) | Se verifica por hash |
| 4 | σ(5040) = 19344 | **Se recalcula** |
| 5 | Los 27 fallos de la desigualdad de Robin entre 2 y 5040, con un margen seguro | **Se recalcula** |
| 6 | La separación del par de Lehmer, desde las líneas 6709 y 6710 de `evidence/A/zeros1.gz` | **Se recalcula** |

Al final imprime una **versión de los datos** (calculada con los archivos de `evidence/`, `experiments/`, `prereg/` y `plan-externo/`) y una **huella** que la combina con el resultado de cada chequeo. La huella no depende de README, PLAN, docs, CI, Python, sistema operativo, fecha ni ruta. Dos personas con la misma versión de los datos y la misma huella obtuvieron exactamente el mismo resultado.

**Sin git** (por ejemplo, desde un ZIP bajado de GitHub), los 4 recibos de TC009 cuyo script cambió después de correr dan FALLA en el chequeo 2 ([G1](../experiments/G1/RESULTADOS.md)).

### Resultados registrados hasta ahora

- **TC012:** la misma huella, `F6D7-A505-EE09`, con Python 3.13, 3.12 y 3.9 y en 9 entornos en el commit `e83723a`; en GitHub Actions, la misma con las tres versiones en `e6a5acd` ([TC012](../experiments/TC012/RESULTADOS.md)).
- **G2-c (25-nov):** 6 de 6 chequeos OK ([G2](../experiments/G2/RESULTADOS.md)).

### Estado en esta rama (medido el 2026-12-02)

Una corrida en la rama `alpoge-negativos` (macOS arm64, Python 3.9.6, el 2026-12-03, después de traer la evidencia de TC021-c3) dio la versión de los datos `54a45d3c08a7`, la huella `51D7-B980-598B` y **6 de 6 OK**. Antes, después de TC021-c y TC021-c2, era `f46c371c8686` (huella `E1E6-713D-2F28`); antes, la versión de los datos era `bf83df67822f` (huella `DBBB-6C85-5FD1`, después de la limpieza D2 a D6), y antes `f77b2bdd6ca8` (huella `79C6-748B-0D3E`, al cerrar TC020). Después de las corridas que se pararon en war hicieron falta dos cosas:

- Los `.out` de TC019-b, TC019-b2 y TC021 pasan el límite de 100 MB de GitHub. Van comprimidos (`*.out.gz`, el mismo contenido, cuyo SHA-256 descomprimido es el del recibo), y un `.gitignore` en cada carpeta marca el archivo sin comprimir como no versionado por diseño, como ya se hizo con TC017-b.
- TC019-b2 y TC021 se pararon a mano, por decisión de Cristian, así que sus recibos nombran archivos de resultado que no existen. Están declaradas en [`experiments/G2/corridas-paradas.tsv`](../experiments/G2/corridas-paradas.tsv), con quién decidió y por qué, y cada carpeta tiene un `LEEME.md` que lo explica. `verificar.py` cambia un resultado faltante por un aviso solo cuando están las dos cosas.

Esto es del registro de esas corridas, no de la prueba de Alpöge.

### Integración continua

[`.github/workflows/verificar.yml`](../.github/workflows/verificar.yml) corre `python verificar.py` en cada push, solo en Linux: Python 3.9 en `ubuntu-24.04` y 3.12 y 3.13 en `ubuntu-latest`, con todo el historial de git (`fetch-depth: 0`). Un segundo trabajo falla si las tres huellas no son iguales. macOS y Windows no están en el CI, para no gastar en un repositorio privado.

### Otros chequeos que puedes correr

```sh
python3 tools/merkle.py verificar         # los archivos contra el manifiesto y la raíz publicada
python3 tools/trazabilidad.py --comprobar # sale con 1 si TRAZABILIDAD.md no está al día
```

En el commit `3720a11`, `tools/trazabilidad.py --comprobar` dice que `TRAZABILIDAD.md` no está al día.

## 2. Las pruebas pequeñas de Lean y numéricas

Cada prueba vive en `experiments/<id>/`, con su registro previo en `prereg/`, su evidencia y sus recibos en `evidence/<id>/` y su resultado en `experiments/<id>/RESULTADOS.md`. Cada recibo guarda el comando exacto, las entradas y salidas con su SHA-256, el código de salida y la máquina.

- **Proyectos de Lean:** [`lean/`](../lean/) (TC001, TC002, TC011-lean; Mathlib v4.36.0), [`lean-alpoge/`](../lean-alpoge/) (TC018, TC023; el toolchain y el Mathlib `0df444a` de la prueba de Alpöge) y [`lean-tc022a/`](../lean-tc022a/) (TC022a). Cada uno tiene su `lean-toolchain` y su `lake-manifest.json`.
- **Pruebas numéricas** (TC003 a TC010, A, B2, C): usan Python, mpmath, python-flint y, en algunos casos, programas pequeños en Rust en la misma carpeta. Las versiones están en cada `RESULTADOS.md` (por ejemplo, TC003 usó python-flint 0.9.0 con FLINT 3.6.0).
- **Correr una prueba con recibo:** toda corrida pasa por [`tools/evidencia.py`](../tools/evidencia.py), que se niega a correr si el registro previo no está commiteado. La forma general, de [docs/PLAN-fase-build.md](PLAN-fase-build.md):

  ```sh
  python3 tools/evidencia.py --id <id> --salida evidence/<id> --prereg prereg/<archivo>.md \
    --entrada <script> ... --resultado evidence/<id>/<id>.json -- <comando>
  ```

  Una corrida que sale mal se repite con otro id (por ejemplo TC018 → TC018-b) y se declara en `experiments/G2/corridas-repetidas.tsv`. Los archivos de un recibo nunca se mueven (FINDINGS F9).

## 3. Las corridas pesadas sobre la prueba de Alpöge (war)

No se pueden repetir solo con este repositorio: hacen falta el archivo de Alpöge, una máquina Linux grande y muchas horas. Lo que se usó y cómo:

| Qué | Valor | Fuente |
|---|---|---|
| Archivo | `https://alpo.ge/lean.tar.gz.part01` a `part14`, unidas en orden con `cat`; `lean.tar.gz` pesa 239 275 554 bytes, SHA-256 `9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc` | [CONTEXTO-ALPOGE.md](CONTEXTO-ALPOGE.md) |
| Lean y Mathlib | `leanprover/lean4:v4.33.1`, Lake 5.0.0, Mathlib `0df444a` con su caché oficial | [B1](../experiments/B1/RESULTADOS.md) |
| Máquina | war: Windows con WSL2 Ubuntu 24.04, 12 hilos, 64 GB de RAM física; memoria de WSL fijada en `.wslconfig` (48 GB para B1-b; 40 GB más 64 GB de swap para TC021) | [B1](../experiments/B1/RESULTADOS.md), [TC021](../experiments/TC021/RESULTADOS.md), `docs/TRASPASO.md` |
| Revisores | lean4export `15f6055`, Comparator `3927ad3`, lean4lean `f38a450`, nanoda_lib `0da9f98`, landrun `573aa72`, todos instalados por [`experiments/TC021/herramientas.sh`](../experiments/TC021/herramientas.sh) | Registro previo de TC021 |

Los pasos, en orden:

1. **Piloto (B0):** `lake exe cache get`, `lake build Statements` y después 30 minutos de `lake build` ([`experiments/B0/piloto.sh`](../experiments/B0/piloto.sh)). 2 014 módulos en 28 min con 10,2 GB de RAM.
2. **Build completo (B1, B1-b):** `lake build`, sellado por `experiments/B0/sellar.py` ([`experiments/B1/build_b.sh`](../experiments/B1/build_b.sh)), lanzado como tarea programada de Windows. Un barrendero ([`experiments/B1/barrendero.py`](../experiments/B1/barrendero.py)) borró los `setup.json` que Lake ya no necesita, para ahorrar disco. B1-b usó `LEAN_NUM_THREADS=6` y terminó en 38 717 s; B1 más B1-b tomaron unas 81 h y unos 109 GB.
3. **Axiomas (TC017-c), Comparator (TC019-b2), kernels independientes (TC021):** los comandos están en [docs/PLAN-fase-build.md](PLAN-fase-build.md), sección «Comandos», con las correcciones que trae al final (por ejemplo, `evidence/B1/B1-b/build.tsv.gz` en vez de `evidence/B1/build.tsv.gz`).

Lecciones que importan si lo intentas (de [FINDINGS.md](../FINDINGS.md)):

- Poner la lectura anticipada del disco de WSL en 128 KB antes de importar `Main` (`/sys/block/<disco>/queue/read_ahead_kb`); con los 8 MB que trae, importar `Main` tardaba de 44 a 59 min en vez de 5 a 7,5.
- Mirar la memoria comprometida de Windows, no solo la física: sshd cortó las conexiones cuando quedaba poca (F26).
- Volver a elaborar archivos de Alpöge solo con las opciones del lakefile, o aparece un `sorryAx` que la prueba no tiene (TC017, H7).
- Probar cada herramienta antes en un entorno de tamaño parecido: `axiomas-entorno` tenía dos cuellos de botella que solo aparecieron con `Main` (F22, F23).
- El export del cierre de `Main` pasa de 23 GB y tiene más de 402 millones de expresiones: con 40 GB de RAM para WSL, lean4export se atasca cuando su tabla se duplica (hallazgo 13). Comparator, que guarda el export en memoria, necesita todavía más (hallazgo 12).

## 4. Lo que no se ha reproducido

- Nadie distinto de los asistentes de IA que trabajan para Cristian Guerra ha corrido estas pruebas. No hay reproducción independiente.
- B1-c, un build de confirmación, todavía no tiene evidencia en el repositorio.
- TC019-b y TC021 no tienen veredicto sobre `Main`, y TC020-b no ha corrido.
