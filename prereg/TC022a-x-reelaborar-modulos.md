# Prueba TC022a-x · Exploratoria: ¿las diferencias de TC022a vienen de la caché o de que el build no es determinista?

Registrado el 2026-11-25, **después de ver los resultados de TC022a** y antes de correr esto. Es exploratoria: la regla de TC022a dice que el análisis de en qué difieren los `.olean` va sin predicción de veredicto. Aun así dejo las predicciones abajo, con su confianza, para que se pueda ver si acerté.

Uso de IA: lo diseña y lo corre un asistente de IA (Claude Code, Opus 5.5, como subagente) a pedido de Cristian Guerra. **No es una reproducción independiente.**

## Lo que ya vi (TC022a, se declara)

- Los 8 691 `.olean` públicos, los 8 690 `.olean.server`, los `.c` y los `.ir` de A (caché) y B (fuente) son idénticos.
- 10 `.olean.private` difieren (con sus `.hash`), y 11 `.ilean`: los mismos 10 módulos más `Mathlib/Tactic/NormNum/Ineq`.
- La huella del entorno difiere en 20 líneas: B tiene 771 140 constantes y A 771 134. Las diferencias son lemas auxiliares privados (`_simp_1_N`, `_abel_1_N`) con otra numeración o duplicados, y el valor (la prueba) de los teoremas que los usan. Los tipos de los teoremas públicos tienen el mismo hash.
- Ensayé el comando de `lean` de abajo una vez con `Mathlib/Logic/Basic` (no está en la lista): reprodujo los hashes de B.

## Qué se hace

Para cada uno de los 11 módulos distintos y de 4 módulos de control que salieron iguales (`NumberTheory/LSeries/RiemannZeta`, `Data/Nat/Prime/Infinite`, `Analysis/Real/Pi/Bounds`, `Algebra/Homology/Bifunctor`), se corre **3 veces**, uno detrás de otro, el mismo comando que usa Lake (`lean <M.lean> -o … -i … -c … --setup <M.setup.json> --json`, con `lake env` desde la copia B), con la salida en una carpeta temporal. Se hashean `.olean`, `.olean.server`, `.olean.private`, `.ilean`, `.c` e `.ir` de cada repetición y se comparan con A y con B. Las copias A y B no se tocan. Lo corre `experiments/TC022a/correr_x.sh` dentro de `tools/evidencia.py`, con asciinema.

## Predicciones

| Id | Qué | Predicción | Confianza |
|---|---|---|---|
| X1 | Los 11 módulos distintos, en la misma máquina | En al menos uno, el `.olean.private` sale distinto entre repeticiones, o distinto del de B: el build no es determinista | 0,6 |
| X2 | `.olean` público de los 15 módulos | Igual en A, B y las 3 repeticiones | 0,9 |
| X3 | Los 4 módulos de control | Todas las extensiones iguales en A, B y las 3 repeticiones | 0,9 |
| X4 · medición | Cuántas repeticiones de los 11 coinciden con A (la caché) y cuántas con B | Sin predicción | — |

## Qué NO dice

- Si X1 sale, dice que **en esta máquina** el mismo `lean` con las mismas entradas puede dar `.olean.private` distintos; no dice qué hace el CI de Mathlib.
- Elaborar un módulo solo, sin otros 9 procesos `lean` al lado, no reproduce la carga de un build completo; un resultado «determinista» aquí no descarta carreras con más carga.
- Nada sobre la prueba de Alpöge.
