# La auditoría de la prueba de Alpöge, en 3D

Una figura 3D navegable que explica, para cualquier persona curiosa desde los 10 años, cómo revisamos la prueba de Levent Alpöge de la hipótesis de Riemann: lo que ya sabemos y lo que falta. Siete estaciones, una por pregunta, cada una con su máquina:

| # | Pregunta | Máquina (lo que se mueve es lo que pasa) | Estado | Fuente principal |
|---|---|---|---|---|
| 1 | ¿Es la pregunta de verdad? | balanza (frase de Alpöge contra la de Mathlib), prensa de frases cambiadas, tablero de 7 luces de la zeta | ✓ | `experiments/TC018`, `TC018-m3`, `TC023` |
| 2 | ¿Lean acepta las 175 187 piezas? | tablero de piezas a escala, reloj del build, pila de `.olean` | ✓ | `experiments/B1` |
| 3 | ¿Usa algún «créeme» escondido? | la lista guardada, el escáner de todos los nombres, los 3 «créeme» permitidos | ✓ | `experiments/TC017` |
| 4 | ¿Una trampa honda se vería? | **la maleta con 3 bolsillos**: siembra, lupa sobre el asa (`#print axioms`), arco de rayos X (todo el entorno), sello del profe (`leanchecker`); 21 apuestas | ✓ | `experiments/TC020` |
| 5 | ¿Responde la pregunta exacta? | clasificador de 9 tareas (TC019-a), **la mesa que se llena** y pasa al piso, candado | ⏸ sin veredicto | `experiments/TC019` |
| 6 | ¿Otros profes la aceptan? | examen chiquito de 3 profes, **la lista que tenía que duplicarse** | ⏸ sin veredicto | `experiments/TC021` |
| 7 | Lo que falta | candado «falta memoria», balanza de dos caminos, **semáforo para publicar** (rojo y amarillo) | ⏸ pendiente | `docs/TRASPASO.md`, `README.es.md`, `docs/PLAN-fase-build.md`, PR #2 |

Además: fichas al pasar el puntero, panel con pasos y sub-acciones, puntos de control, vista superior, cámara guiada y un **flujo completo** (tecla F) que recorre las 7 salas. Las etapas sin veredicto salen en el hilo con ⏸ y en naranja, no con ✓.

## Archivos

| Archivo | Qué es |
|---|---|
| `datos.js` | Los datos en español (versión principal): etapas, máquinas, pasos, sub-acciones, hechos, avisos y la fuente de cada dato. Editar aquí. |
| `datos-en.js` | Los mismos datos traducidos al inglés (cita los `*.en.md` donde existen). |
| `maquinas.js` | Las máquinas hechas a medida (`mesa`, `maleta`, `estante`, `semaforo`, `candado`). Solo geometría y animación: ningún número sale de aquí. |
| `auditoria-alpoge.html` | La figura en español: un solo archivo que abre desde el disco, sin servidor. |
| `alpoge-audit.html` | La figura en inglés. |

## Cómo reconstruir

El motor vive en `~/Projects/explain-in-3d` (skill `explicar-en-3d`), **al lado de este repo**: `maquinas.js` lo importa con la ruta relativa `../../../../explain-in-3d/engine/`. La figura usa `stage.mark` (el ⏸ del flujo completo), que entró al motor en el commit `707a184` (local, todavía sin subir); con un motor anterior el ⏸ sale como ✓.

```bash
cd ~/Projects/explain-in-3d          # si falta node_modules: npm install (three 0.170.0, esbuild 0.24.0)
R=~/Projects/riemann-qa-evidence/docs/3d/auditoria-alpoge
node build.mjs $R/datos.js    $R/auditoria-alpoge.html
node build.mjs $R/datos-en.js $R/alpoge-audit.html
```

`docs/` no entra en la huella de `verificar.py` ni en Merkle: esta carpeta no cambia ninguna verificación.

## Cómo se verificó (2-dic-2026)

En la Mac mini (no en la MacBook, que estaba justa de memoria), con Playwright 1.63 y Chromium sin cabeza con WebGL por Metal, 1440 × 880: la línea general, la ficha de una estación, la vista superior, las 7 salas, la ficha del puntero en las salas 1 y 4, cada paso de las salas 4, 5 y 6, y el flujo completo a ×8 hasta «Fin del hilo» (29 s), en las dos versiones. Consola: 0 errores y 0 avisos. Las capturas no se guardan en el repo.

## Qué es ilustrativo y qué no está medido

- **Ilustrativo** (lo dice el texto de cada pieza): la escala del tablero de piezas (77 cuadritos), la esfera de 100 h del reloj, el número de cajas en la mesa y de casillas en la lista.
- **Sin veredicto** (`caveat` y ⏸): TC019-b y TC021 no llegaron a revisar `Main`: «no cupo», no «está mal».
- **Pendiente** (`caveat` y ⏸): la sala 7 no tiene resultados; son las decisiones que faltan, cada una con su fuente.
- **Apoyado, no probado:** que B1 se cortara por memoria, y que la lentitud de la primera T3 viniera de quitar la línea de `BuildAid/D1.lean`.
- La figura no escribe la dirección de red de la Mac mini: solo dice que está en `docs/PLAN-fase-build.md`.
- Todo lo hizo una IA (Claude Code) a pedido de Cristian Guerra: no es una revisión independiente.
