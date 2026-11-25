# Prueba F2 · Resultados (parcial: falta Schoenfeld)

Registro previo: [prereg/F2-schoenfeld-y-bach.md](../../prereg/F2-schoenfeld-y-bach.md).
Ejecutada el 2026-11-25 a las 19:25 UTC en la MacBook de Cristian, con `pdftotext` de Poppler.
La corrió un asistente de IA (Claude Code, Opus 5.5) a pedido de Cristian Guerra.
Recibo: `evidence/F2/F2.run.json` (repo en `3d99b48`, `cambios_sin_commit: false`).

## Fuentes

| Id | Archivo | Origen | SHA-256 |
|---|---|---|---|
| B1 | `bach1990.pdf` (1 971 995 bytes) | Lo bajó Cristian de ams.org a `~/Downloads/S0025-5718-1990-1023756-8.pdf`. La segunda copia, «(1)», es idéntica byte por byte | `a550983a9758ea38548a73ac33b4d45c9ffd7c900beda7a41cf706951b6fed30` |
| S1 | `schoenfeld1976.pdf` | **No llegó**: en `~/Downloads` solo estaba Bach (dos veces) | — |

## Veredictos

| Id | Afirmación | Veredicto |
|---|---|---|
| B-A | Bajo GRH, todo impar compuesto n tiene un testigo fuerte a ≤ 2 ln² n (TC010) | **CONFIRMADA, con matices.** Lo que dice Bach se cita abajo |
| S-A, S-B, S-C | Schoenfeld: corolario 1 (π − li, x ≥ 2657), cota de ψ (x ≥ 73,2) y su número de teorema | **SIN_ARCHIVO.** Se repite como F2-b cuando llegue el PDF |

### Lo que dice Bach (B1)

- **Teorema 2 (ERH)**, p. 372 (página 18 del PDF): «Let G be a nontrivial subgroup of ℤ/(m)* such that n ∈ G for all positive n < x. Then x < 2(log m)².»
- **La consecuencia**, pp. 372–373: «if the ERH is true, then a composite number m has a witness for its compositeness (in the sense of [30 or 43]) that is at most 2 log² m». [30] es Miller 1976 y [43] es Solovay–Strassen 1977.
- **El exponente:** en el texto extraído se pierde el «²» (sale «2 log m» o «2(log m)~»). Se leyó en la imagen de las páginas 18 y 19 del PDF, renderizadas con `pdftoppm -r 110`.

### Matices frente a como lo cita TC010

- Bach dice **ERH** (hipótesis de Riemann extendida); TC010 dice GRH. Para los caracteres de Dirichlet, que es lo que usa este teorema, son la misma hipótesis.
- El «testigo en el sentido de Miller» es el testigo fuerte de Miller–Rabin que mide TC010. La cota vale para **todo compuesto m**; TC010 solo la usa con impares.
- **La base del logaritmo:** en lo extraído el artículo no la declara explícitamente. Por el contexto (li, ψ y ζ en las demostraciones) es el natural, pero eso es **inferido**. Con log₂ la cota sería más alta, así que el «0 violaciones» de TC010 seguiría valiendo.
- **No es una predicción:** el texto ya se había leído antes de registrar F2 (está declarado allí).

## Qué NO dice

- Nada sobre GRH ni sobre RH. Solo confirma que el enunciado que TC010 pone a prueba es el que publicó Bach.
- No revisa la demostración de Bach.
