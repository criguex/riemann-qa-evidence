# Prueba TC013 · Prueba de Alpöge: integridad del archivo y guardianes del espejo tamnd

Registrado el 2026-11-25, antes de escribir `experiments/TC013/` y antes de correr cualquier mutante.

Uso de IA: este registro, las predicciones y el código los escribe un asistente de IA (Claude Code en el Mac de Cristian, Opus 5.5) a pedido de Cristian Guerra. Las predicciones salen del razonamiento del asistente, no de una corrida.

## Contexto

El 20-nov-2026 Levent Alpöge (Anthropic) publicó, hecha con Claude, una prueba en Lean de RH y de GRH para funciones L de Dirichlet. No publicó un paper: solo el archivo `https://alpo.ge/lean.tar.gz.part01` a `part14` y la nota `https://alpo.ge/remark.pdf`. Varias copias en GitHub lo reproducen. La que trae manifiestos y guardianes es `tamnd/riemann-lean` (HEAD `54f24d40f22dda515b978dfacfb3164991d30317`, 2026-11-25T07:30:17Z). Este caso **prueba a esos guardianes** (WAR: probar al que prueba). No dice nada sobre si la prueba matemática es correcta.

## Guardianes bajo prueba

| Guardián | Qué hace (leído de su código) |
|---|---|
| G-tamnd-verify | `scripts/verify-source.sh` de tamnd. Revisa las partes contra `manifests/parts.sha256`, el `.tar.gz` contra `release.sha256` y el árbol **descargado** contra `files.sha256`. Después compara **solo la lista de nombres** de su `lean/` local con la del archivo |
| G-tamnd-ci | Lo que hace su workflow `source` según `SOURCE.md`: `sha256sum -c manifests/files.sha256` sobre el `lean/` del repo |
| G-nuestro | Nuestro: manifiesto en las dos direcciones (hash por archivo más lista de archivos). Usa como referencia el **original** de alpo.ge, no un manifiesto que viva en el mismo repo |

## Entradas fijadas

- Partes bajadas de alpo.ge el 2026-11-25. `lean.tar.gz`: 239 275 554 bytes, SHA-256 `9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc`.
- Manifiestos y scripts de tamnd en `54f24d40`. Se copian a la evidencia con su hash.
- macOS 26.6.2 arm64, Python 3.14.7, `shasum` del sistema (no hay `sha256sum`: `verify-source.sh` usa `shasum -a 256`).
- Los mutantes se aplican sobre un **clon APFS copy-on-write** (`cp -cR`) de una réplica del layout de tamnd (`lean/`, `manifests/` y `scripts/`). El original no se toca.

## Hipótesis

| | Predicción | Regla |
|---|---|---|
| **H1** · línea base | Los tres guardianes dan OK sobre la réplica sin cambios: exit 0, 175 190 archivos y 0 diferencias. Si alguno falla, la prueba es **INVÁLIDA** | PASS solo con exit 0 en los tres |
| **H2** · contenido local cambiado | G-tamnd-verify **no** lo ve, porque no hashea el `lean/` local | SURVIVED si exit 0 |

## Mutantes (uno a la vez, sobre el clon)

| Mutante | Cambio | G-tamnd-verify | G-tamnd-ci | G-nuestro |
|---|---|---|---|---|
| M1 | 1 byte en `lean/src/Statements.lean` (`1 / 2` → `1 / 3` en `RiemannZetaZerosOnLine`) | **SURVIVED** (punto ciego) | KILLED | KILLED |
| M2 | M1 más la línea de `Statements.lean` en `files.sha256` actualizada con el hash nuevo | KILLED (el original ≠ manifiesto) | **SURVIVED** | KILLED |
| M3 | Archivo intruso `lean/src/Intruso.lean` | KILLED (lista de nombres) | **SURVIVED** (`-c` solo revisa lo que lista) | KILLED |
| M4 | `lean/src/Main.lean` renombrado a `Main2.lean` | KILLED | KILLED | KILLED |
| M5 | `lean/src/Main.lean` borrado | KILLED | KILLED | KILLED |
| M6 | CRLF en `lean/src/Main.lean` | **SURVIVED** (igual que M1) | KILLED | KILLED |
| M7 | Solo cambia la fecha de modificación de todo `lean/` | PASS | PASS | PASS (sin falsa alarma) |

## Qué se hace con el resultado

- Se publica PASS, KILLED o SURVIVED por mutante y por guardián.
- Un SURVIVED se clasifica como **punto ciego** del guardián (no es un bug de la prueba de Alpöge) y se informa en `FINDINGS.md`.
- Las predicciones no se cambian después de ver datos.

## Ya visto antes de registrar (se declara)

- Las 14 partes y el `.tar.gz` ya coinciden con `parts.sha256` de tamnd y con el SHA-256 de su `SOURCE.md` (exploración del 25-nov). `remark.pdf`: `3fc97784…eb8d`, igual al de tamnd.
- El código de `verify-source.sh` ya está leído: H2 sale de esa lectura, no de una corrida.
- El conteo de 175 190 archivos (175 187 `.lean` más 3 de configuración) es el del árbol extraído.

## Qué NO dice

- Nada sobre la verdad de RH ni sobre la corrección de la prueba en Lean.
- Que el original de alpo.ge sea el que Alpöge quiso publicar: solo que es el que sirve hoy alpo.ge.
- Los guardianes de tamnd se prueban fuera de su CI de GitHub. Se reproduce el comando de `SOURCE.md`, no el YAML.
