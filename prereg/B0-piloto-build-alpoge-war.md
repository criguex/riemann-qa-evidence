# Prueba B0 · Piloto del build de la prueba de Alpöge en war

Registrado el 2026-11-25, antes de escribir `experiments/B0/` y antes de compilar nada del árbol en war.
La versión legible está en [`features/alpoge/01-piloto-build.feature`](../features/alpoge/01-piloto-build.feature).

Uso de IA: lo escribe y lo corre un asistente de IA (Claude Code en la Mac de Cristian, Opus 5.5) a pedido de Cristian Guerra. **No es una reproducción independiente.**

## Por qué

Antes de la fase con build (TC017 a TC023), el brief (`docs/BRIEF-fase-build-alpoge.md`, punto 1) pide **medir primero, sin estimar de memoria**:
cuánto tarda en compilar, cuánto disco y cuánta RAM gasta. Con eso se estima el build completo y se le pregunta a Cristian antes de lanzarlo.

## Entradas fijadas

- **Árbol:** el de TC015, extraído del `.tar.gz` `9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc`. Se compila en una **copia**, para que el árbol original quede limpio para TC020.
- **Toolchain:** `leanprover/lean4:v4.33.1`, según el `lean-toolchain` del árbol. Mathlib `0df444a360eaa60ab8c11dca51a86af692955474`, según `lakefile.toml` y `lake-manifest.json`. Se guardan los hashes de los tres archivos.
- **Máquina:** war, WSL2 Ubuntu 24.04, con 12 hilos y 30 GB de RAM visibles en WSL. `lake` usa todos los hilos, que es su comportamiento por defecto.
- **Caché:** este piloto **usa la caché oficial de Mathlib** (`lake exe cache get`). Compilar sin caché es TC022.

## Hipótesis

| Id | Qué se hace | Predicción | Regla |
|---|---|---|---|
| H1 | `lake exe cache get` | Termina con exit 0 | PASS si exit 0 |
| H2 | `lake build Statements` (solo importa Mathlib) | Termina con exit 0 | PASS si exit 0 |
| H3 | `lake build` (los 11 objetivos por defecto) durante **30 minutos** y se corta con `timeout -s INT` | Ningún error de compilación en esa ventana y ningún proceso muerto por falta de memoria | PASS si 0 líneas `error:` y 0 OOM en `dmesg`. El corte por tiempo es lo esperado y no cuenta como falla |
| M1 · medición | Ritmo: módulos terminados por minuto, total N que reporta `lake`, RAM máxima, disco usado y carga | Sin predicción numérica: es lo que se mide | Se publica tal cual |
| M2 · estimación | Tiempo restante = (N − hechos) ÷ ritmo de los últimos 20 minutos | Sin predicción | Se publica con su supuesto: que el ritmo es parejo, que no lo es |

## Evidencia que deja

- `evidence/B0/B0.run.json`: el recibo de `tools/evidencia.py`, corrido **en war**.
- Grabación de la terminal de cada paso con `script` (texto y tiempos), para hacer el video en la Mac.
- Log de cada paso, con la hora de cada línea (`*.tsv`).
- `recursos.csv`: RAM, swap, disco, carga y `.olean` hechos, cada 15 segundos.
- `resumen.json`: los veredictos y las mediciones.
- En la Mac, después: el video de la terminal (GIF y MP4, acelerado y declarado así) y la gráfica de recursos.

## Qué NO dice

- Nada sobre si la prueba de Alpöge es correcta: es un piloto de costo. Lo correcto se revisa de TC017 a TC023.
- El ritmo de 30 minutos no se extrapola con seguridad: los módulos no pesan lo mismo.
- Que la caché de Mathlib sea fiel: eso es TC022.
