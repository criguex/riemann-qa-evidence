# Hallazgos y qué significan

Documento vivo: cada vez que una prueba entrega algo nuevo, se agrega aquí qué encontramos, qué implica y qué **no** implica, en lenguaje claro y con la ruta de la evidencia.
Las cifras salen de los `RESULTADOS.md` y de `FINDINGS.md`. Lo escribe una IA (Claude Code, Opus 5.5) a pedido de Cristian Guerra: **no es una revisión independiente**.

Última actualización: 2026-11-27.

## Dónde vamos con la prueba de Alpöge

| Pregunta | Estado | Evidencia |
|---|---|---|
| ¿El enunciado es la hipótesis de Riemann de verdad? | **Sí, comprobado** | TC018 y TC023 |
| ¿Compila entera? | **En curso**: 80 % de 175 187 módulos, sin un solo error | B1 (`prereg/B1-build-completo-alpoge-war.md`) |
| ¿Usa «créeme» escondidos? | **Pendiente**: TC017, sobre el build de B1 | `prereg/TC017-alpoge-axiomas.md` |
| ¿Otro kernel la acepta? | **Pendiente**: TC021 | `prereg/TC021-alpoge-kernel-independiente.md` |
| ¿Demuestra exactamente el enunciado? | **Pendiente**: TC019-b, con Comparator ya probado en 9 de 9 trampas | `prereg/TC019-alpoge-comparator.md` y `experiments/TC019/RESULTADOS.md` |
| ¿Una trampa en el fondo se vería? | **Pendiente**: TC020 | `prereg/TC020-alpoge-trampas-en-el-fondo.md` |

Hasta ahora **nada contradice** la nota del autor. Compilar no es demostrar: lo que decide son TC017, TC019, TC020 y TC021.

---

## 1. `#print axioms` no revisa las pruebas: lee una lista guardada (25 y 26-nov)

- **Qué encontramos:** el comando con el que todos comprueban que una prueba no tiene «créeme» (axiomas extra) no recorre la prueba. Lee la lista que Lean guardó al compilar. Hay 417 listas incompletas solo en Lean y 1 594 en Mathlib; a todas les faltan solo axiomas permitidos.
- **Qué implica:** decir «`#print axioms` da los 3 axiomas estándar» no basta para afirmar «sin suposiciones», como hace la nota (A7). Por eso TC017 recalcula todo desde las pruebas con una herramienta propia, `axiomas-entorno`.
- **Qué NO implica:** que haya algo malo. Las listas incompletas solo omiten axiomas legítimos. Cambia el **método**, no el veredicto.
- **Evidencia:** `prereg/TC017-alpoge-axiomas.md` (ya visto antes de registrar) y `experiments/TC017/RESULTADOS.md` (TC017-macmini-b).

## 2. Comparator atrapa las 9 trampas, incluidas dos que se nos habían escapado (26-nov)

- **Qué encontramos:** contra 9 soluciones tramposas (axioma falso, `sorry`, `native_decide`, enunciado debilitado con el mismo nombre, `notation "RiemannHypothesis" => True` y otras), Comparator rechazó las 9 y aceptó la solución buena.
- **Qué implica:** cuando B1 termine, pasar `Main` de Alpöge por Comparator (TC019-b) es una prueba fuerte. Si la acepta, lo demostrado es exactamente `Statements.lean`, sin las trampas conocidas.
- **El matiz:** uno de los kernels que usa, nanoda, **se cae** (`panicked … assertion failed`) en vez de rechazar con un mensaje. Comparator cuenta la caída como rechazo, pero una caída no es un veredicto limpio.
- **Evidencia:** `experiments/TC019/RESULTADOS.md` (TC019-a) y el video `evidence/TC019-a/video/`.

## 3. `native_decide` cambió de nombre en Lean 4.33.1 (26-nov)

- **Qué encontramos:** el atajo que confía en el compilador ya no aparece como `Lean.ofReduceBool`, sino como un axioma nuevo por cada uso: `<teorema>._native.native_decide.ax_1_1`.
- **Qué implica:** un guardián que busque el nombre clásico no lo vería. TC017 tiene que buscar ese patrón, y la búsqueda de texto de TC015 (que buscaba la palabra `native_decide` y dio 0) sigue valiendo para el texto.
- **Evidencia:** FINDINGS (TC019-a) y `experiments/TC019/RESULTADOS.md`.

## 4. La caché de Mathlib es igual en lo público, pero no byte a byte (25 y 26-nov)

- **Qué encontramos:**
  - Los 8 691 `.olean` públicos son idénticos a un build propio.
  - Los axiomas coinciden en todas las constantes públicas.
  - Difieren 10 `.olean.private` y 11 `.ilean`. Son lemas auxiliares privados que cada build numera distinto, y por eso uno solo (`…sPolynomial_decomposition._simp_1_2`) tiene otra lista de axiomas.
- **Qué implica:** confiar en la caché no cambia ningún teorema público. Pero el build **no es reproducible byte a byte**, así que la caché no se puede verificar comparando hashes: hay que recalcular. Cristian decidió seguir con la caché para TC017, y está documentado.
- **Evidencia:** `experiments/TC022a/RESULTADOS.md`, `experiments/TC017/RESULTADOS.md` y FINDINGS («Decisiones de Cristian»).

## 5. Una cláusula del GRH de Alpöge sobra: demostrado en Lean (25-nov)

- **Qué encontramos:** quitar `(χ ≠ 1 ∨ s ≠ 1)` de `DirichletLNonvanishingRightOfHalf` da un enunciado **equivalente**. Lean demuestra que el «valor basura» `LFunction 1 1` de Mathlib nunca es 0 (para N = 2 vale 0,204695).
- **Qué implica:** no es un error de Alpöge, solo una precaución de más. Responde en parte la pregunta 3 que le haríamos al autor.
- **Evidencia:** `experiments/TC018-m3/RESULTADOS.md`.

## 6. Compilar sin errores todavía no es demostrar (B0 y B1)

- **Qué encontramos:** 2 014 módulos en el piloto y más del 80 % del build completo, sin una sola línea de error.
- **Qué implica:** todo es consistente con la nota hasta ahora.
- **Qué NO implica:** que la prueba esté bien. En este mismo repo, `sorry` y teoremas de tipo `False` compilaron con exit 0 (FINDINGS). Lo que decide son TC017, TC019, TC020 y TC021.

---

## Aparte de Alpöge: los candados RSA (estación 6)

### 7. RSA bien hecho no se rompe; los candados mal hechos sí (TC024, 25-nov)
- Multiplicar dos primos de 1024 bits tarda un microsegundo. Des-multiplicar crece de forma explosiva: extrapolado a 2048 bits, más que la edad del universo con nuestros métodos en un núcleo.
- Cuatro candados mal hechos (p = q, p y q cercanos, p − 1 liso y un primo chico) se abren en milisegundos o segundos aunque sean de 2048 bits.
- **Qué implica:** el peligro práctico de RSA no es la matemática, sino generar o usar mal las llaves.
- **Evidencia:** `experiments/TC024/RESULTADOS.md` y el video `evidence/TC024/video/tc024-candados.mp4`.

### 8. El guardián viejo dejaba pasar dos candados débiles; el nuevo los atrapa (TC025, 25-nov)
- G1 (la distancia entre p y q, de FIPS) dejaba pasar «p − 1 liso» y «un primo chico». G3 los rechaza, revisa una clave en 2,6 ms y no dio falsas alarmas en 5 000 claves buenas.
- **Lo que G3 todavía deja pasar, como se predijo:** un p − 1 «casi liso» y una llave pública demasiado chica (e = 3).
- **Evidencia:** `experiments/TC025/RESULTADOS.md`.
