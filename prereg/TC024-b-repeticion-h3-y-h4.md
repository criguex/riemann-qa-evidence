# TC024-b · H3 y H4 otra vez, después de que la corrida TC024 se cayera en dos partes

Registrado el 2026-11-25, **después** de ver la corrida TC024 y antes de correr TC024-b. Complementa a [TC024-estres-de-candados.md](TC024-estres-de-candados.md), que no se edita.

Uso de IA: lo escribe y lo corre un asistente de IA (Claude Code, Opus 5.5) a pedido de Cristian Guerra.

## Qué pasó en TC024

En H3, `h3()` de `experiments/TC024/tc024.py` hacía `factor, extra = r["res"]`, pero el ataque ρ devuelve tres valores (factor, pasos, reinicios). En los candados CONTROL, M1, M2 y M3 ρ llegó a su tope de 60 s sin devolver nada y la línea no se ejecutó; en M4, ρ sí abrió el candado y el proceso de H3 se cayó con `ValueError: too many values to unpack (expected 2)` (en el segundo 767 del log sellado). M4 quedó sin ρ ni FLINT y `h3.json` quedó con 4 de los 5 candados. El error es mío: la prueba de humo de H3 solo llamó a cada ataque con números chicos y nunca pasó por esa línea con ρ.

Segundo error, en H4: en el barrido U1, `pagina.mjs` hacía `/^n = (\d+), e = (\d+)$/.exec(…).map(BigInt)`, que también le aplica `BigInt` al texto entero del match («n = 143, e = 7»), y Node se cayó con `SyntaxError` (segundo 1780). Corrieron K1 a K12 y T1 a T5 (los 17 como se predijo); U1, E, R y F no corrieron y `h4.json` no se escribió. La prueba de humo de H4 solo había corrido K1.

H1, C-VER y H2 terminaron bien. La corrida TC024 terminó con código 1 (`evidence/TC024/TC024.run.json`) y su evidencia queda como está.

## Ya visto antes de este registro

Todo el log de TC024 hasta que terminó: H1, C-VER, H2 entero, el análisis parcial (`veredictos.json` de TC024) y en H4 los casos K1 a K12 y T1 a T5. En H3, los resultados de CONTROL, M1, M2 y M3 en los cinco ataques, y en M4 los de Fermat, p − 1 y tentativa (la tentativa abrió M4 en 0,19 s). Lo que falta de H3 es M4 con ρ y con FLINT.

## Qué se corre

- `experiments/TC024/h3_b.py`: una copia de `h3()` con **una sola línea cambiada** (toma los dos primeros valores y guarda los reinicios aparte). `tc024.py` no se toca, porque ya tiene recibo. Mismos candados (mismas semillas), mismos ataques, mismos topes y mismo límite de memoria.
- Se repiten **los cinco candados enteros**, no solo M4: así H3 sale de una sola corrida completa y además se ve si los tiempos de CONTROL a M3 se repiten.
- `experiments/TC024/pagina_b.mjs`: una copia de `pagina.mjs` con **una sola línea cambiada** (`.slice(1).map(BigInt)`), con las mismas predicciones. Usa el oráculo de TC024 (`evidence/TC024/h4_oraculo.json`, determinista). Se corre H4 entero otra vez, incluidos K y T. Antes de esta corrida se probó la mecánica de `pagina_b.mjs` contra una página falsa con funciones de mentira (`candados_falso.html`, fuera del repo), sin correr la página real.
- `experiments/TC024/analizar_b.py` corre `analizar.py` sin cambios con H1, H2 y C-VER de TC024 (copiados, no movidos) y el H3 y el H4 de TC024-b.
- Recibo: `tools/evidencia.py --id TC024-b`, en guerra, sobre un clon limpio con la evidencia de TC024 ya commiteada.

## Predicciones

Las mismas de H3 y H4 en el registro de TC024, sin cambios (las de H4 están en `pagina_b.mjs`, iguales a las de `pagina.mjs`). Para M4: ρ abre en 10⁻⁴ a 0,1 s; FLINT sigue sin predicción. Para CONTROL a M3, que ya se vieron, se espera el mismo resultado de abre/no abre que en TC024 (los tiempos pueden variar por el ruido de la máquina). Los veredictos de H3 y H4 que se publican son los de TC024-b; lo de TC024 queda en su `h3.json` y su log como corrida caída.

## Qué NO cambia

H1, H2 y C-VER cuentan desde TC024. No se repite nada de eso.
