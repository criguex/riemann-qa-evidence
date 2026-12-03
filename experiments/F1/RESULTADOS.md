# Prueba F1 · Resultados

Registro previo: [prereg/F1-fuentes-de-los-primos.md](../../prereg/F1-fuentes-de-los-primos.md), commit `48107a3`.
Ejecutada el 2026-11-25 a las 19:22 UTC en la MacBook de Cristian (Python 3.15.2, `pdftotext` de Poppler).
La corrió un asistente de IA (Claude Code, Opus 5.5) a pedido de Cristian Guerra.
Recibo: `evidence/F1/F1-b.run.json` (repo en `11356d9`, `cambios_sin_commit: false`).

## Declarado

- **Tres corridas, cuenta la última (F1-b):**
  1. **F1** (`evidence/F1/F1.*`): descargaba con `urllib` de Python, y OEIS y NIST le respondieron 403. Desde entonces el script descarga con `curl`, que en la comprobación previa sí abría. Las fuentes, las afirmaciones y las cadenas de búsqueda no cambiaron.
  2. **Corrida intermedia** (19:20 UTC, repo en `b255531`): ya con `curl`, dio lo mismo que F1-b. Se commiteó en `6f712c1` bajo `evidence/F1/F1.*` después de haber movido la primera a otra carpeta, y el guardián (chequeo 2) avisó que el recibo de la primera ya no encontraba su `F1.json`. Error nuestro: un recibo no se mueve.
  3. **F1-b**: la primera volvió a su lugar y la buena se repitió con otro nombre, como TC009-d y TC009-d2. Descargó los mismos 5 archivos, byte por byte (mismos SHA-256), y dio los mismos veredictos.
- **AMS (Schoenfeld 1976 y Bach 1990)** responde 403 a una descarga directa. No se intentó saltar ese bloqueo.
- **De A5 a A7 el veredicto lo da el asistente** leyendo los pasajes guardados en `F1-b.json`, como se registró antes. Abajo se citan.

## Fuentes descargadas

| Id | Fuente | Bytes | SHA-256 |
|---|---|---|---|
| O1 | OEIS A006880 (b-file) | 521 | `8111c06f…02cd08a3` |
| O2 | OEIS A007053 (b-file) | 1572 | `6f4f5aac…9f7d8179b` |
| O3 | OEIS A014233 (b-file) | 285 | `88d59a5c…278944b72` |
| N1 | FIPS 186-5 (NIST, PDF) | 1 844 414 | `fbb9c7c2…9b619140c5` |
| X1 | arXiv 2109.02249v2 (Johnston, PDF) | 190 961 | `5bc9cafa…9e50f6367b` |

Los PDF no se commitean (`experiments/F1/descargas/` está en `.gitignore`). Sus hashes completos están en `F1-b.json`.

## Veredictos

| Id | Afirmación | Fuente | Veredicto | Predicho |
|---|---|---|---|---|
| A1 | π(10^k), k = 1…12, de la tabla de memoria de TC006 | O1 | **CONFIRMADA**: 12 de 12, incluidos π(10¹¹) = 4 118 054 813 y π(10¹²) = 37 607 912 018 | sí |
| A2 | π(2³²) = 203 280 221 (TC010) | O2 | **CONFIRMADA** | sí |
| A3 | Términos 1–4 y 9–13 de A014233 (TC010) | O3 | **CONFIRMADA**: 9 de 9 | sí |
| A4 | Menor testigo máximo bajo 2³² = 11: A014233(4) < 2³² < A014233(5) | O3 | **CONFIRMADA**: 3 215 031 751 < 4 294 967 296 < 2 152 302 898 747 | sí |
| A5 | FIPS 186-5, A.1.3: se rechaza si \|p − q\| ≤ 2^(nlen/2 − 100) | N1 | **CONFIRMADA**: A.1.3, paso 5.5. La misma condición aparece en A.1.2 (paso 8), A.1.4 (paso 8), A.1.5 (paso 7) y A.1.6 (paso 6) | sí |
| A6 | A.1.3 no exige nada sobre la factorización de p − 1 | N1 | **CONFIRMADA**: sobre p − 1 solo pide `GCD(p − 1, e) = 1` (paso 4.5). Que p − 1 tenga un factor primo p₁ es del caso B, «Primes with Conditions» (A.1.4 a A.1.6), que es otro método y no es obligatorio | sí |
| A7 | Schoenfeld vale sin RH para 2657 ≤ x ≤ 1,101·10²⁶ (arXiv 2109.02249) | X1 | **CONFIRMADA**: resumen y corolario 3.3, con T = 3·10¹² de Platt y Trudgian | sí |

**7 de 7 confirmadas, 0 refutadas.**

### Pasajes citados

- **A5 (N1, A.1.3):** «5.5 If (|p – q| ≤ 2^(nlen/2 – 100)), then go to step 5.2.»
  En el texto extraído el exponente sale sin superíndice: `2nlen/2 – 100`.
- **A6 (N1, A.1.3, paso 4.5):** «If (GCD(p − 1, e) = 1), then 4.5.1 Test p for primality as specified in Appendix B.3 …».
  Y en A.1.1: «B. Both p and q are randomly generated prime numbers that satisfy the following additional conditions (Primes with Conditions): (p–1) has a prime factor p1 …», que es una opción frente a A («Both p and q are randomly generated prime numbers … Probable primes (see Appendix A.1.3)»).
- **A7 (X1, resumen):** «we get that |π(x) − li(x)| < √x log x/8π for 2657 ≤ x ≤ 1.101 · 10^26».
  Corolario 3.3: «The bounds (3.3)-(3.6) hold for x ≤ 1.101 · 10^26».

## Dato extra (no se registró como afirmación)

- La introducción de X1 dice: «In 1976, Schoenfeld [Sch76, Corollary 1] proved that under assumption of the Riemann hypothesis, |π(x) − li(x)| < √x/(8π) · log x for x ≥ 2657».
  Coincide con lo que cita el registro previo de TC006 («corolario 1, para x ≥ 2657»). Es una confirmación **de segunda mano**: el artículo de Schoenfeld no se abrió.

## Sigue sin confirmar

- **Schoenfeld 1976 en la fuente:** la cota de ψ, |ψ(x) − x| < √x·ln²x/(8π) para x ≥ 73,2 (TC009), con su número de teorema. AMS da 403.
- **Bach 1990:** el menor testigo es menor que 2 ln² n bajo la hipótesis de Riemann extendida (TC010). AMS da 403.
- Que la condición de FIPS 186-5 venga de FIPS 186-4 §B.3.3, como dice el registro previo de TC009: FIPS 186-4 no se abrió.
- Pollard 1974 y Cramér (TC009): no se buscaron.
- Que la verificación de RH hasta 3·10¹² (Platt y Trudgian) sea correcta: X1 la usa y aquí no se revisa.

## Qué NO dice

- Que OEIS, NIST o Johnston no tengan errores: se usan como referencia.
- Ningún veredicto de TC006, TC009 ni TC010 cambia. Aquí solo se confirma la procedencia de lo que salió de memoria, y todo coincidió.

> **Nota del 2026-11-25 (G2):** las descargas se movieron de `experiments/F1/descargas/` a `fuentes-externas/F1/`, que también está en `.gitignore` y queda fuera de los datos que cubre la raíz de Merkle. Ningún recibo de F1 cita esos archivos: sus hashes están en `F1-b.json`.
