English: [README.en.md](README.en.md)

# Escenarios en Gherkin

Cada archivo `.feature` es una historia de usuario de la auditoría, escrita en Gherkin en español (`# language: es`): **Dado** el contexto, **Cuando** la acción y **Entonces** el resultado que se puede medir. La línea **Pero** de cada escenario dice lo que ese escenario no afirma.

Las historias siguen la cadena de [TRAZABILIDAD.md](../TRAZABILIDAD.md): requisito (REQ-RH) → historia (US) → criterio → caso de prueba (TC). Lo que no viene del plan externo (las pruebas previas, R0, las fuentes F1 y F2, y la prueba de Alpöge) tiene su propia historia.

## Índice

| Archivo | Historia | Casos | Escenarios | Estado |
| --- | --- | --- | --- | --- |
| [00-pruebas-previas.feature](00-pruebas-previas.feature) | HU-00 · La tabla de Odlyzko y nuestro contador de ceros merecen confianza | A, B, B2, C | 9 | 6 cumple · 2 falla (1 inválida: B) · 1 sobrevive |
| [01-revision-del-plan.feature](01-revision-del-plan.feature) | HU-R0 · Las cifras del plan externo se revisan antes de usarlo | R0 | 3 | 2 cumple · 1 medición |
| [02-enunciado-en-lean.feature](02-enunciado-en-lean.feature) | HU-01 (REQ-RH-001) · El enunciado en Lean es el de Mathlib y las versiones cambiadas no pasan | TC001, TC002 | 11 | 9 cumple · 1 sobrevive · 1 falla |
| [03-ceros-del-millon.feature](03-ceros-del-millon.feature) | HU-02 (REQ-RH-002) · El primer millón de ceros coincide con la tabla y con un motor propio | TC003, TC003C, TC003B, TC003D | 15 | 12 cumple · 1 sobrevive · 1 falla · 1 pendiente |
| [04-malla-y-certificados.feature](04-malla-y-certificados.feature) | HU-02 (REQ-RH-002) · Una malla gruesa no se salta ceros sin que nadie lo note, y un certificado falso no pasa | TC004, TC005 | 10 | 8 cumple · 1 sobrevive · 1 pendiente |
| [05-consecuencias-conocidas.feature](05-consecuencias-conocidas.feature) | HU-03 (REQ-RH-003) · Las consecuencias conocidas de la hipótesis se cumplen en rangos finitos | TC006, TC007, TC008 | 13 | 7 cumple · 2 falla · 3 bloqueado · 1 medición |
| [06-primos-y-criptografia.feature](06-primos-y-criptografia.feature) | HU-04 (REQ-RH-004) · Los primos de tamaño RSA se comportan como dice la teoría y los monitores ven las trampas | TC009 (a, b, c, d y d2), TC010 | 14 | 10 cumple · 2 sobrevive · 2 falla (1 inválida: C-d2 de TC009-d) |
| [07-integridad.feature](07-integridad.feature) | HU-05 (REQ-RH-005) · Los guardianes de datos y de Lean atrapan las trampas sembradas | TC011-datos, TC011-lean, G1, G2 | 18 | 13 cumple · 2 sobrevive · 3 falla |
| [08-reproducibilidad.feature](08-reproducibilidad.feature) | HU-05 (REQ-RH-005) · verificar.py da la misma huella en otros intérpretes, entornos y en GitHub | TC012 | 6 | 4 cumple · 1 sobrevive · 1 falla |
| [09-fuentes.feature](09-fuentes.feature) | HU-F · Lo que salió de memoria se confirma en la fuente original | F1, F2 | 5 | 3 cumple · 1 falla · 1 pendiente |
| [10-candados-estres.feature](10-candados-estres.feature) | HU-CANDADOS · Un candado RSA no se abre sin conocer p y q, y uno mal hecho sí (estación 6 del sitio) | TC024 (y TC024-b, TC024-c, TC024-d) | 12 | 10 cumple · 1 sobrevive · 1 falla (fallos latentes de la página, corregidos en TC024-d) |
| [11-guardian-de-candados.feature](11-guardian-de-candados.feature) | HU-CANDADOS · Un guardián que ve los candados débiles (G3: tamaño, lisura de p − 1, \|p − q\| y mcd(p − 1, e)) | TC025 | 9 | 7 cumple · 2 sobrevive (punto ciego de la cota B y rango de e, predichos) |
| [alpoge/01-piloto-build.feature](alpoge/01-piloto-build.feature) | HU-B0 · Medir cuánto cuesta compilar la prueba de Alpöge antes de compilarla entera | B0 | 4 | 3 cumple · 1 medición |
| [alpoge/02-integridad-del-espejo.feature](alpoge/02-integridad-del-espejo.feature) | HU-ALP-1 · Los guardianes del espejo tamnd ven los cambios a la prueba de Alpöge | TC013 | 6 | 4 cumple · 2 sobrevive |
| [alpoge/03-cifras-y-cierre.feature](alpoge/03-cifras-y-cierre.feature) | HU-ALP-2 · Las cifras publicadas cuadran y todo el archivo está en el camino de Main | TC014 | 4 | 2 cumple · 1 falla · 1 pendiente |
| [alpoge/04-escaneres-de-atajos.feature](alpoge/04-escaneres-de-atajos.feature) | HU-ALP-3 · Los escáneres de texto ven algunos atajos, no todos | TC015 | 6 | 3 cumple · 2 sobrevive · 1 pendiente |
| [alpoge/05-vigencia-del-kernel.feature](alpoge/05-vigencia-del-kernel.feature) | HU-ALP-4 · El kernel que aceptó la prueba trae los parches de solidez conocidos | TC016 | 3 | 2 cumple · 1 medición |
| [alpoge/06-mutantes-del-enunciado.feature](alpoge/06-mutantes-del-enunciado.feature) | HU-ALP-6 · Cada símbolo del enunciado de Alpöge hace trabajo, o se sabe cuál sobra | TC018 (y TC018-b); M3d en TC018-m3 | 6 | 5 cumple · 1 falla (corrida caída en el resumen) |
| [alpoge/07-es-la-zeta.feature](alpoge/07-es-la-zeta.feature) | HU-ALP-7 · El riemannZeta de Mathlib que usa Alpöge es la zeta clásica | TC023 | 4 | 3 cumple · 1 sobrevive |
| [alpoge/08-build-completo.feature](alpoge/08-build-completo.feature) | HU-B1 · La prueba de Alpöge compila entera en war | B1 (cortada el 28-nov), B1-b (terminó: compila entera) y B1-c (confirmación, sin resultados en el repo) | 9 | 4 cumple · 3 falla (B1 cortada) · 1 pendiente · 1 medición |
| [alpoge/09-lo-que-afirma-alpoge.feature](alpoge/09-lo-que-afirma-alpoge.feature) | HU-ALP-NOTA · Lo que afirma Alpöge en su nota se separa en medido, pendiente y no comprobable | Lectura de la nota contra TC013, TC014, TC015, TC016, TC018, TC023, B0, B1 y TC017 (pendiente de TC019 a TC022) | 25 | 6 cumple · 2 pendiente · 17 no comprobable |
| [alpoge/10-cache-de-mathlib.feature](alpoge/10-cache-de-mathlib.feature) | HU-ALP-10 · La caché oficial de Mathlib es lo que sale de compilar Mathlib desde la fuente | TC022a (y x, x-b, y); TC022a-L (Linux x86_64, en guerra) | 14 | 7 cumple · 5 falla · 2 medición |
| [alpoge/11-axiomas.feature](alpoge/11-axiomas.feature) | HU-ALP-11 · La prueba de Alpöge usa solo los tres axiomas estándar, y nada del proyecto depende de otro | TC017 (war: cuenta TC017-c; Mac mini: TC017-macmini-b) | 11 | 8 cumple · 2 falla (H6 en la Mac mini; H7, el guardián sin las opciones del lakefile) · 1 medición |
| [alpoge/12-comparator.feature](alpoge/12-comparator.feature) | HU-ALP-12 · Comparator acepta la prueba de Alpöge contra el desafío y atrapa las trampas que se nos escaparon | TC019 (hecha TC019-a en la Mac mini; la parte b, pendiente de B1) | 6 | 2 cumple · 4 pendiente |
| [alpoge/13-trampas-en-el-fondo.feature](alpoge/13-trampas-en-el-fondo.feature) | HU-ALP-13 · Una trampa compilada en el fondo del cierre de Main la ve algún guardián | TC020 (registrado, pendiente de B1) | 4 | 4 pendiente |
| [alpoge/14-kernel-independiente.feature](alpoge/14-kernel-independiente.feature) | HU-ALP-14 · Kernels que no compilaron la prueba de Alpöge la aceptan, y rechazan un export mutado | TC021 (registrado, pendiente de B1) | 5 | 5 pendiente |

En total, 232 escenarios: 140 cumple, 17 sobrevive, 26 falla (2 de ellos inválidos y 3 de una corrida cortada), 3 bloqueado, 21 pendiente, 8 medición y 17 no comprobable. Un «Esquema del escenario» cuenta como un escenario, aunque su tabla de `Ejemplos` tenga varias filas.

## Cómo leer las etiquetas

- `@HU-…` es la historia y `@REQ-RH-…` el requisito del plan. `@CA-x.y` es el criterio de aceptación, y `@TC0xx`, `@A`, `@F1`, etc. el caso de prueba que lo respalda.
- `@cumple`: lo observado coincide con lo registrado antes de correr. Incluye los mutantes que murieron (KILLED) como se predijo y los controles que respondieron.
- `@falla`: una predicción registrada que no se cumplió, un control que no respondió o una corrida que falló. Se publican igual que los aciertos.
- `@inválida`: el control falló y la parte que controlaba no vale (B; M6 de TC009-d).
- `@cortada`: va junto con `@falla` cuando la corrida se cortó por la infraestructura antes de poder decidir, no por lo que medía (B1, cortada por la memoria de WSL; la terminó B1-b).
- `@sobrevive`: un mutante que pasó a un guardián (SURVIVED). Cada escenario dice si estaba predicho y por qué pasa.
- `@equivalente`: un mutante que no cambia el significado (EQUIVALENT), o que lo cambia solo en un valor basura. Va junto con `@cumple` si estaba predicho.
- `@bloqueado`: no se puede hacer hoy, con la razón (DEF-02, DEF-12).
- `@pendiente`: falta algo para decidir; el escenario dice qué.
- `@medición`: un dato que se publica sin hipótesis.
- `@contradice`: lo que afirma un tercero (por ejemplo, la nota de Alpöge) choca con lo medido. Hoy no hay ninguno.
- `@no-comprobable`: una afirmación de un tercero que no podemos medir con lo que tenemos (matemática de fondo, opiniones, el proceso con Claude). No quiere decir que sea falsa.
- En `alpoge/09-lo-que-afirma-alpoge.feature`, `@cumple` quiere decir que la afirmación de la nota está medida y coincide con el repo, y `@pendiente` que falta B1 o un caso que depende de él.

Cada escenario apunta a su evidencia (`evidence/…`) y cada archivo nombra, en el comentario de cabecera, su registro previo con el commit que lo agregó.

## Qué son y qué no son

Estos escenarios describen comprobaciones que ya se ejecutaron y apuntan a su evidencia. No son pruebas automatizadas: no hay pasos programados detrás. Lo que sí se ejecuta en cada push está en [`verificar.py`](../verificar.py).

Ninguno dice que la hipótesis de Riemann sea verdadera. Ninguno es una reproducción independiente: las pruebas las corrieron asistentes de IA a pedido de Cristian Guerra.

## Diferencias con TRAZABILIDAD.md

- Los commits de registro previo de A, B, B2 y C salen de cada `RESULTADOS.md` y de `git log` (A `8e9e56a`; B y C `342b44d`; B2 `90ad8ca`). `TRAZABILIDAD.md` pone `8a3a1ff` en los cuatro, que es el commit de los resultados de B2.
- Para TC009, `TRAZABILIDAD.md` solo nombra el registro de d2 (`0e96c55`); el registro principal es `4a82802`.
- TC013 a TC016, TC018, TC023, F1 y F2 todavía no están en `TRAZABILIDAD.md`.
- TC017, TC019, TC020 y TC021 tienen registro previo y `.feature` antes de correr: sus escenarios van `@pendiente` hasta que corran en war sobre el build que terminó B1-b (29-nov) (el plan está en [`docs/PLAN-fase-build.md`](../docs/PLAN-fase-build.md)). Las partes de la Mac mini ya corrieron (26-nov): en TC017, H6 (`@falla`) y los controles K1 y K2 (`@cumple`; el escenario de controles se partió en dos, y K3, que es de war, quedó aparte como `@pendiente`); en TC019, las trampas S1 a S9 (`@cumple`).
