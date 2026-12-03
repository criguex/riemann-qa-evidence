# TC021-c2 · Resultados: con-leche acepta los 5 teoremas de `Main`; la comparación con el enunciado (CMP) se frenó al 72 % por disco

Registro previo: [prereg/TC021-c2-con-leche-un-proceso.md](../../prereg/TC021-c2-con-leche-un-proceso.md) (commit `26336e0`, y su adenda 1 en `4723a90`, antes de correr). [Read in English](RESULTADOS-c2.en.md).

Uso de IA: lo diseñó, lo escribió y lo corrió un asistente de IA (Claude Code, Opus 5.5, en la MacBook de Cristian, con ssh a war) a pedido de Cristian Guerra. **No es una reproducción independiente.**

**Estado: terminada.** Recibo `evidence/TC021-c2/TC021-c2.run.json` (código 0, 4 216 s, sin resultados faltantes) y `TC021-c2.json` (`corrida_valida`: true; 6 de 8 coinciden; CMP y CM1 frenados). Ver [`evidence/TC021-c2/LEEME.md`](../../evidence/TC021-c2/LEEME.md).

## Dónde y con qué corre

war (WSL2, 12 hilos, `memory=40GB`, `swap=64GB` en C:), 2026-12-03 de 02:31:36 a 03:41:54 UTC, tarea programada `AlpogeTC021c2` → `experiments/TC021-c/lanzar_war_b.sh` → `correr_b.sh`, commit `4723a90`. `read_ahead_kb` de `/dev/sdd` en 128; ADN deshabilitada. con-leche `f619b39` (Lean v4.36.0) sobre la build B1-b (Lean v4.33.1).

## Resultados frente al registro

| Id | Predicción | Observado | ¿Coincide? |
|---|---|---|---|
| C0 | 0 (0,75) | 0 | Sí |
| K0 | base 0, mutante 1 (0,8) | 0 y 1 | Sí |
| K1 | bueno 0, trampa sin kernel 1 (0,85) | 0 y 1 | Sí |
| **X2** | **0 (0,65)** | **0: «accepted 1468414 declarations (--verified)»**, 35 min 46 s, 23,7 GiB de pico (`/usr/bin/time`: 24 835 608 KB) | **Sí** |
| R-X2 | El swap no la frena (0,6) | No la frenó: swap usado hasta 11,3 GB; C: bajó de 33 a 18 GB libres (el freno de disco estaba en 8) | Sí |
| CMP | 0 (0,55) | **Frenado (75, INFRA)** a los 1 647 s, en la declaración 1 933 071 (72 %): el freno de disco vio 7,97 GB libres en C:. Había leído los 10 499 módulos del desafío y de `Main` (772 136 constantes del lado del desafío) | — (no es un rechazo) |
| CM1 | 1 (0,85) | **Frenado (75)** a los 5 s: C: seguía bajo 8 GB | — |
| R | CMP puede quedarse sin memoria (0,5) | Sin memoria no: swap hasta 13,2 GB y 25,7 GB del proceso más grande; lo que se acabó fue el disco | — |

- Los 5 teoremas (`riemannHypothesis`, `riemannZeta_eq_zero_re`, `LFunction_ne_zero_of_half_lt_re`, `LFunction_eq_zero_re`, `LFunction_eq_zero_re_of_isPrimitive`) aparecen una vez cada uno como «theorem …» en el registro de lo revisado (`x2_cinco.tsv`), y no hay líneas de aviso ni de declinación.
- Fases: lectura de los `.olean` 224 s, revisión 2 043 s con 12 hilos (98,9 % ocupados). La revisión más lenta: 77,9 s (`PI.PC.loop_run._proof_1_1`).
- Antes de correr, como ensayo de la opción `--constant`, corrí con-leche sobre `Statements` con `--constant=RiemannHypothesis --constant=RiemannZetaZerosOnLine`: código 0, 51 216 declaraciones, 30 s. Es un ensayo de sintaxis, no parte de la corrida.

## Qué dice y qué no

- **Dice:** un revisor distinto del kernel de Lean, escrito aparte y con su propio lector de `.olean`, revisó los 5 teoremas de `Main` y todo lo que usan (1 468 414 declaraciones) y **los aceptó**. Es la respuesta a la pregunta «¿otro kernel la acepta?», que TC019-b2 y TC021 no pudieron contestar en war.
- **No dice:** que la matemática de Alpöge esté bien; que con-leche no tenga errores (su prueba de consistencia es relativa a ZFC con inaccesibles); ni que `Main` demuestre exactamente los enunciados de `Statements.lean` (eso es CMP, que se frenó). Lo corrió una IA, en la máquina del autor del repo: no es una reproducción independiente.

## Por qué se frenó CMP y qué sigue

- El swap de WSL es un disco virtual en C: que crece y no se encoge mientras WSL sigue encendido. Con X2 creció hasta unos 11 GB y con CMP pasó de 13 GB; C: bajó de 33 a 8 GB libres y el freno actuó, como se registró en la adenda 1 (lo esperado era que pasara antes de que WSL entrara en pánico, como en TC021-c). Al terminar la corrida, C: volvió a 28 GB libres.
- La limpieza salió con 0: los archivos de `Supplements/QA/` se borraron y `lake build --no-build Main` sale con 0.
- Con acuerdo de Cristian (2-dic) se borraron el export parcial de TC021 (`main5.ndjson`, 23 GB, dentro de WSL) y los volcados de la caída de TC021-c (2,6 GB, en Windows), y se compactó el disco virtual de Ubuntu: C: pasó de 30,7 a 52,2 GB libres. CMP y CM1 se repetirán con otro id y registro previo, con más margen en C:.
