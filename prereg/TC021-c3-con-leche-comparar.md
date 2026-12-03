# TC021-c3 (TC019-c) · con-leche compara el enunciado con `Main`, con más espacio en C:

Registrado el 2026-12-03 (UTC), **después** de TC021-c2 y **antes** de correr TC021-c3. Complementa a [TC021-c](TC021-c-con-leche.md) y [TC021-c2](TC021-c2-con-leche-un-proceso.md), que no se editan.

Uso de IA: lo escribe y lo corre un asistente de IA (Claude Code, Opus 5.5, en la MacBook de Cristian, con ssh a war). **No es una reproducción independiente.**

## Qué pasó en TC021-c2

- X2 respondió: con-leche aceptó los 5 teoremas de `Main` y todo lo que usan (1 468 414 declaraciones, código 0). Los controles K0 y K1 respondieron como se predijo.
- **CMP se frenó al 72 %** (declaración 1 933 071, a los 1 647 s): el freno de disco vio 7,97 GB libres en C:. El swap de WSL, que crece en C:, había pasado de 13 GB. CM1 se frenó a los 5 s por lo mismo. Ninguno de los dos es un rechazo.
- Después, con acuerdo de Cristian, se borraron el export parcial de TC021 (23 GB, dentro de WSL) y los volcados de la caída de TC021-c (2,6 GB), y se compactó el disco virtual de Ubuntu: **C: pasó de 30,7 a 52,2 GB libres**. WSL quedó apagado, así que su swap arranca vacío.

## Qué cambia

- Solo corren los pasos que faltan: `entorno`, `al_dia`, K1 (como control de que con-leche responde en esta corrida), `generar`, **CMP**, **CM1**, `limpiar` y `resumen`. C0, K0 y X2 no se repiten.
- `experiments/TC021-c/correr_c.sh`: copia de `correr_b.sh` sin C0, K0 ni X2; los demás pasos, iguales y con el mismo freno (`freno_c.py`: disco bajo 8 GB libres, swap libre bajo 2 GB durante 30 min, o log sin crecer en 60 min). `resumen_c.py`: copia de `resumen_b.py` que solo mira K1, CMP y CM1 y escribe `TC021-c3.json`. `lanzar_war_c.sh`: id `TC021-c3`, tarea `AlpogeTC021c3`.
- Con unos 52 GB libres en C: y el freno en 8 GB, el swap de WSL puede crecer unos 44 GB (su máximo es 64). En TC021-c2, CMP llegó al 72 % con 13 GB de swap.
- Mismo límite: todo termina antes del viernes 2026-12-04 a las 23:00 hora de Colombia.

## Predicciones

Las de TC021-c, **sin cambios**:

| Id | Qué | Predicción | Confianza |
|---|---|---|---|
| K1 | Módulo bueno y trampa sin kernel | 0 y 1 | 0,85 |
| CMP | `con-leche --olean --compare … -- Supplements.QA.Desafio Main` | Código 0 | 0,55 |
| CM1 | El mutante M1 (`1 / 2` → `1 / 3` en `RiemannZetaZerosOnLine`) contra `Main` | Código 1 (rechazado) | 0,85 |
| R | Memoria y disco | CMP no lo frena ninguna condición del freno | 0,6 |

**Lectura:** como en TC021-c. Un código 1 en CMP sería el resultado más importante posible: se publica antes que nada, con el mensaje, después de comprobar que no es un límite de la herramienta. CM1 solo vale como control si CMP llega a una respuesta. Un 75 es INFRA, no un rechazo.

## Ya visto antes de registrar

Todo lo de TC021-c y TC021-c2, incluido CMP hasta el 72 % sin ningún rechazo (`evidence/TC021-c2/cmp_desafio.tsv.gz`): con-leche revisa en orden de dependencias y no informa nada antes de terminar o de encontrar un error, así que el 72 % sin error no decide el resultado.
