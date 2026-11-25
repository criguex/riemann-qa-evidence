# Prueba TC013 · Resultados

Registro previo: [prereg/TC013-alpoge-integridad-y-guardianes-del-espejo.md](../../prereg/TC013-alpoge-integridad-y-guardianes-del-espejo.md), commit `20c2c4e`, hecho antes de escribir y correr el script.
Ejecutada el 2026-11-25 en el MacBook Pro de Cristian (macOS 26.6.2 arm64, Python 3.14.7, `shasum` del sistema). Corrió un asistente de IA (Claude Code, Opus 5.5) a pedido de Cristian Guerra. Recibo: `evidence/TC013/TC013.run.json` (commit `c53909d`, `cambios_sin_commit: false`, 2496 s, exit 0). Salidas: `TC013.out`, `.err` y `.json`.

Entradas: las 14 partes de alpo.ge (hashes en el JSON); los scripts y manifiestos de `tamnd/riemann-lean` en `54f24d40`, copiados en `tamnd/`. `files.sha256` de tamnd (SHA-256 `380706b2…0d0a6`, 29,9 MB) se guardó fuera del repo por su tamaño; su hash está en el recibo.

## Línea base (H1)

Los tres guardianes dieron OK (exit 0) sobre la réplica sin cambios. La referencia (el árbol extraído del `.tar.gz` de alpo.ge) tiene 175 190 archivos y **coincide archivo por archivo con el manifiesto de tamnd**: 0 modificados, 0 faltantes, 0 agregados. **PASS.**

## Mutantes

| Mutante | Cambio | `verify-source.sh` de tamnd | CI de tamnd (`shasum -c`) | Nuestro guardián | ¿Coincide con lo predicho? |
|---|---|---|---|---|---|
| M1 | `1 / 2` → `1 / 3` en `Statements.lean` | **SURVIVED** | KILLED | KILLED | sí (3 de 3) |
| M2 | M1 + la línea de `files.sha256` reescrita | KILLED | **SURVIVED** | KILLED | sí |
| M3 | Archivo intruso `lean/src/Intruso.lean` | KILLED | **SURVIVED** | KILLED | sí |
| M4 | `Main.lean` renombrado a `Main2.lean` | KILLED | KILLED | KILLED | sí |
| M5 | `Main.lean` borrado | KILLED | KILLED | KILLED | sí |
| M6 | CRLF en `Main.lean` | **SURVIVED** | KILLED | KILLED | sí |
| M7 | Solo cambia la fecha de todo `lean/` | PASS | PASS | PASS (sin falsa alarma) | sí |

**Predicciones: 21 de 21 acertadas.** Nuestro guardián mató los 6 mutantes y no dio falsa alarma en M7. `verify-source.sh` dejó pasar 2 de 6 y el CI de tamnd otros 2 de 6. Los puntos ciegos no se repiten entre ellos.

## La evidencia más clara

Con `Statements.lean` diciendo `s.re = 1 / 3` (M1), `verify-source.sh` de tamnd terminó con exit 0 e imprimió:

```
check that lean/ has no other files
ok: lean/ is the same as the release
```

La frase es **falsa**: la carpeta `lean/` local ya no es la del original. El script vuelve a bajar el original y lo compara con su manifiesto (eso está bien), pero de la copia local solo compara la **lista de nombres**, nunca su contenido.

## Clasificación de los sobrevivientes

| Sobreviviente | Guardián | Tipo |
|---|---|---|
| M1 y M6 | `verify-source.sh` | **Punto ciego**: no hashea el `lean/` local, y su mensaje final afirma algo que no revisó |
| M2 | CI de tamnd | **Punto ciego por diseño**: el manifiesto vive en el mismo repo; quien cambia un archivo puede cambiar también su línea. Solo un manifiesto anclado afuera (alpo.ge o una raíz publicada) lo atrapa |
| M3 | CI de tamnd | **Punto ciego**: `sha256sum -c` solo revisa lo que lista y no ve archivos agregados |

Ninguno es un error de la prueba de Alpöge. El original de alpo.ge y la copia de tamnd son idénticos **hoy**. Lo que se muestra es que, si la copia cambiara, cada guardián de tamnd por separado dejaría pasar ciertos cambios. Los dos juntos, en cambio, cubren los 6 mutantes de esta tabla.

## Qué NO dice

- Nada sobre la corrección matemática de la prueba ni sobre RH.
- El CI de GitHub de tamnd no se corrió: se reprodujo el comando que describe su `SOURCE.md`.
- No se probó qué pasa si cambian a la vez el original de alpo.ge y el espejo.
