# TC001 · Resultados

Registro previo: [prereg/TC001-enunciado-lean.md](../../prereg/TC001-enunciado-lean.md), commit `936cac3`, hecho antes de escribir las pruebas y el script. Pruebas y script: commit `50834b9` ([`lean/RH/Defs/ZetaCriticalLine.lean`](../../lean/RH/Defs/ZetaCriticalLine.lean), SHA-256 `06648243…9221`; [certificado_hardyz.py](certificado_hardyz.py), SHA-256 `e9aafae5…82f2`). Guardián de axiomas: commit `3fe256d` (ver [TC011-lean](../TC011-lean/RESULTADOS.md)).

Ejecutada el 2026-11-25 entre las 07:31 y las 07:32 UTC, en un contenedor Linux x86_64 en la nube (4 vCPU compartidas), con Lean 4.36.0 (`611c117`), Mathlib `v4.36.0` (`fc4f59e`), Python 3.13.18 y python-flint 0.9.0 (FLINT 3.6.0). Corrió un asistente de IA (Claude) a pedido de Cristian Guerra. Cada corrida pasó por `tools/evidencia.py`; la evidencia está en `evidence/TC001/`. Los cuatro recibos dicen `cambios_sin_commit: false`.

| Recibo | Qué corre | Código | Duración |
|---|---|---|---|
| `TC001-lake` | `lake -d lean build RH.Defs.ZetaCriticalLine`, con el `lake` de elan | 1 | 0,01 s |
| `TC001-lake2` | lo mismo, con el `bin/` del toolchain primero en el `PATH` | 0 | 5,54 s |
| `TC001-flint` | `certificado_hardyz.py` (cierre numérico, H6) | 0 | 0,06 s |
| `TC001-axiomas` | guardián de TC011-lean sobre el archivo (H7) | 0 | 7,71 s |

## Declaraciones

- **Pruebas de humo antes de la corrida.** El archivo Lean se compiló una vez en desarrollo con `lake env lean` (compiló al primer intento) y se vieron sus nueve `#print axioms`, los mismos que en la corrida registrada. El script de FLINT se probó en valores no registrados (t = 30, 31 y el cero número 3) para conocer la API. El guardián se probó en un archivo de humo fuera del repo.
- **Cambio antes de correr.** En esa prueba de humo, la bola de Z(30) impresa con 15 cifras mostraba un radio de 4,5·10⁻¹⁷, pero el radio real era 1,8·10⁻³⁷: el texto suma el redondeo de imprimir pocas cifras. Se subió la impresión a 40 cifras. No cambia ningún cálculo; los radios de H6 se leen de `rad()`, no del texto.
- **Intento 1 fallido, por el entorno.** `TC001-lake` falló en 0,01 s, antes de compilar: el `lake` de elan busca `lean-toolchain` en la carpeta actual y el recibo corre desde la raíz del repo («no default toolchain configured»). Se publica tal cual (commit `b4c4e32`) y se repitió como `TC001-lake2`.
- **Sistema de módulos.** Los archivos no usan `module`. Lake avisa tres veces «imports … designed for use with the module system; consider adding `module`» (avisos, no errores).
- **Dónde está cada lema.** `riemannZeta_one_ne_zero` está en `Harmonic/ZetaAsymp.lean`, no en `Nonvanishing.lean` como dice `docs/INVENTARIO.md` §2.2.

## Hipótesis

| | Predicción registrada | Observado | Veredicto |
|---|---|---|---|
| H1 | `rhPlan_iff : RHPlan ↔ RiemannHypothesis` se demuestra, con axiomas estándar | Compila (`TC001-lake2`, código 0): `'RH.rhPlan_iff' depends on axioms: [propext, Classical.choice, Quot.sound]` | Se cumple |
| H2 | `rhClay_iff : RHClay ↔ RiemannHypothesis` (sin `s ≠ 1`) se demuestra | Compila; mismos tres axiomas. Usa `riemannZeta_one_ne_zero` | Se cumple |
| H3 | Sin excluir los triviales el enunciado es falso (ζ(−2) = 0) | `sin_excluir_triviales_es_falso` compila; mismos tres axiomas | Se cumple |
| H4 | (i) `RHRecta c`, c ≠ ½ ⟹ Z sin ceros; (ii) cambio de signo de Z en [a, b] ⟹ ¬`RHRecta c` | `rhRecta_sin_ceros_en_la_recta`, `rhRecta_sin_ceros_de_hardyZ` y `no_rhRecta_de_cambio_de_signo` compilan; mismos tres axiomas. Además `no_rhRecta_si_cambia_signo_14_15`, con la premisa como hipótesis | Se cumple |
| H5 | `hardyZ t = Re(ζ(½+it)·Γℝ(½+it)) / ‖Γℝ(½+it)‖` en Lean | `hardyZ_eq_re_zeta_mul_Gammaℝ` compila; mismos tres axiomas | Se cumple |
| H6 | Z(14) < 0, Z(15) > 0, producto < 0, radios < 10⁻²⁰, a 128 bits | Z(14) = −0,10562626777988261013891075576194791 (radio 2,6·10⁻³⁸); Z(15) = 0,71994239134213713351661016594703005 (radio 3,4·10⁻³⁷); producto = −0,0760448278139936165249951666744880565 ± 6,8·10⁻³⁸. Certificado a 128 bits, sin repetir a 256 (`TC001-flint.json`) | Se cumple |
| H7 | Ninguna declaración con axiomas fuera de los tres estándar ni con tipo `RiemannHypothesis`/`RHPlan`/`RHClay` | El guardián auditó 17 declaraciones (las 15 del archivo y dos auxiliares, `RH.RHPlan._proof_1` y `RH.rhPlan_iff.match_1_1`): todas dentro de {propext, Classical.choice, Quot.sound}; ninguna con tipo de la hipótesis. GA PASS; leanchecker (GB) PASS (`TC001-axiomas.json`) | Se cumple |

H7 depende de que el guardián esté despierto: lo está, porque en TC011-lean sus tres controles respondieron y mató los mutantes de axioma falso, `sorry` y `native_decide`.

## Controles

| | Qué se probó | Debía responder | Observado | Veredicto |
|---|---|---|---|---|
| K1 | `RHRecta (1/2) ↔ RiemannHypothesis` | Se demuestra | `rhRecta_medio_iff := Iff.rfl` compila | Responde |
| K2 | Certificador en (γ₁, 15) | INDETERMINADO | γ₁ = 14,1347251417346937904572519835624702707 ± 9,5·10⁻³⁸; Z(γ₁) = [± 7,1·10⁻³⁷] contiene el 0: INDETERMINADO | Responde |
| K3 | Certificador en (15, 16) | «sin cambio de signo» | Z(16) = 1,5365394228114621552…; producto > 0 | Responde |
| K4 | Fórmula de Riemann–Siegel en 14 y 15 | Bolas solapadas | Se solapan en los dos puntos | Responde |
| K5 | \|Z(t)\| contra \|ζ(½ + it)\| en 14 y 15 | Bolas solapadas | Se solapan en los dos puntos | Responde |
| K6 | Ceros cerca de a y b | γ₁ en (14, 15) y un solo cero de `zeros1` en [14, 16] | FLINT: γ₁ en (14, 15). `zeros1`: solo `14.134725142` en [14, 16] | Responde |

## Mutantes del enunciado

| Mutante | Qué cambia | Predicción | Observado | Veredicto |
|---|---|---|---|---|
| E1 | Quitar «no trivial» | KILLED (H3) | Su negación compila | KILLED, como se predijo |
| E2 | Recta en c ≠ ½ | KILLED condicional (H4 + H6) | Lean demuestra ¬`RHRecta c` dado el cambio de signo; FLINT lo certifica en [14, 15] | KILLED condicional, como se predijo |
| E3 | Quitar `s ≠ 1` (frase de Clay) | SURVIVED, equivalente | `rhClay_iff` compila | SURVIVED, como se predijo: mutante equivalente gracias al valor basura ζ(1) ≠ 0 |
| E4 | ½ → ⅓ en `RHPlan` | KILLED por el compilador | Mutante M4 de TC011-lean: código 1, dos errores «Type mismatch … s.re = 1 / 3 … expected … s.re = 1 / 2» en la prueba de `rhPlan_iff` | KILLED, como se predijo. Rechazo = cambió, no es falso |

## Frontera de confianza (lo que no revisa el núcleo de Lean)

1. **El signo de Z(14) y Z(15)** lo decide FLINT. En Lean, `no_rhRecta_si_cambia_signo_14_15` lo pide como hipótesis; no hay axioma nuevo.
2. **Que FLINT y Mathlib hablen de la misma función.** Lean demuestra H5 (Z = Re(ζ·Γℝ)/‖Γℝ‖). Que `acb.zeta`, `acb.gamma`, `log` y `exp` de FLINT calculen las mismas funciones que `riemannZeta`, `Complex.Gamma`, `Complex.log` y `Complex.exp` de Mathlib es un hecho matemático que no se demostró en Lean. K4 y K5 lo revisan con dos fórmulas, no lo prueban.
3. **Los axiomas de Mathlib.** Para declaraciones importadas, `#print axioms` lee la lista que quedó guardada en el `.olean` al compilar Mathlib (`Lean/Util/CollectAxioms.lean`); con la caché oficial, esa lista no la recalculamos nosotros (ver L2 en TC011-lean).

## Observaciones no previstas (se registran sin interpretar)

- **Todos los teoremas muestran los tres axiomas, aunque su prueba no los use.** `#print axioms` recorre también el **tipo**, y el tipo menciona `riemannZeta`, cuya definición usa elección. La parte de prueba de `RHPlan` (`RH.RHPlan._proof_1`) depende solo de `propext`. Para teoremas sobre ζ, «solo axiomas estándar» no distingue una prueba constructiva de una clásica.
- **`rhPlan_iff` es corta** porque la fórmula del plan es la de Mathlib reescrita (`∀ n, s ≠ …` en vez de `¬∃ n, s = …`). La equivalencia con contenido es H2: depende del valor basura ζ(1).
- **Valores de Z, como dato:** Z(14) ≈ −0,1056 y Z(15) ≈ 0,7199. El margen frente al radio es de unas 36 órdenes de magnitud.

## Qué dice y qué no dice

- **Dice:** en Lean y con solo los axiomas estándar, la fórmula del plan (AC-01-POS) y la frase 5 de Clay (sin `s ≠ 1`) equivalen a `RiemannHypothesis` de Mathlib. Quitar «no trivial» da un enunciado falso. Mover la recta a c ≠ ½ da un enunciado que Lean refuta si Z cambia de signo en [14, 15], y FLINT certifica ese cambio de signo con bolas de 128 bits.
- **No dice:** nada sobre la verdad de la hipótesis de Riemann. No la demuestra ni la refuta: `RiemannHypothesis` solo aparece dentro de un ↔ o como premisa. La refutación de la recta movida es condicional al cálculo de FLINT. La transcripción de Clay es nuestra lectura de la frase 5 (vía `docs/INVENTARIO.md`); falta la revisión humana punto por punto que pide el PLAN, y la forma ξ(t) (frase 3) no está cubierta. No es una reproducción independiente: la corrió un asistente de IA, y FLINT es también la herramienta de las pruebas A, B2, C y R0.
