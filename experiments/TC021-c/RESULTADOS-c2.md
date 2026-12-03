# TC021-c2 · Resultados (en curso): con-leche acepta los 5 teoremas de `Main`

Registro previo: [prereg/TC021-c2-con-leche-un-proceso.md](../../prereg/TC021-c2-con-leche-un-proceso.md) (commit `26336e0`, y su adenda 1 en `4723a90`, antes de correr). [Read in English](RESULTADOS-c2.en.md).

Uso de IA: lo diseñó, lo escribió y lo corrió un asistente de IA (Claude Code, Opus 5.5, en la MacBook de Cristian, con ssh a war) a pedido de Cristian Guerra. **No es una reproducción independiente.**

**Estado: en curso.** Estos datos se leyeron por ssh en war mientras la corrida seguía (CMP y CM1 corriendo); el recibo y los archivos llegan al repo cuando termine.

## Dónde y con qué corre

war (WSL2, 12 hilos, `memory=40GB`, `swap=64GB` en C:), desde el 2026-12-03 a las 02:31:36 UTC, tarea programada `AlpogeTC021c2` → `experiments/TC021-c/lanzar_war_b.sh` → `correr_b.sh`, commit `4723a90`. `read_ahead_kb` de `/dev/sdd` en 128; ADN deshabilitada. con-leche `f619b39` (Lean v4.36.0) sobre la build B1-b (Lean v4.33.1).

## Resultados hasta ahora

| Id | Predicción | Observado | ¿Coincide? |
|---|---|---|---|
| C0 | 0 (0,75) | 0 | Sí |
| K0 | base 0, mutante 1 (0,8) | 0 y 1 | Sí |
| K1 | bueno 0, trampa sin kernel 1 (0,85) | 0 y 1 | Sí |
| **X2** | **0 (0,65)** | **0: «accepted 1468414 declarations (--verified)»**, 35 min 46 s, 23,7 GiB de pico (`/usr/bin/time`: 24 835 608 KB) | **Sí** |
| R-X2 | El swap no la frena (0,6) | No la frenó: swap usado hasta 11,3 GB; C: bajó de 33 a 18 GB libres (el freno de disco estaba en 8) | Sí |
| CMP, CM1 | 0 y 1 | En curso | — |

- Los 5 teoremas (`riemannHypothesis`, `riemannZeta_eq_zero_re`, `LFunction_ne_zero_of_half_lt_re`, `LFunction_eq_zero_re`, `LFunction_eq_zero_re_of_isPrimitive`) aparecen una vez cada uno como «theorem …» en el registro de lo revisado (`x2_cinco.tsv`), y no hay líneas de aviso ni de declinación.
- Fases: lectura de los `.olean` 224 s, revisión 2 043 s con 12 hilos (98,9 % ocupados). La revisión más lenta: 77,9 s (`PI.PC.loop_run._proof_1_1`).
- Antes de correr, como ensayo de la opción `--constant`, corrí con-leche sobre `Statements` con `--constant=RiemannHypothesis --constant=RiemannZetaZerosOnLine`: código 0, 51 216 declaraciones, 30 s. Es un ensayo de sintaxis, no parte de la corrida.

## Qué dice y qué no

- **Dice:** un revisor distinto del kernel de Lean, escrito aparte y con su propio lector de `.olean`, revisó los 5 teoremas de `Main` y todo lo que usan (1 468 414 declaraciones) y **los aceptó**. Es la respuesta a la pregunta «¿otro kernel la acepta?», que TC019-b2 y TC021 no pudieron contestar en war.
- **No dice:** que la matemática de Alpöge esté bien; que con-leche no tenga errores (su prueba de consistencia es relativa a ZFC con inaccesibles); ni que `Main` demuestre exactamente los enunciados de `Statements.lean` (eso es CMP, en curso). Lo corrió una IA, en la máquina del autor del repo: no es una reproducción independiente.
