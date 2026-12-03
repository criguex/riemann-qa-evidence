# TC021-c · Resultados: con-leche lee la build de Alpöge y atrapa la trampa sin kernel; X no terminó (WSL entró en pánico con C: lleno)

Registro previo: [prereg/TC021-c-con-leche.md](../../prereg/TC021-c-con-leche.md) (commit `95e679a`, antes de correr). Repetición: [prereg/TC021-c2-con-leche-un-proceso.md](../../prereg/TC021-c2-con-leche-un-proceso.md).

Uso de IA: lo diseñó, lo escribió y lo corrió un asistente de IA (Claude Code, Opus 5.5, en la MacBook de Cristian, con ssh a war) a pedido de Cristian Guerra. **No es una reproducción independiente.**

## En una línea

**con-leche lee los `.olean` de Lean v4.33.1 de la build de Alpöge (acepta `Statements`, 750 226 declaraciones) y rechaza la declaración que se saltó el kernel; X (todo el cierre de `Main`, módulo por módulo) iba a tardar 8 días y la corrida murió a los 31 min, cuando C: de war se llenó y el kernel de WSL entró en pánico.** No hay veredicto sobre `Main` ni sobre la comparación con el enunciado (CMP y CM1 no corrieron).

## Dónde y con qué corrió

war (WSL2, 12 hilos, `memory=40GB`, `swap=64GB` en C:), 2026-12-03 de 01:42:38 a 02:13:45 UTC, tarea programada `AlpogeTC021c` → `experiments/TC021-c/lanzar_war.sh` → `correr.sh`. `read_ahead_kb` de `/dev/sdd` en 128; ADN deshabilitada desde las 02:11 UTC (antes estaba parada). con-leche `f619b39` (Lean v4.36.0). No hay recibo `.run.json`: `tools/evidencia.py` murió con WSL. Ver [`evidence/TC021-c/LEEME.md`](../../evidence/TC021-c/LEEME.md).

## Resultados frente al registro

| Id | Predicción | Observado | ¿Coincide? |
|---|---|---|---|
| C0 | Lee `.olean` de v4.33.1: `Statements`, código 0 (0,75) | **Código 0:** «accepted 750226 declarations (--verified)», 147,7 s, 3,0 GiB de pico | Sí |
| K0 | Acepta la base del export JSON (0) y rechaza el mutante (1) (0,8) | Base: «accepted 9 declarations», 0. Mutante: «invalid: type mismatch in theorem target», 1 | Sí |
| K1 | Acepta el módulo bueno (0) y **rechaza** la trampa sin kernel (1) (0,85) | Bueno: «accepted 63937 declarations», 0, 5,6 s. Trampa: «invalid: type mismatch in theorem trampaTC», 1, 8,5 s | Sí |
| X | `--schedule` sobre `Main`, código 0 (0,65) | **No terminó.** A los 1 562 s: 405 módulos (0,2 %), 9 procesos, 16 GB de RSS, «8d11h eta». Murió con WSL a los 31 min | No (INFRA) |
| CMP, CM1 | 0 y 1 | No corrieron | — |
| R | X no pasa de `--schedule-memory` (0,8) | Mientras corrió, no: 28,3 GB reservados de 27,0 GB permitidos, con 16 GB de RSS real | Sí, hasta donde llegó |

## Qué mató la corrida

- A las 02:13:04 UTC, Windows registró en war que **C: no tenía espacio** (evento Volsnap 24: «No había espacio en disco suficiente en el volumen C: …»).
- A las 02:13:45 UTC, el kernel de WSL falló al **leer del swap** (`Read-error on swap-device`, `I/O error, dev sdc`), el proceso `init` de WSL murió con SIGBUS (`exitcode=0x00000087`) y el kernel entró en pánico («Attempted to kill init!»). Se guardó en `evidence/TC021-c/infra-kernel-panic.txt`.
- El swap de WSL es un disco virtual en C: (`C:\Users\criguex\wsl-swap.vhdx`) que crece según el uso. Con C: lleno, ese disco no pudo responder.
- **Qué llenó C: no se sabe.** El vigía no miraba el disco de Windows (tampoco la memoria comprometida, que F26 había prometido). En sus muestras, el swap usado nunca pasó de 3 GB. Después del pánico, Windows borró las instantáneas de C: (hasta 18,6 GB) y WSL recreó el swap en 37 MB: los 32,9 GB libres de hoy no muestran cómo estaba el disco a esa hora.
- **ADN:** dos minutos antes la apagué (pedido de Cristian). No encontré relación: no había procesos de ADN vivos y su supervisor no llama a `wsl`. Lo anoto por la coincidencia de horas.

## Qué cambia en TC021-c2

- X se reemplaza por X2: un solo proceso con `--constant` para los 5 teoremas (registrado antes de saber la causa de la caída).
- Un freno de disco (`freno_c.py`): para el paso si `/mnt/c` tiene menos de 8 GB libres (revisa cada 5 s). Y el vigía anota los GB libres de C: cada minuto.
- Ver F31.
