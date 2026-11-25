# language: es
# Registro previo: prereg/F1-fuentes-de-los-primos.md (commit 48107a3); prereg/F2-schoenfeld-y-bach.md (commit 7d6e201, tomado de git log: F2/RESULTADOS.md no lo cita)
# Resultados: experiments/F1/RESULTADOS.md, experiments/F2/RESULTADOS.md
# Evidencia: evidence/F1/, evidence/F2/
# Apoya a TC006, TC009 y TC010 (features/05-consecuencias-conocidas.feature y features/06-primos-y-criptografia.feature). Ningún veredicto de esas pruebas cambia.

@HU-F
Característica: Lo que salió de memoria se confirma en la fuente original
  Como revisor de las pruebas de primos
  Quiero contrastar cada cifra y cada cita que un asistente escribió de memoria con OEIS, NIST, arXiv y los artículos de Schoenfeld y Bach
  Para que ninguna conclusión descanse en un dato que nadie abrió

  Antecedentes:
    Dado la MacBook de Cristian con pdftotext de Poppler
    Y que el veredicto de los PDF lo da el asistente leyendo los pasajes guardados, como se registró

  @CA-F.1 @F1 @cumple
  Esquema del escenario: Las siete afirmaciones de F1 se confirman en la fuente
    Dado la afirmación "<afirmación>"
    Cuando la comparo con "<fuente>"
    Entonces sale CONFIRMADA, como se predijo: "<observado>"
    Y la evidencia queda en "evidence/F1/F1-b.json"
    Pero OEIS, NIST y Johnston se toman como referencia: no se auditan

    Ejemplos:
      | afirmación                                                  | fuente                       | observado                                         |
      | A1 · π(10^k), k = 1…12, de la tabla de memoria de TC006      | OEIS A006880                 | 12 de 12                                          |
      | A2 · π(2³²) = 203 280 221 (TC010)                            | OEIS A007053                 | confirmada                                        |
      | A3 · términos 1–4 y 9–13 de A014233 (TC010)                  | OEIS A014233                 | 9 de 9                                            |
      | A4 · menor testigo máximo bajo 2³² = 11                      | OEIS A014233                 | 3 215 031 751 < 4 294 967 296 < 2 152 302 898 747 |
      | A5 · FIPS 186-5 rechaza si \|p − q\| ≤ 2^(nlen/2 − 100)        | FIPS 186-5, A.1.3            | paso 5.5 de A.1.3                                 |
      | A6 · A.1.3 no exige nada sobre la factorización de p − 1     | FIPS 186-5, A.1.3            | solo pide GCD(p − 1, e) = 1 (paso 4.5)            |
      | A7 · Schoenfeld sin RH para 2657 ≤ x ≤ 1,101·10²⁶            | arXiv 2109.02249v2 (Johnston) | resumen y corolario 3.3                          |

  @CA-F.2 @F1 @falla
  Escenario: La primera corrida de F1 no pudo descargar, y su recibo se movió por error
    Cuando la primera corrida descarga con urllib de Python
    Entonces OEIS y NIST responden 403
    Y al archivarla, el orquestador movió sus archivos y su recibo quedó apuntando a un F1.json de otra corrida
    Y el guardián (chequeo 2) lo detectó; la primera corrida volvió a su lugar y la buena se repitió como F1-b
    Y la evidencia queda en "evidence/F1/F1.run.json"
    Pero F1-b descargó los mismos 5 archivos, con los mismos SHA-256, y dio los mismos veredictos que la corrida intermedia

  @CA-F.3 @F2 @cumple
  Esquema del escenario: Schoenfeld 1976 dice lo que citan TC006 y TC009
    Dado el PDF de Schoenfeld con SHA-256 "8c3cac1ee52eb05af05ec410adc587a18505a46aacdde41ae097038b0e7c3897"
    Cuando leo "<dónde>" en la imagen de la página, porque el OCR pierde los exponentes
    Entonces la afirmación "<afirmación>" sale CONFIRMADA, como se predijo
    Y la evidencia queda en "evidence/F2/F2-b.json"
    Pero que el logaritmo sea el natural es la convención de Rosser y Schoenfeld: no se comprobó en esa referencia

    Ejemplos:
      | afirmación                                                     | dónde                         |
      | S-A · \|π(x) − li(x)\| < √x·ln x/(8π) para x ≥ 2657, corolario 1 | corolario 1, p. 339           |
      | S-B · \|ψ(x) − x\| < √x·ln²x/(8π) para x ≥ 73,2                  | teorema 10, fórmula (6.2), p. 337 |
      | S-C · la cota de ψ es el teorema 10                            | teorema 10, p. 337            |

  @CA-F.4 @F2 @cumple
  Escenario: Bach 1990 confirma la cota que usa TC010, con matices
    Dado el PDF de Bach con SHA-256 "a550983a9758ea38548a73ac33b4d45c9ffd7c900beda7a41cf706951b6fed30"
    Cuando leo el teorema 2 y su consecuencia, pp. 372–373, en la imagen de las páginas 18 y 19
    Entonces dice que, si la ERH es cierta, un compuesto m tiene un testigo de que es compuesto (en el sentido de Miller o de Solovay–Strassen) que es a lo sumo 2 log² m
    Y la afirmación B-A sale CONFIRMADA, con matices: Bach dice ERH y TC010 dice GRH, y la base del logaritmo se infiere
    Y la evidencia queda en "evidence/F2/F2-b.json"
    Pero no cuenta como predicción: el texto ya se había leído antes de registrar F2

  @CA-F.5 @pendiente
  Escenario: Lo que sigue sin confirmar en la fuente
    Dado las citas de TC009 a FIPS 186-4 §B.3.3, a Pollard 1974 y a Cramér
    Cuando se busquen en la fuente
    Entonces se sabrá si dicen lo que se les atribuye
    Pero hoy no hay evidencia de ellas: ni en evidence/F1/ ni en evidence/F2/
    # FINDINGS.md, «Sin confirmar». FIPS 186-4 no se abrió; Pollard y Cramér no se buscaron.
