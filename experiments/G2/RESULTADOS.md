# Cambio G2 · Resultados

Registro previo: [prereg/G2-guardian-listas-ajenas-y-corridas-repetidas.md](../../prereg/G2-guardian-listas-ajenas-y-corridas-repetidas.md), commit `ad35332`.
Versión legible: [`features/07-integridad.feature`](../../features/07-integridad.feature), escenarios `@G2`.

- **Cuándo y dónde:** el 2026-11-25, en la MacBook de Cristian, con Python 3.15.2.
- **Quién:** un asistente de IA (Claude Code, Opus 5.5), a pedido de Cristian Guerra, que aprobó el cambio con «adelante inicia con eso».
- **Recibo que cuenta:** `evidence/G2-c/G2-c.run.json` (repo en `ba04654`, `cambios_sin_commit: false`, exit 0).

## Tres corridas, cuenta la tercera (G2-c)

| Corrida | Commit | Qué pasó |
|---|---|---|
| G2 (`evidence/G2/`) | `4638c69` | **Se cayó en T5.** `evidence/TC018/TC018.out` está vacío y no hay ningún bit que voltear (`IndexError`). Además, **C0 no coincidió**: Merkle dio FALLA en la copia limpia. El manifiesto incluía las descargas de F1 y F2, que están en `.gitignore` y por eso no existen en una copia del commit. `tools/merkle.py` recorre las carpetas y no lee `.gitignore` |
| G2-b (`evidence/G2-b/`) | `ef4719b` | Arreglos, declarados: las fuentes externas salieron de `experiments/` a `fuentes-externas/`, también en `.gitignore` y fuera de los datos de Merkle (`96dba4a`), y T5 pasó a **agregar un byte** a esa salida vacía. **Las 7 trampas coincidieron**, pero el control C2 dio falso: `PROPIO` estaba fijo en `evidence/G2/`, así que contó los archivos que escribía su propia corrida en `evidence/G2-b/` |
| **G2-c** (`evidence/G2-c/`) | `ba04654` | `PROPIO` se toma de la carpeta de `--json`. **7 de 7 trampas coinciden y C2 es verdadero.** Exit 0 |

G2 y G2-b quedan en el repo tal como salieron, registradas en `experiments/G2/corridas-repetidas.tsv`: el mecanismo que se agrega aquí se usa sobre sí mismo.
Para que las copias de G2-b y G2-c no las vieran sin commitear, las dos carpetas se apartaron mientras corría la repetición y después **volvieron a la misma ruta**, sin cambiar ningún archivo.

## Veredictos de G2-c

| Caso | Trampa | exit | Chequeo 1 | Chequeo 2 | Chequeo 3 | ¿Coincide? |
|---|---|---|---|---|---|---|
| C0 | ninguna | 0 | OK (16 avisos de listas ajenas) | OK (1 aviso de corrida repetida) | OK | sí |
| T1 | un bit en `entradas-alpoge/lakefile.toml` | 1 | **FALLA** | OK | **FALLA** | sí |
| T2 | quitar `parts.sha256` del registro | 1 | **FALLA** (14 «falta») | OK | **FALLA** | sí |
| T3 | quitar TC018 del registro de corridas | 1 | OK | **FALLA** | **FALLA** | sí |
| T4 | borrar el recibo de TC018-b | 1 | OK | **FALLA** | **FALLA** | sí |
| T5 | un byte en la salida vacía de TC018 | 1 | OK | **FALLA** | **FALLA** | sí |
| T6 | una lista nueva sin registrar | 1 | **FALLA** | OK | **FALLA** | sí |
| C2 | la raíz de Merkle del árbol real, antes y después | | | | | igual |

En todos los casos, los chequeos 4 a 6 dieron OK.

## Estado del guardián después del cambio

`python3 -I verificar.py` sobre la rama da **6 de 6 en OK**. Los avisos que agrega G2:
- 16 archivos de listas ajenas (las 14 partes, el `.tar.gz` y `remark.pdf`), que nunca se guardan aquí.
- 3 corridas fallidas con su repetición declarada (TC018 → TC018-b; G2 y G2-b → G2-c). Solo TC018 y G2 tienen `resultados_faltantes`.

Los 5 archivos que copió TC018 en `entradas-alpoge/` ahora **sí se comparan** con la lista de tamnd y coinciden. Antes se comparaban por error con nuestra carpeta `lean/`.

## Qué NO dice

- Que las listas de tamnd sean correctas: solo que lo que copiamos coincide con ellas.
- Nada sobre las corridas repetidas en sí: el aviso solo dice que hay una repetición terminada y declarada, y sus resultados están en su propio `RESULTADOS.md`.
- Que `tools/merkle.py` ya respete `.gitignore`: **no lo hace**. Para que no vuelva a pasar, todo lo que no se versiona queda fuera de `evidence/`, `experiments/`, `prereg/` y `plan-externo/` (F14).
