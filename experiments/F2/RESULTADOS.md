# Prueba F2 · Resultados

Registro previo: [prereg/F2-schoenfeld-y-bach.md](../../prereg/F2-schoenfeld-y-bach.md).
Ejecutada el 2026-11-25 a las 19:25 UTC en la MacBook de Cristian, con `pdftotext` de Poppler.
La corrió un asistente de IA (Claude Code, Opus 5.5) a pedido de Cristian Guerra.
Recibos: `evidence/F2/F2.run.json` (solo Bach). Cuenta **`evidence/F2/F2-b.run.json`**, del mismo día a las 19:28 UTC, repo en `3259573`, `cambios_sin_commit: false`, con las dos fuentes. El primero: (repo en `3d99b48`, `cambios_sin_commit: false`).

## Fuentes

| Id | Archivo | Origen | SHA-256 |
|---|---|---|---|
| B1 | `bach1990.pdf` (1 971 995 bytes) | Lo bajó Cristian de ams.org a `~/Downloads/S0025-5718-1990-1023756-8.pdf`. La segunda copia, «(1)», es idéntica byte por byte | `a550983a9758ea38548a73ac33b4d45c9ffd7c900beda7a41cf706951b6fed30` |
| S1 | `schoenfeld1976.pdf` (1 795 864 bytes) | En la primera corrida no estaba: en `~/Downloads` solo había Bach, dos veces. Cristian lo bajó de ams.org a `~/Downloads/S0025-5718-1976-0457374-X.pdf` y se corrió F2-b. Bach dio el mismo SHA-256 en las dos corridas | `8c3cac1ee52eb05af05ec410adc587a18505a46aacdde41ae097038b0e7c3897` |

## Veredictos

| Id | Afirmación | Veredicto |
|---|---|---|
| B-A | Bajo GRH, todo impar compuesto n tiene un testigo fuerte a ≤ 2 ln² n (TC010) | **CONFIRMADA, con matices.** Lo que dice Bach se cita abajo |
| S-A | Bajo RH, \|π(x) − li(x)\| < √x·ln x/(8π) para x ≥ 2657, y es el corolario 1 | **CONFIRMADA** (predicha) |
| S-B | Bajo RH, \|ψ(x) − x\| < √x·ln²x/(8π) para x ≥ 73,2 | **CONFIRMADA** (predicha) |
| S-C | La de ψ es el Teorema 10 | **CONFIRMADA** (predicha con confianza baja) |

### Lo que dice Bach (B1)

- **Teorema 2 (ERH)**, p. 372 (página 18 del PDF): «Let G be a nontrivial subgroup of ℤ/(m)* such that n ∈ G for all positive n < x. Then x < 2(log m)².»
- **La consecuencia**, pp. 372–373: «if the ERH is true, then a composite number m has a witness for its compositeness (in the sense of [30 or 43]) that is at most 2 log² m». [30] es Miller 1976 y [43] es Solovay–Strassen 1977.
- **El exponente:** en el texto extraído se pierde el «²» (sale «2 log m» o «2(log m)~»). Se leyó en la imagen de las páginas 18 y 19 del PDF, renderizadas con `pdftoppm -r 110`.

### Matices frente a como lo cita TC010

- Bach dice **ERH** (hipótesis de Riemann extendida); TC010 dice GRH. Para los caracteres de Dirichlet, que es lo que usa este teorema, son la misma hipótesis.
- El «testigo en el sentido de Miller» es el testigo fuerte de Miller–Rabin que mide TC010. La cota vale para **todo compuesto m**; TC010 solo la usa con impares.
- **La base del logaritmo:** en lo extraído el artículo no la declara explícitamente. Por el contexto (li, ψ y ζ en las demostraciones) es el natural, pero eso es **inferido**. Con log₂ la cota sería más alta, así que el «0 violaciones» de TC010 seguiría valiendo.
- **No es una predicción:** el texto ya se había leído antes de registrar F2 (está declarado allí).

### Lo que dice Schoenfeld (S1)

El texto extraído es un OCR malo (sale «87T» en vez de «8π» y «*» en vez de «x»). Por eso todo lo que sigue se leyó en la imagen de las páginas 1 y 3 del PDF (pp. 337 y 339), renderizadas con `pdftoppm -r 110`.

- **Teorema 10**, p. 337: «If the Riemann hypothesis holds, then … (6.2) |ψ(x) − x| < (1/8π) √x log²x if 73.2 ≤ x».
  En el mismo teorema están (6.1) para x ≥ 23·10⁸, (6.3) para θ con x ≥ 599, y las cotas de un lado (6.4) y (6.5).
- **Corolario 1**, p. 339: «If the Riemann hypothesis holds, then (6.18) |π(x) − li(x)| < (√x log x)/(8π) if 2,657 ≤ x».
- **Las desigualdades de los umbrales son «≤»**, como las usan TC006 (x ≥ 2657) y TC009 (x ≥ 73,2).
- **El logaritmo:** el artículo sigue las notaciones de Rosser y Schoenfeld [11] («adhere to the same notations»). Que sea el natural es la convención de esa serie, **no se comprobó en [11]**.

## Qué NO dice

- Nada sobre GRH ni sobre RH. Solo confirma que los enunciados que ponen a prueba TC006, TC009 y TC010 son los que publicaron Schoenfeld y Bach.
- No revisa las demostraciones.

> **Nota del 2026-11-25 (G2):** los PDF se movieron de `experiments/F2/fuentes/` a `fuentes-externas/F2/`, que también está en `.gitignore` y queda fuera de los datos que cubre la raíz de Merkle. Ningún recibo de F2 cita esos archivos: sus hashes están en `F2.json` y `F2-b.json`.
