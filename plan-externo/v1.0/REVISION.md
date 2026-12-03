# Revisión del plan externo v1.0, antes de ejecutarlo

Fecha: 2026-11-25. Revisó: un asistente de IA (Claude) a pedido de Cristian Guerra. Plan revisado: [riemann_hypothesis_test_suite.md](riemann_hypothesis_test_suite.md), SHA-256 `77622e2c…395c`.

Es el paso 2 del método («analizar antes de probar»): un plan con datos o criterios equivocados produce pruebas que miden otra cosa y salen en verde igual. Cada defecto tiene evidencia: una corrida registrada (prueba R0) o una fuente citada. Lo que no se pudo confirmar dice **sin confirmar**. El plan original no se edita.

## Lo esencial

- **El plan no puede «verificar» la hipótesis de Riemann, y tres de sus criterios lo suponen.** Sigue abierta. Lo que sí se puede hacer: probar que su enunciado en Lean es el de Mathlib, demostrar consecuencias ya conocidas, certificar ceros hasta una altura (evidencia, no prueba) y comprobar que los guardianes detectan errores sembrados.
- **17 defectos:** 2 críticos, 6 altos, 5 medios y 4 bajos. Tres cifras están mal y la prueba R0 lo mide: la separación del par de Lehmer (209 veces mayor que la del plan), el intervalo del millón de ceros (deja fuera el último) y la «parte real ± 2⁻ᴾ».
  - **Corrección (25-nov, después de ejecutar):** en total son **18 defectos**. Esta revisión halló los 17 de arriba, y DEF-18 se halló al ejecutar TC002 (ver «Un defecto nuevo, hallado al ejecutar»).
- **De 12 casos de prueba:** 2 se pueden ejecutar tal cual, 7 con corrección, 1 queda reformulado (el criptográfico) y 2 tienen una parte bloqueada (la formal de TC-006 y todo TC-008).

## Defectos

| ID | Dónde | Qué dice el plan | Qué es correcto | Evidencia | Severidad | Corrección propuesta |
|---|---|---|---|---|---|---|
| DEF-01 | US-01, AC-01-POS | Que «el teorema `RiemannHypothesis`» compile sin `sorry` | En Mathlib es una **definición** (`def RiemannHypothesis : Prop`), un enunciado. Un teorema con ese tipo sería una demostración de la hipótesis: abierta, Premio del Milenio. Tal como está, el criterio es trivial (definir compila) o imposible (demostrarlo) | Mathlib v4.36.0, `NumberTheory/LSeries/RiemannZeta.lean`, SHA-256 `b20642cb…030fef` (igual al del inventario del 28-oct); su docstring dice que construir un término de ese tipo «vale un millón de dólares» | Crítico | Probar en Lean que la formulación del plan **equivale** (↔) a la de Mathlib, solo con los axiomas estándar, y auditar que la hipótesis nunca aparezca como axioma ni como teorema, solo como hipótesis de teoremas condicionales |
| DEF-02 | US-03, AC-03-POS; TC-006, TC-007 | Que el sistema **demuestre formalmente** RH ⇒ cota de von Koch, Mertens y Robin | Son teoremas profundos que no están en Mathlib; formalizar cada uno es un proyecto de investigación de meses. Además, Robin para todo n > 5040 **equivale** a RH (Robin, 1984) | [MathWorld, Robin's Theorem](https://mathworld.wolfram.com/RobinsTheorem.html); inventario §2.2 (lo que falta en Mathlib) | Crítico | Enunciar las implicaciones como `Prop` (definiciones), sin prueba, y marcarlas **BLOQUEADO (fuera de alcance)**. Comprobar numéricamente cada consecuencia en un rango finito |
| DEF-03 | US-02, AC-02-POS; TC-003 | «Re(ρₙ) ∈ [0.5 − 2⁻ᴾ, 0.5 + 2⁻ᴾ]», «Re(ρₙ) = 0.5 ± 2⁻¹²⁸» | Los ceros se ubican por cambios de signo de la función real Z(t) sobre la recta, así que la parte real es ½ **exacta**; la incertidumbre está solo en la parte imaginaria. Que no haya ceros fuera de la recta en ese tramo lo garantiza el conteo (método de Turing), no un intervalo en la parte real | R0/H4: 1000 de 1000 bolas de FLINT con parte real ½ exacta, radio 0 | Alto | Criterio sobre el radio de la parte imaginaria + N(T) exacto (completitud) |
| DEF-04 | US-01, AC-01-NEG | Que el verificador «demuestre la negación» de la versión con la recta movida a ½ + ε | Para negarla hay que exhibir un cero no trivial, y Mathlib no tiene el teorema de Hardy (existencia de ceros en la recta) | Inventario §6, fase 1: «no decidible hoy» | Alto | En Lean: probar que esa versión implica que ζ no tiene ceros en la recta crítica; cerrar con un cero certificado por FLINT, declarando la frontera de confianza (el dato numérico no lo revisa el núcleo de Lean) |
| DEF-05 | TC-004 | Par de Lehmer con «spacing Δt ≈ 0.00018» | La separación es **0,03769849772614…** | R0/H1 (FLINT, ± 6,8·10⁻²⁸), confirmado por la tabla de Odlyzko (C4) | Alto | Usar 0,0377; diseñar la prueba de que una malla gruesa se lo salta (ver TC-004 abajo) |
| DEF-06 | US-04, AC-04, TC-009, escenario 2 | «Inyectar» un cero fuera de la recta (Θ = 0,75) en la generación de primos RSA | La distribución de los primos es la que es: no hay nada que inyectar en los primos reales; solo se puede perturbar un **modelo**. La seguridad de RSA no depende de RH | — (razonamiento) | Alto | Reformular: medir la densidad real de primos de 1024 y 2048 bits contra el teorema de los números primos; probar el monitor con generadores sesgados (mutantes); simulación contrafactual con la fórmula explícita, rotulada como modelo |
| DEF-07 | AC-04-POS | Monitor con la envolvente ±(1/8π)√x ln x | Es una cota del conteo global π(x) − li(x). En x = 2¹⁰²⁴ vale ≈ 3,8·10¹⁵⁵: ninguna muestra de 100 000 candidatos puede compararse con eso | Cálculo con FLINT: (1/8π)√x ln x en 2¹⁰²⁴ = [3,7865·10¹⁵⁵ ± 4,7·10¹⁵⁰] | Alto | Intervalo de confianza binomial de la densidad local, 2/ln x para impares |
| DEF-08 | Arquitectura (1.2), Agent-A / Agent-B | Rust + Arb y C++ + FLINT como agentes «independientes» | Arb está fusionado dentro de FLINT desde la versión 3: un error compartido pasaría en los dos | Inventario §3.1 y §4; la prueba C ya anota que FLINT es herramienta y guardián a la vez | Alto | Diversidad real: una implementación propia (Riemann–Siegel en Rust, sin FLINT) o mpmath, más tablas externas (Odlyzko) |
| DEF-09 | TC-003 | Primer millón de ceros «0 < t ≤ 600,269.677» | γ₁₀₀₀₀₀₀ = 600 269,67701244…: ese intervalo tiene 999 999 ceros | R0/H2 (N exacto) | Medio | t ≤ 600 269,678, o definir por índice (n ≤ 10⁶) |
| DEF-10 | AC-04-POS, escenario 2 | Cota de Cramér–Granville p₍ₙ₊₁₎ − pₙ = O(ln² pₙ) como garantía de RH | Es la **conjetura** de Cramér, sin demostrar ni siquiera con RH; con RH, Cramér probó O(√p ln p) | [Cramér's conjecture](https://en.wikipedia.org/wiki/Cram%C3%A9r%27s_conjecture); [arXiv:2510.17065](https://arxiv.org/pdf/2510.17065) | Medio | Usar O(√p log p) bajo RH; la de (log p)² solo como heurística, rotulada así |
| DEF-11 | TC-007 | «Pasa estrictamente para todo n > 5040» y «equality/violation boundary» en 5040 | Para todo n es equivalente a RH, así que ninguna prueba finita lo establece; y en 5040 no hay igualdad: σ(5040) supera la cota por 106,94 | R0/H3; MathWorld | Medio | «Falla en 5040 por 106,94; se cumple en (5040, N] para el N probado» |
| DEF-12 | TC-008, AC-03-NEG | «Prueba rechazada» como evidencia de que O(x^0.49) es falsa | Que una demostración no compile no prueba que el enunciado sea falso. Refutarlo exige el teorema de Littlewood (Ω±), que no está formalizado, y numéricamente no se alcanza en rangos factibles | Principio ya mostrado en scientific-qa-evidence: «rechazo = cambió, no es falso» | Medio | Marcar BLOQUEADO; publicar solo la tabla de \|π(x) − li(x)\|/x^0.49 como dato |
| DEF-13 | 1.2, AC-05-POS | `-march=native` y «binary digest» idéntico en x86_64, ARM64 y macOS | Binarios de arquitecturas distintas nunca son idénticos, y `-march=native` los vuelve propios de cada máquina | — (razonamiento) | Medio | Comparar hashes del código fuente y de las **salidas canónicas** (huella tipo `verificar.py`), no de los binarios |
| DEF-14 | TC-010 | «Coincide con BPSW/AKS al 100 %»; «inyectar una violación de GRH» | AKS no es práctico en tamaños criptográficos; GRH no se puede «violar» en los enteros: solo se puede mutar el conjunto de testigos. La cota de Bach es «≤ 2 ln² n» | [Bach, Math. Comp. 55 (1990)](https://www.ams.org/journals/mcom/1990-55-191/S0025-5718-1990-1023756-8) | Bajo | Barrido exhaustivo del menor testigo en un rango; mutante «solo base 2» que deja pasar 2047 |
| DEF-15 | TC-011 | Cambiar 1 byte de un `.olean` y que nanoda falle | nanoda revisa una exportación (lean4export), no los bytes del `.olean`. El cambio de bytes lo atrapa el manifiesto SHA-256; el axioma falso, `#print axioms` o Comparator | scientific-qa-evidence (Comparator + nanoda) | Bajo | Dos mutantes, cada uno con su guardián correcto |
| DEF-16 | AC-03, ítem 1 | «O(√x ln x) para x ≥ 2.01» | Mezcla notación O con un umbral. La versión explícita es la de Schoenfeld (1976, corolario 1): < √x ln x/(8π) para x ≥ 2657 bajo RH, que TC-006 sí usa bien | [arXiv:2109.02249](https://arxiv.org/pdf/2109.02249); Fungrim | Bajo | Usar la forma de Schoenfeld |
| DEF-17 | Script generador | Imprime «16249 bytes» | El archivo pesa 16 273 bytes: cuenta caracteres, no bytes | R0, observación | Bajo | Informar `len(texto.encode())` |

**Sin medir (no es defecto todavía):** «primer millón de ceros, cada noche, ~45 min» y «10⁹ ceros cada semana». Con las cifras de Platt y Trudgian del inventario (§3.1: ~7,5 millones de horas-núcleo para 1,2·10¹³ ceros), 10⁹ ceros serían del orden de cientos de horas-núcleo: no cabe en una semana de una sola máquina. Se mide antes de afirmarlo.

## Estado de cada caso de prueba

| TC | Estado | Qué se haría | Ya cubierto en este repo |
|---|---|---|---|
| TC-001 | Con corrección (DEF-01) | Equivalencia con `RiemannHypothesis` de Mathlib + auditoría de axiomas + mutantes del guardián (axioma falso, `sorry`, `native_decide`, ½ → ⅓, cambio solo de comentario) | No (la fase 1 del plan propio la tenía pendiente) |
| TC-002 | Tal cual | Ceros triviales, ζ(0) = −½, residuo 1 en s = 1, sin ceros en Re s ≥ 1 (Mathlib); el borde σ = 0 hay que demostrarlo con la ecuación funcional | No |
| TC-003 | Con corrección (DEF-03, DEF-08, DEF-09) | Un millón de ceros contra `zeros6` de Odlyzko (2 001 052 ceros), más un motor independiente | En parte: la prueba A cubrió 100 000 ceros |
| TC-004 | Con corrección (DEF-05) | Aislar el par 6709–6710 y mutar el paso de la malla para ver cuándo se lo salta y si el conteo N(T) lo detecta | No |
| TC-005 | Tal cual | Validador de certificados; mutante con el cero falso 0,500001 + 14,134725i (formato, conteo, simetría) | Parecido: control C1 de la prueba A |
| TC-006 | Parte numérica tal cual; parte formal bloqueada (DEF-02) | π(x) exacto hasta 10¹² con dos algoritmos, contra li(x) y la cota de Schoenfeld | No |
| TC-007 | Con corrección (DEF-02, DEF-11) | Robin hasta 10⁸ (o más) con bolas; σ(5040) = 19 344 demostrado en Lean | En parte: R0/H3 hasta 100 000 (sin registrar como hipótesis) |
| TC-008 | Bloqueado (DEF-12) | Solo la tabla de cocientes, como dato | No |
| TC-009 | Reformulado (DEF-06, DEF-07, DEF-10) | Densidad real 1024/2048 bits + monitor mutado + simulación contrafactual rotulada | No |
| TC-010 | Con corrección (DEF-14) | Menor testigo de Miller–Rabin ≤ 2 ln² n en un rango; pseudoprimos fuertes conocidos; mutante «solo base 2» | No |
| TC-011 | Con corrección (DEF-15) | Manifiesto + raíz de Merkle con un bit volteado; mutantes de Lean | En parte: el guardián de recibos de `tools/evidencia.py` |
| TC-012 | Con corrección (DEF-13) | Misma huella en Linux x86_64 (aquí), GitHub Actions (Ubuntu y macOS) y la Mac mini si se conecta | No |

## Lo que este proyecto nunca va a afirmar

Que la hipótesis de Riemann sea verdadera, ni que esté «verificada». Certificar ceros hasta una altura es evidencia, no demostración: el récord riguroso (Platt y Trudgian, 2021) llega a 3·10¹² de altura y la hipótesis sigue abierta.

## Después de ejecutar (25-nov-2026)

Agregado después de correr los casos, con las correcciones de arriba. Lo escrito antes de esta sección no se cambió, salvo la corrección marcada en «Lo esencial», que suma DEF-18 a la cuenta.

**Un defecto nuevo, hallado al ejecutar:**

| ID | Dónde | Qué dice el plan | Qué es correcto | Evidencia | Severidad |
|---|---|---|---|---|---|
| DEF-18 | TC-002 | «ζ(−2n) = 0 proven» | Con n = 0 es falso: ζ(0) = −½. Los ceros triviales son −2(n+1) | TC002, mutante que lo refuta en Lean | Bajo |

**Defectos que la ejecución confirmó con datos:** DEF-03 (parte real ½ exacta en el millón de ceros: TC003 y TC003C), DEF-05 (el par de Lehmer se pierde con mallas gruesas: TC004), DEF-08 (el motor propio sin FLINT coincide con FLINT y con Odlyzko: TC003B y TC003D), DEF-09 (N(600 269,677) = 999 999: TC003 y TC003C), DEF-11 (Robin solo en un rango finito: TC007) y DEF-15 (cada mutante con su guardián: TC011).

**Estado final de cada caso:**

| TC | Ejecución | Resultado |
|---|---|---|
| TC-001 | TC001 | Hecho |
| TC-002 | TC002 | Hecho; halló DEF-18 |
| TC-003 | TC003, TC003C (FLINT) y TC003B, TC003D (motor propio) | Hecho: el millón de ceros con dos motores independientes |
| TC-004 | TC004 | Hecho |
| TC-005 | TC005 | Hecho |
| TC-006 | TC006 | Parte numérica hecha; parte formal bloqueada (DEF-02) |
| TC-007 | TC007 (hasta 10⁹) y la parte formal de σ(5040) en TC002 | Hecho, en rango finito |
| TC-008 | TC008 | Bloqueado; solo tabla de datos (DEF-12) |
| TC-009 | TC009, con la repetición d2 | Hecho, reformulado (DEF-06, DEF-07, DEF-10) |
| TC-010 | TC010 | Hecho |
| TC-011 | TC011-lean y TC011-datos | Hecho |
| TC-012 | TC012 | Hecho en Linux; faltan macOS, Windows y ARM64 |

Los resultados de cada uno están en `experiments/<ID>/RESULTADOS.md`, y la matriz completa en [TRAZABILIDAD.md](../../TRAZABILIDAD.md).
