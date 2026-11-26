# Hallazgos y errores propios

Lo que salió mal, o distinto de lo previsto, al ejecutar el plan externo el 25-nov-2026. Incluye los errores del orquestador (un asistente de IA, Claude) y de los 7 agentes de IA que trabajaron en paralelo. Se publica para que nadie tenga que adivinarlo. Cada punto dice dónde se ve.

## Del plan externo

18 defectos: 17 hallados en la revisión previa y uno, DEF-18, hallado al ejecutar TC002. Están en [plan-externo/v1.0/REVISION.md](plan-externo/v1.0/REVISION.md).

## Errores de proceso (nuestros)

| # | Qué pasó | Dónde se ve | Qué se hizo |
|---|---|---|---|
| F1 | El orquestador les dijo a los agentes que mpmath era 1.4.1. Al instalar sympy 1.14.0, pip lo había bajado a 1.3.0 | `experiments/TC006/RESULTADOS.md`, donde el agente lo declaró | Se corrige aquí. Ninguna conclusión dependía de esa versión |
| F2 | En TC009 se agregó la repetición `d2` al mismo script que ya habían usado las corridas a, b, c y d | Recibos `evidence/TC009/TC009-{a,b,c,d}.run.json`; chequeo 2 de `verificar.py` | El guardián lo detectó y dio FALLA. Desde G1 da aviso, porque git tiene la versión que corrió cada recibo (commits `9ae0321`, `1f6a284`, `c6bd29c` y `b0489f1`); sin git sigue en FALLA. Lo correcto era un script nuevo |
| F3 | El recibo de R0 dice `cambios_sin_commit: true` por la carpeta `lean/`, que se instalaba en paralelo | `evidence/R0/R0.run.json` | Declarado en `experiments/R0/RESULTADOS.md` |
| F4 | La prueba de la página de guardianes exigía «12 pendientes», y su texto decía que las pruebas no tenían resultado. Las dos cosas quedaron viejas cuando llegaron los resultados | `site/pruebas/probar.mjs`, `site/guardianes.html` | Corregido. Lo esperado ahora sale de `marcador.json`, y la prueba cuenta también los casos hechos y bloqueados |
| F5 | Dos agentes escribieron de memoria y lo corrigieron antes de commitear: un SHA-256 inventado (TC003D) y una constante de C₄ (TC003B) | `RESULTADOS.md` de TC003B y TC003D | Declarado por cada agente |
| F6 | En TC009-d, el control con un par sobre la recta (β = ½) alertó en x ≈ 100, y M6 quedó inválido | `experiments/TC009/RESULTADOS.md` | Repetido como TC009-d2, con un registro nuevo que declara lo ya visto (como B → B2) |
| F7 | TC003 cubrió solo 314 000 de los 10⁶ ceros, por tiempo de CPU. El recorte se registró antes de correr | `experiments/TC003/RESULTADOS.md` | Completado después con TC003C, con un registro nuevo |
| F8 | La Mac (16 GB) se colgó a las 12:43 del 25-nov mientras corrían TC015 y otras cuatro sesiones con subagentes. El disco estaba casi lleno y el árbol de Alpöge estaba en `/private/tmp`, que macOS borra al reiniciar | `evidence/TC015/interrumpida-mac/LEEME.md` | TC015 se corrió otra vez completa en war. Desde entonces lo pesado va a war, y un vigía de recursos avisa antes de lanzar algo en la Mac |
| F9 | Para archivar la primera corrida de F1 (la que falló con `urllib`), el orquestador movió sus archivos a otra carpeta. Su recibo seguía apuntando a `evidence/F1/F1.json`, que ya era de otra corrida | Chequeo 2 de `verificar.py` en el commit `6f712c1` | El guardián lo detectó. La primera corrida volvió a su lugar y la buena se repitió como F1-b. Un recibo no se mueve: cada corrida lleva su propio nombre |
| F10 | En TC018, después del ensayo de humo, cambié `resumen.py` con un reemplazo de texto (`", False)"` → `")"`) y no volví a ensayar. El reemplazo le quitó el `False` a la tupla del control C2e. La corrida registrada hizo bien todos los pasos de Lean y FLINT, pero el resumen se cayó (`ValueError`) y no escribió `TC018.json` | `evidence/TC018/TC018.run.json` (código 1, `resultados_faltantes`); `experiments/TC018/RESULTADOS.md` | Repetida como TC018-b con un script nuevo (`correr_b.sh`, `resumen_b.py`), sin tocar la primera. **El chequeo 2 de `verificar.py` va a fallar por `resultados_faltantes`** en ese recibo: no cambié el guardián, eso lo decide Cristian |
| F11 | TC023 corrió justo después de TC018, con la evidencia de TC018 todavía sin commitear | `evidence/TC023/TC023.run.json` (`cambios_sin_commit: true`) | Declarado en `experiments/TC023/RESULTADOS.md`. El código que corrió es el del commit `4cfe4a8`. No se repitió |
| F12 | Guardé en `experiments/TC018/entradas-alpoge/tamnd-54f24d40-files.sha256` las 5 líneas del manifiesto de tamnd, con sus rutas originales (`lean/src/Statements.lean`, …). El chequeo 1 de `verificar.py` lee todo `*.sha256` y busca esos archivos, que no están en el repo: suma 5 «falta» a las 16 que ya daba el mismo chequeo por `experiments/TC013/tamnd/` | `python3 verificar.py`, chequeo 1 | Declarado. No lo renombré porque `verificar_entradas.py`, que corrió en los recibos, lo lee con ese nombre. El chequeo 1 ya fallaba en la rama por TC013 |
| F13 | En G2, el orquestador diseñó la trampa T5 sin mirar que `evidence/TC018/TC018.out` está vacío, y fijó en el script la carpeta de su propia corrida (`PROPIO`), que con otro id dejó de servir | `evidence/G2/` (se cayó en T5) y `evidence/G2-b/` (C2 falso) | Se repitió como G2-c, que dio 7 de 7 y C2 verdadero. Las dos corridas quedan registradas en `experiments/G2/corridas-repetidas.tsv` |
| F14 | `tools/merkle.py` no lee `.gitignore`: el manifiesto incluyó las descargas de F1 y F2 (PDF ajenos, en `.gitignore`), y en una copia limpia del commit Merkle daba FALLA. No se había visto porque los ignorados de antes no existen en esta Mac | C0 de `evidence/G2/` | Las fuentes externas pasaron a `fuentes-externas/` (en `.gitignore`, fuera de los datos). Regla: lo que no se versiona no va dentro de `evidence/`, `experiments/`, `prereg/` ni `plan-externo/` |
| F15 | En TC022a, el paso de `correr.sh` que guardaba la lista de diferencias de la huella se llamaba `huella_diff`, y el comando escribía en `huella_diff.tsv`, el mismo archivo donde `sellar.py` escribe el log del paso. Los dos escribieron a la vez y el archivo quedó mezclado. No lo vi en el ensayo porque solo ensayé las herramientas sueltas, no `correr.sh` entero | `evidence/TC022a/huella_diff.tsv` (en el recibo, mezclado) | Declarado en `experiments/TC022a/RESULTADOS.md`. La lista completa, sacada después de la Mac mini, está en `experiments/TC022a/posterior/huella_diff_completo.tsv`, fuera de cualquier recibo. No se repitió la corrida: el resumen y los veredictos salen de los SHA-256 de las huellas, no de ese archivo |
| F16 | Los pasos `entorno` de TC022a y TC022a-x corrieron `lean --version` desde la raíz del repo, que no tiene `lean-toolchain`: elan falló («no default toolchain configured»). En TC022a el paso salió con 0 igual y no registró la versión de Lean; en TC022a-x salió con 1 y el recibo quedó con código 1. TC018 lo hacía bien (`cd lean-alpoge && lean --version`) y no lo copié | `evidence/TC022a/entorno.tsv`, `evidence/TC022a-x/TC022a-x.run.json` | TC022a-x se repitió como TC022a-x-b con un script nuevo. La versión de Lean de TC022a la dan su `lean-toolchain` (entrada del recibo) y la cabecera de los `.olean` |
| F17 | En TC024 (guerra, 25-nov), dos errores míos tumbaron dos partes de la corrida: `h3()` desempaquetaba dos valores y Pollard ρ devuelve tres (se cayó en M4 · ρ, la primera vez que ρ abrió algo), y el barrido U1 de `pagina.mjs` le aplicaba `BigInt` al texto entero del match. Las pruebas de humo nunca pasaron por esas dos líneas | `evidence/TC024/TC024.run.json` (código 1, `resultados_faltantes`: `h4.json`) | H1, C-VER y H2 de TC024 valen. H3 y H4 se repitieron como TC024-b con copias de una línea (`h3_b.py`, `pagina_b.mjs`), con registro previo propio. Declarado en `experiments/G2/corridas-repetidas.tsv` |
| F18 | En TC024-b, el arnés de H4 pasaba la raíz que devuelve la página por `JSON.parse`, que la redondeaba a un Number de 53 bits: los casos R de 110 a 150 bits salieron «falso» sin serlo | `evidence/TC024-b/h4.json` | H4 se repitió como TC024-c con `pagina_c.mjs` (una línea), con registro previo propio. TC024-c salió con 55 de 55 casos con predicción como se predijo |
| F19 | La MacBook se suspendió mientras Chromium grababa el video de TC024 en guerra: se cortó el ssh y WSL se reinició | `evidence/TC024/video/tc024-candados.video.json` | Los 1350 cuadros ya estaban escritos; se comprobó que el HTML grabado tiene el mismo SHA-256 que el del repo. Se perdió solo la salida de `grabar.py` (su tiempo total) |

## Predicciones que fallaron (publicadas como tales)

- **TC003D, M6:** la constante de C₄ mal escrita se predijo SURVIVED y murió (KILLED).
- **TC011-lean, guardián GB:** se predijo que leanchecker atraparía `native_decide` e `implemented_by`, y los deja pasar. El guardián de axiomas (GA) sí los atrapa.
- **TC012, M3:** con la semilla de hash fija, el orden de un `set` cambió entre Python 3.9 y 3.12/3.13. La causa no se investigó.
- **TC009-d:** la primera alerta del mutante β = 0,75 salió fuera del rango predicho; esa corrida quedó inválida (F6).
- **TC006, C1:** la envolvente apretada falló primero en x = 10, no cerca de 10⁴ como se supuso. Bastaba con que fallara.
- **TC007, M1:** H2 no falló, porque la constante no entra en el cociente.
- **TC014, H4 (prueba de Alpöge):** se predijo que habría módulos que `Main` no importa, y no hay ninguno: los 175 187 están en su cierre de imports.

- **TC022a, H3a, H3b y H5 (caché de Mathlib):** se predijo que la caché oficial y el build desde la fuente darían artefactos idénticos (0,55 para los `.olean`, 0,50 para el resto) y la misma huella del entorno (0,90). Difieren 10 `.olean.private`, 11 `.ilean` y 20 líneas de la huella. También falló «si H3 falla, H5 sigue igual» (0,6).
- **TC022a-x, X1, y TC022a-y, Y1 y Y2:** se predijo que el build no sería determinista en la Mac mini (0,6) y que algún número de hilos cambiaría el resultado (0,55) o daría el de la caché (0,45). En las 11 elaboraciones de cada módulo, con 1 a 64 hilos, sale siempre lo mismo que en B.
- **TC022a, estimación del piloto:** se estimó que compilar Mathlib en la Mac mini tardaría de 2 a 4 h y ocuparía de 9 a 11 GB. Tardó 59 min y ocupó 12,5 GB.

## Decisiones de Cristian sobre los guardianes (25-nov)

Respondió «A en las dos, dale» a las opciones que le propuso el orquestador.

- **Chequeo 2 de `verificar.py`, opción A:**
  - Lo que un `.gitignore` de los datos deja fuera de git da aviso, no FALLA. Antes eran 42 de los 46 problemas.
  - Un script que cambió después de correr da aviso si git tiene, en el commit del recibo, la versión que corrió. Esos eran los otros 4 problemas (F2).
  - El guardián se cambió después de ver su falla, así que el cambio se hizo con registro previo y trampas: [G1](experiments/G1/RESULTADOS.md), 9 de 9 casos como se predijo.
  - El costo queda a la vista: un script cambiado cuya versión está en git ya no hace fallar el chequeo 2. Sí lo atrapa el chequeo 3 (Merkle).
- **CI, opción A:** Python 3.9 corre en `ubuntu-24.04`, porque `ubuntu-latest` (Ubuntu 26.04) ya no lo trae; 3.12 y 3.13 siguen en `ubuntu-latest`. El checkout trae todo el historial (`fetch-depth: 0`) para la búsqueda en git de G1.

- **Guardián, G2 (25-nov):** Cristian aprobó con «adelante inicia con eso» que las listas de hashes de otro repo (`experiments/G2/listas-ajenas.tsv`) den aviso por los archivos que no se guardan aquí, y que una corrida fallida con su repetición declarada (`experiments/G2/corridas-repetidas.tsv`) dé aviso y no FALLA. Las 6 trampas siguen fallando donde deben ([G2](experiments/G2/RESULTADOS.md)). Con esto `verificar.py` da 6 de 6.

## Puntos ciegos de guardianes ajenos (prueba de Alpöge, 25-nov)

Estos no son errores de la prueba de Alpöge, sino de los guardianes de un espejo. Se publican porque el método es probar al que prueba.

- **`verify-source.sh` de `tamnd/riemann-lean` (`54f24d40`):** compara el original de alpo.ge contra su manifiesto, pero de su `lean/` local solo compara la lista de nombres. Con `Statements.lean` cambiado a `s.re = 1 / 3` (TC013, M1) terminó con exit 0 e imprimió «ok: lean/ is the same as the release». También dejó pasar CRLF en `Main.lean` (M6).
- **El CI de tamnd (`sha256sum -c manifests/files.sha256`):** no ve un archivo agregado (M3), ni un archivo cambiado junto con su línea del manifiesto (M2), porque el manifiesto vive en el mismo repo.
- Juntos, los dos guardianes de tamnd cubren los 6 mutantes de TC013. Nuestro guardián, que compara contra el original de alpo.ge en las dos direcciones, los mató todos. Detalle en [TC013](experiments/TC013/RESULTADOS.md).
- **Escáneres de texto (TC015):** `scan.sh` de tamnd y el nuestro dejan pasar 3 de 10 trampas en común. M8 reemplaza uno de los 5 `run_cmd` permitidos por otro que apaga `skipKernelTC`, y el conteo no cambia. M4 y M5 esconden un `axiom` detrás de un atributo o de otro comando en la misma línea. `scan.sh` tampoco ve `notation "RiemannHypothesis" => True` (M7). Los dos cuentan los comentarios. Detalle en [TC015](experiments/TC015/RESULTADOS.md).

## Enunciado y ζ de la prueba de Alpöge (TC018 y TC023, 25-nov, Mac mini)

Todo salió como se predijo: TC018 tuvo 14 de 14 filas (en TC018-b) y TC023 16 de 16. Lo que sorprendió o vale la pena saber:

- **`(χ ≠ 1 ∨ s ≠ 1)` sobra y `0 < s.re` no.** Lean demuestra que quitar la primera cláusula de `DirichletLNonvanishingRightOfHalf` da un enunciado equivalente **si y solo si** el valor basura `LFunction (1 : DirichletCharacter ℂ N) 1` no es 0 para ningún N. Está demostrado para N = 1; para N = 1 a 30, FLINT lo da distinto de 0 por el límite que define ese valor en Mathlib. **Actualización del 25-nov (noche, TC018-m3):** Lean ya lo demuestra para todo N, con la fórmula explícita del valor basura (negativo para N = 1, positivo para N ≥ 2), y demuestra `M3 ↔ original`: la cláusula sobra, demostrado y no solo en matemáticas. Ver [TC018-m3](experiments/TC018-m3/RESULTADOS.md). En cambio, poner `0 ≤ s.re` en `DirichletLZerosOnLine` da un enunciado falso: el carácter trivial módulo 2 (no primitivo) se anula en s = 0. Ver [TC018](experiments/TC018/RESULTADOS.md).
- **El valor basura de Mathlib en un polo no es el término constante de Laurent** (TC018-m3). `LFunction 1 1` sale de quitar `c/(1 − s)` (que vale `c/0 = 0`) **antes** de dividir por Γℝ(s), así que difiere del término constante en la derivada de Γℝ en 1: por eso ζ(1) de Mathlib es (γ − log 4π)/2 y no γ. TC018 había estimado que cerrar M3d en Lean pedía más de 90 minutos y no lo intentó; tomó unos 20, porque `0df444a` ya trae casi todo.
- **Mathlib `0df444a`, la de Alpöge, no trae la función Z de Hardy** (`HardyZ.lean`, `Gammaℝ_conj` y `completedRiemannZeta_conj` llegaron después). Para M1 y M5 se copiaron de Mathlib v4.36.0 y compilaron sin cambios.
- **La guarda `#guard_independent` no sirve tal cual sin importar `Main`:** resuelve los nombres que recibe, y `rhOfAll` y los demás no existen. Se agregó `#guard_alpoge` (por último componente del nombre y por módulo de origen), con señuelos que tienen que no compilar.
- **`#guard_msgs` no captura el error de una guarda que usa `throwError`** en Lean 4.33.1: el archivo falla igual. Los señuelos van en archivos aparte.
- **Un comparador contra la tabla de Odlyzko no ve errores menores que su resolución:** un cero corrido 10⁻¹⁰ sobrevive (MZ5 de TC023, predicho).
- **El `riemannZeta` de `0df444a` es la única función derivable en ℂ ∖ {1} que coincide con Σ n^(−s) en Re s > 1:** está demostrado en Lean (L5), y sin la hipótesis de derivabilidad la unicidad es falsa (MZ2). Ver [TC023](experiments/TC023/RESULTADOS.md).

## Caché de Mathlib (TC022a, 25-nov, Mac mini)

- **La caché oficial de Mathlib `0df444a` no es byte a byte lo que compila la Mac mini.** Los 8 691 `.olean` públicos, los 8 690 `.olean.server`, los `.c` y los `.ir` son idénticos; `#print axioms` de los enunciados de Alpöge y de 8 teoremas da lo mismo. Pero 10 `.olean.private` y 11 `.ilean` difieren. En 4 módulos (`BifunctorHomotopy`, `MvPolynomial/Rename`, `PartrecCode`, `MonomialOrder`) las pruebas de 4 declaraciones usan otros lemas auxiliares privados (`_simp_1_N`, `_abel_1_N`) y la Mac mini genera 6 constantes más; ningún tipo público cambia. En los otros 6 la huella no ve la diferencia y no medí qué cambia. Ver [TC022a](experiments/TC022a/RESULTADOS.md).
- **En la Mac mini es determinista:** 11 elaboraciones de cada módulo, con los hilos por defecto y con 1, 2, 4, 16 y 64, dan siempre lo mismo, y nunca lo de la caché. Lo que queda por probar es el lado del CI (Linux x86_64).
- **Lo que eso pide para TC017 (mi lectura):** lo que dicen los `.olean.private` de la caché (las pruebas) no se puede verificar comparando hashes con un build propio, porque no coinciden aunque nada esté mal. Hay que pasar el kernel (`leanchecker --fresh`) sobre lo que se use, o compilar desde la fuente.
- **Los `.hash` que guarda Lake de esos artefactos también difieren** (10 `.olean.private.hash` y 11 `.ilean.hash`): no sirven para decir «es lo mismo que la caché» en esos módulos.
- **Compilar Mathlib entero desde la fuente en la Mac mini tarda una hora** (58,7 min, 8 691 módulos, sin swap): es viable como paso de rutina para TC017 y TC022b.

## Estación 6 del sitio: el candado de la página (TC024, 25-nov)

`site/candados.html` no se editó (otro agente la está arreglando). Con lo que la interfaz deja hacer, no falla: los 441 pares de los `<select>`, mensajes vacíos, largos, con eñes o con HTML, y el espía con sus dos candados. Con entradas que la interfaz **no** permite, sus funciones fallan. Hoy son fallos latentes; si la página cambia los `<select>` por campos de texto o crece el espía, se vuelven visibles. Detalle en [TC024](experiments/TC024/RESULTADOS.md), H4.

- **Se cae:** `armar` con p = 0 o con «» (lo que deja un `<select>` con un valor ajeno): `RangeError: Division by zero` al cerrar. Con «abc», «7.5» o «1e2»: `SyntaxError` de `BigInt`. `raiz` con n de 2048 bits: `Number(n)` es `Infinity`.
- **Se cuelga:** `armar` con p = 1 (φ = 0 y el bucle que busca e no termina). `raiz` con n de 160 a 1024 bits (parte de `Math.sqrt(Number(n))` y corrige de a 1; a 150 bits ya tarda 0,65 s). El espía con un semiprimo de 256 bits.
- **Da un resultado falso sin aviso:** `armar` con p y q que no son primos (15 y 21 → «Hġ[A»), con n < 26 (2 y 3 → «BC@A») o con p negativo (−7 → «AAAA»). `esPrimo` dice «primo» de 318665857834031151167461 y 3317044064679887385961981 (las 12 bases fijas de 2 a 37 son el mutante MB de TC010). El espía dice «¡Abierto!» con n primo («los primos eran 1 y 101»), con 0, con 1 y con −15.
- **Sin ser un error de código:** en 2 314 de las 10 920 letras cerradas en el barrido (21 %), mᵉ < n, así que el número «cerrado» se abre con una raíz entera, sin la llave; pasa con alguna letra distinta de la A en 404 de los 420 pares. La página dice «Sin la llave secreta, son solo números raros» y avisa solo de la A.
- **Guardián G1 de TC009:** deja pasar M4 (un primo de 20 bits escondido en un candado de 2048 bits), que la tentativa abre en 0,19 s y ρ en 3,3 ms. G1 solo mira \|p − q\|; haría falta un control de tamaño de cada primo.

**Después (25-nov, rama `sitio-mejoras`, TC024-d):** la página se corrigió y H4 se repitió contra ella con una copia nueva del arnés ([TC024, nota del final](experiments/TC024/RESULTADOS.md)). Los fallos latentes de arriba desaparecen: las funciones rechazan con un mensaje claro, `esPrimo` usa 13 bases y no acepta números desde A014233(13) («Este número es muy grande para esta página»), `raiz` es exacta, y el espía no dice «¡Abierto!» con n primo, 0, 1 ni negativos. 69 de 69 casos como se predijo; la interfaz da lo mismo que antes en los 441 pares. La página ahora explica a los niños por qué algunas letras se abren sin la llave (mᵉ < n) y que por eso los candados de verdad le agregan relleno al mensaje. Lo de G1 (M4) no cambia: es de TC009, no de la página.

## Guardián de candados G3 (TC025, 25-nov, guerra)

178 de 178 celdas como se predijo, en una sola corrida: ninguna predicción falló y no hubo errores de proceso. Lo que vale la pena saber, porque son puntos ciegos (predichos) del guardián nuevo. Detalle en [TC025](experiments/TC025/RESULTADOS.md).

- **G3 atrapa lo que G1 dejaba pasar.** M3 (p − 1 liso) y M4 (un primo de 20 bits), los dos candados de TC024 que pasaban a G1, los rechazan el control de tamaño de FIPS 186-5 (G3a: √2·2^1023 ≤ p, q ≤ 2^1024 − 1) y el de lisura (G3b). Con eso queda cubierto lo que pedía el último punto de la estación 6.
- **G3b va más allá de FIPS** (A.1.3 no pide nada sobre p − 1) y tiene el punto ciego de su cota: un p − 1 «casi liso», con un solo factor de 21 bits por encima de B = 2²⁰ (T1), pasa a G3, y Pollard con B = 2²¹ lo abre en 4,8 s.
- **G3 no mira el rango de e.** Una clave con e = 3 y mcd(p − 1, 3) = mcd(q − 1, 3) = 1 (T3c) pasa a G3, aunque FIPS 186-5 pide 2¹⁶ < e < 2²⁵⁶ (A.1.1 1(b)). G3 tampoco mira d > 2^(nlen/2) ni que p y q sean primos.
- **Una cota en coma flotante da falsas alarmas en la frontera.** El mutante MG-float (`math.sqrt(2) * 2.0**1023`, que redondea hacia arriba) rechazó T2c, el menor primo por encima de √2·2^1023. En 5000 claves al azar no se nota: la franja es ≈ 2⁻⁵² del rango. Es el mismo tipo de error que F18.
- **Costo:** G3 entero cuesta 2,6 ms por clave; preguntarle lo mismo a Pollard, 1,06 s. Falsas alarmas de G3b: 0 de 5000 claves (IC 95 % [0; 0,074 %]).

## Sin confirmar

- Las fórmulas de C₁ a C₄ y θ de Riemann–Siegel, y la cota de Gabcke (TC003B y TC003D), son de memoria. El piloto y las comparaciones las ponen a prueba, pero no las confirman en la fuente.
- Schoenfeld 1976 (Teorema 10 y corolario 1) y Bach 1990 (Teorema 2 y su consecuencia) ya están confirmados en la fuente, leídos en la imagen de las páginas porque el OCR pierde los exponentes ([F2](experiments/F2/RESULTADOS.md)). Sigue sin confirmar que la condición de FIPS 186-5 venga de FIPS 186-4 §B.3.3, y Pollard 1974 y Cramér. Lo demás que salió de memoria ya está confirmado en la fuente: la tabla de π(10^k), π(2³²), A014233, FIPS 186-5 A.1.3 y el rango 2657 ≤ x ≤ 1,101·10²⁶. Ver [F1](experiments/F1/RESULTADOS.md).
- La versión de mpmath con la que corrió TC004 (revisado el 2026-11-25). `experiments/TC004/RESULTADOS.md` dice «mpmath 1.4.1 para G2», la versión que el orquestador había dado (F1). Los recibos `evidence/TC004/*.run.json` solo guardan la versión de Python (3.13.18), la plataforma y la máquina, y ninguna salida de `evidence/TC004/` nombra la versión de mpmath. TC006 y TC009 corrieron poco antes con el mismo intérprete (`/home/user/venv-rh/bin/python`; según sus recibos, desde las 07:13 y las 07:21 UTC, y TC004 a las 07:34) y declaran 1.3.0 en su registro previo y sus resultados: es lo probable, pero no quedó registrado para TC004. G2 solo usa `mpmath.siegeltheta` a 40 cifras.
- Si Wikipedia da 7005.06266 para el cero 6709 (FLINT y Odlyzko dan 7005.06287).
- La causa del SIGSEGV de `leanchecker RH` (TC011-lean, L1). `leanchecker --fresh RH` sí pasó.
- Que `acb.zeta` de FLINT y `riemannZeta` de Mathlib sean la misma función. TC023 demuestra en Lean que hay una sola con esas propiedades, y FLINT coincide en los puntos comparados.
- Que el teorema de Littlewood «no está formalizado» (DEF-12, TC-008). Solo se comprobó que no está en Mathlib v4.36.0: `grep -ril littlewood` sobre `Mathlib/` no devuelve ningún archivo. Fuera de Mathlib no se buscó.
