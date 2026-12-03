# Mapa de la documentación

Empieza por el [README](../README.es.md). Esta página ordena cada documento según lo que quieras hacer. Los términos se explican en el [glosario](GLOSSARY.es.md). Traducción de [README.md](README.md); si difieren, vale el original en inglés.

El proyecto se escribió en español. Cuando un documento tiene dos versiones, aparecen las dos; «(en)» marca los documentos que solo existen en inglés.

## Soy nuevo

| Documento | Qué es |
|---|---|
| [README](../README.es.md) · [README in English](../README.md) | Qué es y qué no es, explicado para alguien de 10 años y en un minuto, y cómo correr la revisión |
| [GLOSSARY.es.md](GLOSSARY.es.md) · [GLOSSARY.md](GLOSSARY.md) | Cada término, primero en palabras de niño y después en palabras técnicas |
| [HALLAZGOS.md](HALLAZGOS.md) · [HALLAZGOS.en.md](HALLAZGOS.en.md) | Lo que encontramos sobre la prueba de Alpöge, qué implica y qué no, en lenguaje claro. Se actualiza con cada resultado |
| [Páginas para niños](../site/index.html) | Nueve páginas en español e inglés: la portada y 8 estaciones ([cómo abrirlas](../README.es.md#para-niños-las-estaciones)) |
| [Escenas para niños](../site/escenas/index.html) ([en inglés](../site/escenas/en/index.html)) | Seis dibujos animados de 12 segundos; GIF y MP4 en [`assets/escenas/`](assets/escenas/) |
| [site/prueba-gigante/](../site/prueba-gigante/) · [site/giant-proof/](../site/giant-proof/) | La prueba gigante explicada para niños, en español e inglés (la está haciendo otro agente) |

## Quiero revisar las afirmaciones

| Documento | Qué es |
|---|---|
| [CLAIMS.md](../CLAIMS.md) · [CLAIMS.en.md](../CLAIMS.en.md) | Cada afirmación, el archivo que la sostiene y su límite |
| [FINDINGS.md](../FINDINGS.md) · [FINDINGS.en.md](../FINDINGS.en.md) | Nuestros errores (F1 a F30), las predicciones que fallaron y las decisiones de Cristian |
| [TRAZABILIDAD.md](../TRAZABILIDAD.md) · [TRAZABILIDAD.en.md](../TRAZABILIDAD.en.md) | Requisito → historia → criterio → prueba → registro previo, script, recibos y veredicto. El archivo en español lo genera `tools/trazabilidad.py` |
| [alpoge/REVISION-remark.md](alpoge/REVISION-remark.md) | Las 25 afirmaciones de la nota de Alpöge: medidas, pendientes y no comprobables |
| [alpoge/remark.es.md](alpoge/remark.es.md) | Traducción no oficial al español de la nota de Alpöge |
| [features/README.md](../features/README.md) · [features/README.en.md](../features/README.en.md) | Las pruebas como historias de usuario en Gherkin |
| `experiments/<id>/RESULTADOS.md` | El resultado de cada prueba, por ejemplo [TC017](../experiments/TC017/RESULTADOS.md), [TC019](../experiments/TC019/RESULTADOS.md) o [TC021](../experiments/TC021/RESULTADOS.md) |
| [`prereg/`](../prereg/) | El registro previo de cada prueba, commiteado antes de correr |

## Quiero repetirlo

| Documento | Qué es |
|---|---|
| [REPRODUCE.es.md](REPRODUCE.es.md) · [REPRODUCE.md](REPRODUCE.md) | Cómo correr `verificar.py`, qué revisa, el estado en esta rama y cómo se hicieron las corridas pesadas |
| [`verificar.py`](../verificar.py) | Un comando, seis chequeos, una huella |
| [PLAN-fase-build.md](PLAN-fase-build.md) · [PLAN-fase-build.en.md](PLAN-fase-build.en.md) | El plan de corrida y los comandos exactos de TC017, TC019, TC020 y TC021 en war |
| [`tools/`](../tools/) | `evidencia.py` (recibos), `merkle.py` (manifiesto y raíz), `trazabilidad.py` (genera TRAZABILIDAD.md) y ayudas para videos y gráficas |
| [`evidence/`](../evidence/) · [`trazabilidad/`](../trazabilidad/) | Recibos, logs y salidas de cada corrida; el manifiesto y la raíz de Merkle |

## Sé Lean

| Documento | Qué es |
|---|---|
| [CONTEXTO-ALPOGE.md](CONTEXTO-ALPOGE.md) · [CONTEXTO-ALPOGE.en.md](CONTEXTO-ALPOGE.en.md) | Qué publicó Alpöge, sus enunciados, la búsqueda de atajos y la superficie de ataque |
| [`lean-alpoge/`](../lean-alpoge/) | Proyecto de Lean de TC018 y TC023, con el toolchain y el Mathlib `0df444a` de Alpöge |
| [`lean/`](../lean/) | Proyecto de Lean de TC001, TC002 y TC011-lean (Lean v4.36.0) |
| [`lean-tc022a/`](../lean-tc022a/) | Proyecto de Lean de TC022a (la caché de Mathlib contra un build desde la fuente) |

## Sobre el proyecto

| Documento | Qué es |
|---|---|
| [PLAN.md](../PLAN.md) · [PLAN.en.md](../PLAN.en.md) | El plan original por fases |
| [INVENTARIO.md](INVENTARIO.md) | Fase 0: qué existe sobre la hipótesis de Riemann y qué se puede auditar de verdad, con fuentes |
| [`plan-externo/v1.0/`](../plan-externo/v1.0/README.md) | El plan de pruebas externo (en inglés), su revisión y sus 18 defectos |
| [BRIEF-fase-build-alpoge.md](BRIEF-fase-build-alpoge.md) | El brief de la fase con build sobre la prueba de Alpöge |
| [TRASPASO.md](TRASPASO.md) | Notas de traspaso: cómo va cada corrida y las lecciones para la siguiente |
| [borradores/issue-tamnd-verify-source.md](borradores/issue-tamnd-verify-source.md) (en) | Borrador de issue para el espejo tamnd; no publicado |
| [site/pruebas/REVISION-2026-11-25.md](../site/pruebas/REVISION-2026-11-25.md) | Revisión del sitio para niños y de cómo se ve el repositorio en GitHub |
| [site/pruebas/LECTURA-NINO-2026-11-25.md](../site/pruebas/LECTURA-NINO-2026-11-25.md) | Una IA leyendo el sitio como lo haría alguien de 10 años (no es una prueba con niños de verdad) |
| [CONTRIBUTING.es.md](../CONTRIBUTING.es.md) · [CONTRIBUTING.md](../CONTRIBUTING.md) | Reglas para cambiar este repositorio |
| [CITATION.cff](../CITATION.cff) | Cómo citarlo (todavía sin DOI) |
| [`PENDIENTES.md`](PENDIENTES.md) | Pendientes, en orden, antes de publicar |
