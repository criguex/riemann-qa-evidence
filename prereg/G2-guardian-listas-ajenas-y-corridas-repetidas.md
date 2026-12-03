# Cambio G2 · Guardián: listas de hashes ajenas (chequeo 1) y corridas fallidas con repetición declarada (chequeo 2)

Registrado el 2026-11-25, antes de cambiar `verificar.py` y antes de correr las trampas.
Versión legible: [`features/07-integridad.feature`](../features/07-integridad.feature), escenarios `@G2`.

Uso de IA: este registro, el cambio del guardián y las trampas los escribe un asistente de IA (Claude Code en la Mac de Cristian, Opus 5.5) a pedido de Cristian Guerra.
Cristian aprobó la propuesta el 25-nov con «adelante inicia con eso».

## Por qué se cambia un guardián después de ver su falla

En `0641e27` fallan tres chequeos de `verificar.py`, y **ninguna de las fallas viene de un resultado alterado**:

1. **Chequeo 1, 21 problemas.** Hay listas de hashes **de otro repo** que se copiaron como evidencia:
   - `experiments/TC013/tamnd/parts.sha256` y `release.sha256`, de `tamnd/riemann-lean`. Nombran las 14 partes, el `.tar.gz` y `remark.pdf`, que nunca se guardan aquí: pesan 239 MB y son de Alpöge.
   - `experiments/TC018/entradas-alpoge/tamnd-54f24d40-files.sha256` nombra `lean/lakefile.toml` y otros. El guardián las busca también en la raíz, así que las compara con **nuestra** carpeta `lean/` (un choque de nombres) en vez de con las copias de `entradas-alpoge/`.
2. **Chequeo 2, 1 problema.** `evidence/TC018/TC018.run.json` tiene `resultados_faltantes`: la corrida se cayó por un error en el script de resumen (FINDINGS F10) y se repitió como `TC018-b`, que sí pasó.
3. **Chequeo 3.** La raíz de Merkle no se regenera desde TC013.

Cambiar un guardián después de ver su falla es justo lo que el método pide no hacer a escondidas. Por eso hay este registro, trampas que deben seguir fallando y una entrada en FINDINGS.md, como en G1.

## La regla nueva

### Chequeo 1: listas ajenas
- Un **registro** en `experiments/G2/listas-ajenas.tsv` declara cada lista que viene de otro repo, con tres columnas: la ruta de la lista, su origen (repo y commit) y los prefijos que hay que quitar a las rutas.
- Para una lista registrada, cada archivo se busca **solo junto a la lista**: primero con su ruta tal cual, y después quitándole cada prefijo declarado, en orden. Nunca en la raíz del repo.
  - Si está y coincide: OK.
  - Si está y **no coincide: FALLA**, igual que antes.
  - Si no está: **aviso** («archivo del otro repo, no se guarda aquí»).
- Una lista que no está en el registro se revisa como antes: el archivo que falte o no coincida da FALLA.
- El registro está dentro de los datos (`experiments/`), así que está en el manifiesto de Merkle: si alguien lo cambia, lo marca el chequeo 3.

### Chequeo 2: corridas fallidas con repetición declarada
- Un **registro** en `experiments/G2/corridas-repetidas.tsv` declara, con su motivo, cada recibo fallido que tiene repetición.
- Un recibo con `resultados_faltantes` o `codigo_salida` ≠ 0 que está en el registro da **aviso**, pero solo si se cumplen dos condiciones:
  1. su repetición existe, terminó con `codigo_salida` 0 y no tiene `resultados_faltantes`;
  2. sus propios archivos (salidas, entradas y resultados) siguen coincidiendo. **Cualquier otra diferencia sigue dando FALLA.**
- Un recibo fallido que no está en el registro sigue dando FALLA, como antes.
- `codigo_salida` ≠ 0 no se revisaba antes, y este cambio no lo agrega: solo se anota en el registro. La única falla que hoy se rebaja a aviso es la de `resultados_faltantes`.

La huella no cambia de fórmula. Los avisos no entran en ella.

## Contenido de los registros

| `listas-ajenas.tsv` | origen | prefijos |
|---|---|---|
| `experiments/TC013/tamnd/parts.sha256` | `tamnd/riemann-lean@54f24d40` | — |
| `experiments/TC013/tamnd/release.sha256` | `tamnd/riemann-lean@54f24d40` | — |
| `experiments/TC018/entradas-alpoge/tamnd-54f24d40-files.sha256` | `tamnd/riemann-lean@54f24d40` | `lean/src/`, `lean/` |

| `corridas-repetidas.tsv` | repetición | motivo |
|---|---|---|
| `evidence/TC018/TC018.run.json` | `evidence/TC018-b/TC018-b.run.json` | FINDINGS F10: `resumen.py` se cayó y los pasos de Lean y FLINT dieron lo mismo |

## Casos (sobre copias del commit con git, nunca sobre el repo)

| Caso | Trampa | Chequeo 1 | Chequeo 2 | Chequeo 3 | exit |
|---|---|---|---|---|---|
| C0 | ninguna (control) | OK, con 16 avisos de listas ajenas (14 partes, el `.tar.gz` y `remark.pdf`). Los 5 archivos de TC018 coinciden | OK, con 1 aviso de corrida repetida | OK | 0 |
| T1 | se voltea un bit en `experiments/TC018/entradas-alpoge/lakefile.toml` | **FALLA**: 1 distinto | OK | **FALLA** | 1 |
| T2 | se quita del registro la línea de `parts.sha256` | **FALLA**: 14 «falta» | OK | **FALLA** | 1 |
| T3 | se quita del registro la línea de TC018 | OK | **FALLA**: `resultados_faltantes` | **FALLA** | 1 |
| T4 | se borra `evidence/TC018-b/TC018-b.run.json` | OK | **FALLA**: la repetición no existe | **FALLA** | 1 |
| T5 | se voltea un bit en `evidence/TC018/TC018.out` (salida de la corrida fallida) | OK | **FALLA**: salida distinta, aunque esté registrada | **FALLA** | 1 |
| T6 | se agrega `experiments/G2/trampa.sha256`, sin registrar, con un archivo que no existe | **FALLA**: 1 «falta» | OK | **FALLA** | 1 |

Las trampas T1 a T6 son el punto del caso: el cambio no puede volver ciego al guardián.

## Declaraciones

- Para fijar estas predicciones se leyeron los recibos de TC018, TC018-b y TC023 y la salida actual del chequeo 1.
  - Los recibos de TC018 **no** citan los archivos de `entradas-alpoge/`: citan `lean-alpoge/…`, que está fuera de los datos.
  - Los 5 archivos de `entradas-alpoge/` coinciden con la lista de tamnd, según el informe de TC018. Eso no se ha comprobado con el guardián nuevo.
- La raíz de Merkle se regenera en el mismo commit que el cambio del guardián, como en G1. Se vuelve a regenerar cuando entren las ramas que están en curso (la traducción de la nota, la trazabilidad y TC022-a), y queda declarado en su commit.
- No se cambia ningún recibo, resultado ni archivo de evidencia que ya exista.
