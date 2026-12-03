# TC021-c y TC019-c · con-leche contra la prueba de Alpöge: otro kernel y la comparación con el enunciado

Registrado el 2026-12-03 (UTC), **antes de correr con-leche sobre nada del árbol de Alpöge**. Complementa a [TC021](TC021-alpoge-kernel-independiente.md) («Queda pendiente (TC021-c)») y a [TC019](TC019-alpoge-comparator.md), que no se editan. Aprobado por Cristian el 2026-12-02 («Sí, adelante»): instalar con-leche en war y correrlo jueves y viernes, dejando war libre el fin de semana.

Uso de IA: lo diseña, lo escribe y lo corre un asistente de IA (Claude Code, Opus 5.5, en la MacBook de Cristian, con ssh a war). **No es una reproducción independiente.**

## Por qué

TC019-b2 y TC021 no dieron veredicto: Comparator guarda el export de `Main` como texto en memoria, y lean4export se atasca a los 23 GB cuando su tabla de expresiones se duplica (hallazgos 12 y 13). Las dos preguntas siguen abiertas: **¿otro kernel acepta `Main`?** y **¿`Main` demuestra exactamente los enunciados de `Statements.lean`?**

[con-leche](https://github.com/leanprover/con-leche) (Lean FRO) es un revisor externo con una demostración, en Lean, de que no acepta una prueba de `False` (relativa a ZFC con inaccesibles). Lee los `.olean` con un analizador propio, byte por byte, sin lean4export; con `--schedule` revisa cada módulo en su propio proceso con un límite de memoria; y con `--compare` hace lo que hace Comparator (el enunciado del desafío contra la solución), también sobre `.olean`.

## Herramienta

- con-leche `f619b39396be03e2a51ee96aa9ff20f9df6f3b78` (2026-12-02), compilado en war con su `lean-toolchain`, `leanprover/lean4:v4.36.0`; solo el ejecutable `con-leche` (`lake build con-leche`). El paquete no tiene dependencias. Su SHA-256 va al recibo.
- Trae «pins» de las operaciones de `Nat` para varias versiones de Lean, entre ellas v4.33.0 (`pins/leanprover-lean4-v4.33.0.json`); el formato de `.olean` que lee es la versión 2 (`ConLeche/Frontend/Olean/Region.lean`). **No sé** si acepta los `.olean` de v4.33.1 de B1-b: esa es la primera pregunta (C0).
- Códigos de salida (de `con-leche --help`): 0 aceptado; 1 rechazado (una declaración no es válida); 2 declinado (algo que no soporta); 3 error (uso, entrada mal formada o falla interna).

## Pasos y predicciones

Todo en war, sobre el árbol de B1-b (`/home/nse/alpoge_build/lean`, Lean v4.33.1), con `read_ahead_kb` en 128, ADN deshabilitada y nada más pesado corriendo. `--search-path` es `$(lake env printenv LEAN_PATH)` del árbol.

| Id | Qué | Predicción | Confianza |
|---|---|---|---|
| C0 | ¿con-leche lee `.olean` de v4.33.1? `con-leche --olean --search-path=… -- Statements` (solo Mathlib y las 4 definiciones) | Código 0 | 0,75 |
| K0 | Controles con el export JSON de TC021 (lean4export, formato 3.1.0): `fixture.base.ndjson` y `fixture.mut.ndjson` | Acepta la base (0) y rechaza el mutante (1) | 0,8 |
| K1 | Control en `.olean`: un proyecto chico compilado con v4.33.1, con un módulo bueno (`target : 0 = 0 := rfl`) y otro que agrega `trampaTC : False := True.intro` saltándose el kernel (la línea de T3 de TC020-c) | Acepta el bueno (0) y **rechaza** el de la trampa (1) | 0,85 |
| X | **TC021-c:** `con-leche --olean --schedule --schedule-memory=30G --schedule-log=… --search-path=… -- Main` (todo el cierre de `Main`, módulo por módulo) | Código 0 | 0,65 |
| CMP | **TC019-c:** el desafío `Supplements.QA.Desafio` de TC019 (generado otra vez con `experiments/TC019/generar.py`) contra `Main`: `con-leche --olean --compare --trusted-search-path=… --search-path=… -- Supplements.QA.Desafio Main` | Código 0 | 0,55 (memoria: `--compare` en modo `--olean` junta todo en un proceso) |
| CM1 | El mutante M1 de TC019 (`1 / 2` → `1 / 3` en `RiemannZetaZerosOnLine`) contra `Main`, igual que CMP | Código 1 (rechazado) | 0,85 |
| R | Memoria | X no pasa del límite de `--schedule-memory`; CMP y CM1 pueden quedarse sin memoria | X 0,8; CMP 0,5 |

**Lectura:** un código 1 en X o CMP sería el resultado más importante posible y se publica antes que nada, con el mensaje, después de comprobar que no es un límite de la herramienta. Un código 2 (declinado) o 3 no es un rechazo: se informa como lo que es. Si K0 o K1 no responden, ese modo de con-leche no cuenta en esta corrida. CM1 solo vale como control si CMP llega a una respuesta.

## Freno y tiempo

- Los pasos C0, X, CMP y CM1 corren dentro de un freno que los para si el swap libre queda bajo 2 GB durante 30 min (`experiments/TC021/freno.py`) **o** si su log no crece en 60 min (la lección de F27: un proceso puede quedarse quieto con swap libre): `experiments/TC021-c/freno_b.py`, copia de `freno.py` con esa segunda condición, probada en la MacBook con un proceso quieto (código 75 en 4 s) y con uno cuyo log crece (no lo frena). Un paso frenado es INFRA.
- Límite total: la corrida tiene que terminar antes del viernes 2026-12-04 a las 23:00 hora de Colombia (04:00 UTC del sábado). Lo que no termine se para por PID exacto y se informa como INFRA. El fin de semana war es para otra cosa (decisión de Cristian).

## Scripts

`experiments/TC021-c/`: `correr.sh` (los pasos, sellados con `experiments/B0/sellar.py`), `freno_b.py`, `resumen.py` (veredictos frente a lo predicho; `corrida_valida` exige que K1 responda y que la limpieza salga con 0), `k1/K1Bueno.lean`, `k1/K1Trampa.lean` y `lanzar_war.sh` (tarea programada, dentro de `tools/evidencia.py`).

## Limpieza

Los archivos `src/Supplements/QA/` que genera `generar.py` (y sus `.olean`) se borran al terminar, y se comprueba que `lake build --no-build Main` sale con 0, como en TC019.

## Qué NO dice

- Que con-leche sea correcto: su demostración de consistencia es relativa a ZFC con inaccesibles y a su transcripción de la teoría de tipos de Lean; es una herramienta, no una autoridad.
- Que la matemática de Alpöge esté bien: un «acepta» dice que la prueba escrita en Lean pasa otro revisor y que demuestra exactamente esos enunciados.
- Lo corre una IA: no es una reproducción independiente.

## Ya visto antes de registrar

- El README, `--help` (`ConLeche/Driver/Cli.lean`), `pins/README.md`, `lakefile.lean` y la cabecera del lector de `.olean` de con-leche, por la API de GitHub.
- Un artículo de DEV Community (21-nov) dice que con-leche aceptó los cinco teoremas de Alpöge en 3 min 15 s con 64 hilos. No sé con qué opciones, ni sobre qué build.
- La instalación en war (clon y `lake build con-leche`) arrancó el 2026-12-03 a las 01:34 UTC, antes de este registro; es la herramienta, no una medición. No he corrido con-leche sobre nada.
