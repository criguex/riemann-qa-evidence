# Instalación de Lean 4 + Mathlib en la nube (2026-11-25)

Infraestructura para la fase 1 (puente del enunciado) y para TC-001, TC-002 y TC-011 del plan externo. No es una prueba: no tiene hipótesis. Lo hizo un asistente de IA (Claude) en un contenedor Linux x86_64 (Ubuntu 24.04.5, 4 vCPU, 15 GB de RAM), a pedido de Cristian Guerra.

| Pieza | Dato |
|---|---|
| elan | 4.1.2, tarball de GitHub, SHA-256 `f81c2e48c1588d4612cd2c8851947898a45ac8d72748a07dff3a5694f1cf589b` |
| Lean | v4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`; tarball `lean-4.36.0-linux.tar.zst` de GitHub, SHA-256 `2b7ab1ed8b92d2e6abfaf41344823b510064dbc9c0260cac73eb496ab2dea6eb` |
| Lake | 5.0.0-src+611c117 |
| Mathlib | etiqueta `v4.36.0` = commit `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`; dependencias fijadas en [`lean/lake-manifest.json`](../../lean/lake-manifest.json) |
| Caché de Mathlib | 9117 archivos de `https://cache.mathlib.org/mathlib4-master`, descargados y descomprimidos en ~2 min |
| Compilación de prueba | `lean/RH.lean` (solo importa `Mathlib.NumberTheory.LSeries.RiemannZeta`): 6534 tareas, código 0, 25 s el módulo propio |
| Disco | `lean/.lake` = 7,4 GB (no va en git) |

## Lo que hay que saber

- **Se usó la caché oficial de Mathlib.** Esta no es una compilación sin caché (como B4 y B5 en scientific-qa-evidence): Mathlib llegó precompilado. Los módulos propios sí se compilan aquí.
- **elan no pudo instalar el toolchain solo** («failed to parse latest release tag»: `releases.lean-lang.org` está bloqueado en esta red). Se bajó el tarball oficial desde las *releases* de GitHub y se puso en `~/.elan/toolchains/leanprover--lean4---v4.36.0` (ver `lean-toolchain.sh`).
- **La red se amplió con aprobación de Cristian** el 25-nov: `cache.mathlib.org` (caché de Mathlib) y `www-users.cse.umn.edu` (tablas de Odlyzko). Antes, el proxy respondía 403.
- **El enunciado no cambió desde el inventario.** `Mathlib/NumberTheory/LSeries/RiemannZeta.lean` en `v4.36.0` tiene SHA-256 `b20642cb97508fc0be50896e2922bf1b780c74c966525cc1b079d1a1dc030fef`, el mismo que registró `docs/INVENTARIO.md` para `master` `8f1ecf0` el 28-oct.
- **Están en esta versión** todas las piezas que pide el plan (búsqueda en el código fuente): `RiemannHypothesis`, `riemannZeta_neg_two_mul_nat_add_one`, `riemannZeta_ne_zero_of_one_le_re`, `riemannZeta_one_ne_zero`, `riemannZeta_residue_one`, `riemannZeta_one_sub`, `riemannZeta_zero`, `hardyZ`, `hardyZ_eq_zero_iff`, `continuous_hardyZ`, `riemannZeta_two_mul_nat`, `isMultiplicative_sigma` y las cotas de la constante de Euler.

Archivos: los tres scripts y sus logs, con `SHA256SUMS.txt`. El log de `lean-project` tiene la línea de progreso de la descarga tal como salió, con sus códigos de control.
