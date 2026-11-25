# Prueba F1 · Fuentes de las pruebas de primos (TC006, TC009 y TC010)

Registrado el 2026-11-25, antes de descargar cualquier fuente y antes de escribir `experiments/F1/`.

Uso de IA: lo escribe un asistente de IA (Claude Code en la Mac de Cristian, Opus 5.5) a pedido de Cristian Guerra. Las predicciones salen de la memoria del asistente.

## Por qué

TC006, TC009 y TC010 se corrieron en un contenedor cuyo proxy bloqueaba OEIS, NIST, arXiv y AMS (HTTP 000 o 403).
Las cifras que no se pudieron calcular salieron de la memoria del asistente y quedaron **sin confirmar** en `FINDINGS.md`.
Desde la Mac sí abren OEIS, NIST y arXiv. AMS responde 403 a una descarga directa (comprobado antes de registrar), así que Schoenfeld 1976 y Bach 1990 quedan fuera de este caso.

## Fuentes

Cada fuente se descarga una vez y se guarda su SHA-256. Los PDF no se commitean: se guardan su hash y los pasajes citados.

| Id | Fuente | URL |
|---|---|---|
| O1 | OEIS A006880, π(10^n) | https://oeis.org/A006880/b006880.txt |
| O2 | OEIS A007053, π(2^n) | https://oeis.org/A007053/b007053.txt |
| O3 | OEIS A014233, el menor impar compuesto que es pseudoprimo fuerte para las n primeras bases primas | https://oeis.org/A014233/b014233.txt |
| N1 | FIPS 186-5 (NIST, 2023) | https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.186-5.pdf |
| X1 | arXiv 2109.02249 | https://arxiv.org/pdf/2109.02249 |

## Afirmaciones y predicciones

| Id | Afirmación del repo | Dónde | Contra | Predicción |
|---|---|---|---|---|
| A1 | π(10^k) para k = 1…12 es `MEMORIA` de `verificar_tc006.py` (4 … 37 607 912 018) | TC006, H2 | O1 | **CONFIRMADA** en los 12 valores |
| A2 | π(2³²) = 203 280 221 | TC010, H3 | O2 | **CONFIRMADA** |
| A3 | A014233 empieza 2047, 1 373 653, 25 326 001, 3 215 031 751; los términos 9, 10 y 11 son 3 825 123 056 546 413 051; el 12 es 318 665 857 834 031 151 167 461 y el 13 es 3 317 044 064 679 887 385 961 981 | TC010, H5 | O3 | **CONFIRMADA** |
| A4 | El menor testigo máximo bajo 2³² es 11, en 3 215 031 751 (medido en TC010). Equivale a que A014233(4) = 3 215 031 751 sea < 2³² y A014233(5) > 2³² | TC010, H2 | O3 | **CONFIRMADA** |
| A5 | FIPS 186-5 rechaza p y q cuando \|p − q\| ≤ 2^(nlen/2 − 100), en el apéndice A.1.3 | TC009, G1 | N1 | El texto está en N1: **CONFIRMADA**. El número de apartado es lo que más puede fallar (confianza media) |
| A6 | Para los primos probables «aleatorios» de A.1.3, FIPS 186-5 no exige ninguna condición sobre la factorización de p − 1 | TC009, M5 | N1 | **CONFIRMADA** (confianza media) |
| A7 | La cota de Schoenfeld \|π(x) − li(x)\| < √x·ln x/(8π) vale sin RH para 2657 ≤ x ≤ 1,101·10²⁶, según arXiv 2109.02249 | TC006, prereg | X1 | El artículo lo dice: **CONFIRMADA** (confianza baja en la cifra 1,101·10²⁶) |

## Reglas

- **Para OEIS:** el script compara número contra número con el b-file. CONFIRMADA si todos coinciden, REFUTADA si alguno no coincide, SIN_ACCESO si la descarga falla.
- **Para los PDF:** el script extrae el texto con `pdftotext -layout` y guarda los pasajes que contienen ciertas cadenas fijadas aquí. El veredicto lo da el asistente leyendo esos pasajes y queda citado en `RESULTADOS.md`.
  - A5: `nlen/2` junto a `100`.
  - A6: el texto de A.1.3.
  - A7: `2657` y `1.101` (o `1,101`).
- Si el texto de un PDF no se puede extraer, el veredicto es SIN_ACCESO, no CONFIRMADA.
- No se corrigen las predicciones después de ver las fuentes. Si una sale REFUTADA, se publica así y se corrige el `RESULTADOS.md` de la prueba original con una nota fechada.

## Qué NO dice

- Que las fuentes estén bien: OEIS y NIST se toman como referencia, no se auditan.
- Nada sobre Schoenfeld 1976 ni Bach 1990, que no abrieron. Siguen **sin confirmar**.
- No cambia ningún veredicto de TC006, TC009 ni TC010: esas pruebas ya calcularon sus cifras, y aquí solo se confirma la procedencia de lo que salió de memoria.
