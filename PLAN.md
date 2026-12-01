English: [PLAN.en.md](PLAN.en.md)

# Plan

Cada fase se registra antes de correr (`prereg/`), deja su evidencia con comandos, versiones, hashes y códigos de salida (`evidence/`), y publica lo que falla tal cual.

## Fase 0 · Inventario (antes de escribir código)

- Texto oficial del problema en el Instituto Clay (descripción oficial de la hipótesis) y su versión fijada con hash.
- Definición de la hipótesis en Mathlib (`RiemannHypothesis`) y en otros repos de enunciados formales; versión y commit de cada una.
- Verificaciones numéricas publicadas de los ceros (altura alcanzada, método, código disponible o no) y tablas públicas de ceros. Cada cifra se cita con su fuente; nada se da por cierto de memoria.
- Herramientas candidatas: mpmath, FLINT/Arb (intervalos), PARI/GP, Lean 4 + Mathlib.
- Salida: `docs/INVENTARIO.md` con qué es auditable de verdad y qué no.

## Fase 1 · Puente del enunciado (como K1 en scientific-qa-evidence)

- Transcribir a Lean, cláusula por cláusula, el texto de Clay (`bridges/ClayLiteral.lean`).
- Probar en Lean que equivale a `RiemannHypothesis` de Mathlib, usando solo los axiomas estándar.
- Controles: un enunciado mutado (cambiar 1/2 por otro valor, quitar "no trivial") NO debe ser equivalente; una prueba tramposa (`sorry`, axioma nuevo) debe ser rechazada por la guarda de dependencias.
- Pedir revisión humana independiente de la transcripción (hoja de revisión punto por punto).

## Fase 2 · Recalcular ceros (reproducibilidad y pruebas diferenciales)

- Hipótesis registrada: los N primeros ceros calculados con dos herramientas independientes coinciden con la tabla publicada dentro de la tolerancia fijada antes de correr.
- Contar ceros hasta una altura T con el método de Turing y comparar con N(T) de Riemann–von Mangoldt.
- Comparar herramientas entre sí: un desacuerdo es un hallazgo (de la herramienta, de la tabla o nuestro), nunca se ajusta la tolerancia para taparlo.

## Fase 3 · Mutar al verificador (WAR Paradigm)

- Fallos sembrados en el código de conteo: error de signo en Z(t), salto de un punto de Gram, precisión insuficiente, intervalo mal cerrado.
- Predicción registrada por fallo: ¿qué control lo atrapa?
- Reporte PASS / KILLED / SURVIVED; los sobrevivientes se publican y se clasifican (bug del verificador o punto ciego).

## Fase 4 · Informe

- `CLAIMS.md`: cada afirmación con su evidencia y sus límites.
- Lo que NO se afirma: nada sobre la verdad de la hipótesis.
- Pedir una reproducción independiente.

## Reglas

- Ninguna cifra de memoria: cada número lleva fuente o comando.
- El uso de IA (redacción, código, ejecución) se declara en cada fase.
- Los errores propios se corrigen en público y quedan registrados.
