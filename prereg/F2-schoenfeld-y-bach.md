# Prueba F2 · Schoenfeld 1976 y Bach 1990 en la fuente

Registrado el 2026-11-25, antes de tener el PDF de Schoenfeld. **El de Bach ya se leyó antes de este registro (se declara abajo).**

Uso de IA: lo escribe un asistente de IA (Claude Code en la Mac de Cristian, Opus 5.5) a pedido de Cristian Guerra.

## Por qué

En F1, AMS respondió 403 a la descarga directa. Cristian bajó los PDF desde su navegador a `~/Downloads`.
El script los copia a `experiments/F2/fuentes/`, que no se commitea por derechos de autor, y guarda su SHA-256 y los pasajes que contienen las cadenas fijadas aquí.

| Id | Fuente | Archivo esperado |
|---|---|---|
| B1 | E. Bach, «Explicit bounds for primality testing and related problems», Math. Comp. 55 (1990), 355–380, DOI 10.1090/S0025-5718-1990-1023756-8 | `bach1990.pdf` |
| S1 | L. Schoenfeld, «Sharper bounds for the Chebyshev functions θ(x) and ψ(x). II», Math. Comp. 30 (1976), 337–360, DOI 10.1090/S0025-5718-1976-0457374-X | `schoenfeld1976.pdf` |

## Afirmaciones y predicciones

| Id | Afirmación del repo | Dónde | Predicción |
|---|---|---|---|
| B-A | Bajo GRH, todo impar compuesto n tiene un testigo fuerte a ≤ 2 ln² n | TC010, H1 | **CONFIRMADA** (ya visto, ver abajo) |
| S-A | Bajo RH, \|π(x) − li(x)\| < √x·ln x/(8π) para x ≥ 2657, y es el **corolario 1** | TC006 | **CONFIRMADA** (ya está confirmada de segunda mano por Johnston en F1) |
| S-B | Bajo RH, \|ψ(x) − x\| < √x·ln²x/(8π) para x ≥ 73,2 | TC009, H6 y d2 | **CONFIRMADA** en la cota y en el umbral 73,2 |
| S-C | La de ψ es el **Teorema 10** | TC009 | Confianza baja. Se publica el número que diga el artículo |

## Reglas

- Pasajes con: B1 `witness`, `2 log` y `Theorem 2`; S1 `2657`, `73.2`, `8` junto a `pi` o `π`, `Corollary 1` y `Theorem 10`.
- Si el texto extraído pierde exponentes (el PDF es un escaneo con OCR), el exponente se lee en la imagen de la página. En `RESULTADOS.md` se dice qué página.
- Si falta el archivo de una fuente, sus afirmaciones quedan SIN_ARCHIVO, y se repite como F2-b cuando llegue.

## Ya visto antes de registrar (se declara)

- B1 ya está leído. La consecuencia de los teoremas 2 y 3 (pp. 372–373) dice que, si la ERH es cierta, todo compuesto m tiene un testigo «in the sense of [30 or 43]» (Miller, o Solovay–Strassen) que es «at most 2 log² m».
  En el texto extraído el «²» se pierde, y se vio en la imagen de las páginas 18 y 19 del PDF.
  La predicción de B-A se escribe después de haberlo visto: **no cuenta como predicción**.
- S1 no se ha abierto. Del corolario 1 solo se sabe lo que cita Johnston (F1).
