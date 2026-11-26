# TC024-d · H4 otra vez, contra el candado corregido de la página

Registrado el 2026-11-25, **después** de ver TC024-c y antes de la corrida con recibo de TC024-d. Complementa a [TC024-estres-de-candados.md](TC024-estres-de-candados.md), [TC024-b-repeticion-h3-y-h4.md](TC024-b-repeticion-h3-y-h4.md) y [TC024-c-raiz-sin-redondeo.md](TC024-c-raiz-sin-redondeo.md), que no se editan. Los scripts con recibo (`pagina.mjs`, `pagina_b.mjs`, `pagina_c.mjs` y sus `correr*.sh`) tampoco se tocan.

Uso de IA: lo escribe y lo corre un asistente de IA (Claude Code, Opus 5.5) a pedido de Cristian Guerra, en la rama `sitio-mejoras`. El mismo asistente corrigió la página: **no es una prueba independiente**.

## Qué cambió en la página

`site/candados.html` (estación 6), solo en su segundo `<script>` y en textos:

- **Entradas revisadas en el JavaScript**, aunque la interfaz no deje escribirlas. `armar`, `esPrimo`, `raiz` y el espía (`fermat`) rechazan con un mensaje claro (`EntradaMala`; en pantalla, el mensaje y `data-aviso` en la salida): texto, vacío, decimales, cero, negativos, p o q que no son primos (con un divisor chico si lo hay: «15 no es primo: 15 = 3 × 5»), p o q menores que 11, p = q, n par, n primo, y cualquier número desde el límite: «Este número es muy grande para esta página».
- **El límite:** 3317044064679887385961981 = A014233(13), el número impar más chico que engaña a Miller–Rabin con las 13 primeras bases primas (2 a 41). El término está confirmado contra el b-file de OEIS en [F1](../experiments/F1/RESULTADOS.md) (A3).
- **`esPrimo`:** Miller–Rabin con las 13 primeras bases primas (antes 12, de 2 a 37: el mutante MB de TC010). Por A014233(13), es exacto para todo n menor que el límite, y la página no acepta nada mayor.
- **`raiz`:** exacta con enteros (Number solo debajo de 2⁵², donde es exacto; Newton con BigInt arriba), con el mismo límite.
- **El espía:** antes de probar, revisa que n sea un entero positivo, impar, no primo y menor que el límite. Si el truco parte n en dos números que no son primos, lo dice y no dice «los primos eran».
- **Texto nuevo, «Algunas letras se abren sin la llave»:** con la llave que el niño eligió, la página calcula qué letras (desde la B) cumplen mᵉ < n y muestra un ejemplo con la raíz e-ésima. Al cerrar, si el mensaje tiene una de esas letras, el estado lo avisa en vez de decir «son solo números raros».
- Con p = q, la página nueva borra `cuenta-n` y `cuenta-d`; la de antes dejaba las del candado anterior.

## Ya visto antes de este registro (humo, no cuenta)

Dos corridas de humo de `pagina_d.mjs` en guerra (Node v22.23.5), con la página tal como queda en este commit:

1. Todo como se predice abajo, menos **S2**: el arnés suponía que todo par tiene alguna letra con mᵉ < n, y en 16 de los 420 pares (e = 11 o más) no hay ninguna; la página decía bien «ninguna letra…». El error era del arnés; se corrigió en `pagina_d.mjs` antes de este registro.
2. Con el arnés corregido: 69 de 69 casos con predicción como se predijo, E16 sin predicción, código 0, en ≈ 5 s.

O sea: las predicciones de abajo ya se vieron cumplir en humo. La corrida con recibo sirve para dejarlo sellado sobre un clon limpio con este registro commiteado.

## Qué se corre

- `experiments/TC024/pagina_d.mjs`: copia nueva del arnés de TC024-c, con el mismo DOM falso y el mismo oráculo (`evidence/TC024/h4_oraculo.json`). Agrega la clase «rechaza con aviso» para `EntradaMala` y `data-aviso`, y compara con la página de antes (`git show dd8ac36:site/candados.html`, SHA-256 `b4bfcc8d…7b27`, la que probó TC024-c).
- `experiments/TC024/correr_d.sh`, con `tools/evidencia.py --id TC024-d` y `experiments/B0/sellar.py`, en guerra, sobre un clon limpio pasado con `git bundle`.
- Sin análisis aparte: `pagina_d.mjs` escribe `h4.json` con los casos, el resumen y el veredicto, y sale con código 0 solo si el veredicto es PASS.

## Predicciones

**Veredicto H4-d = PASS** si todos los casos con predicción salen como se predice y **ningún** caso sale «cuelga», «excepción» ni «falso» (los fallos latentes de TC024-c desaparecen). Por grupo:

| Grupo | Casos | Predicción |
|---|---|---|
| Candado (K) | K1 (61 y 53), K13 (101 y 103), K14 (1000003 y 1000033) | ok: cierra y abre «HOLA» |
| | K2 (p = q), K3 (0), K4 (1), K5 (−7), K6 (15 y 21), K7 (2 y 3), K8 (primos de 1024 bits), K9 («abc»), K10 («»), K11 («7.5»), K12 («1e2»), K15 (91), K16 (el límite), K17 (10⁴⁰⁰) | rechaza con aviso |
| Mensaje (T) | T1 vacío | rechaza con aviso |
| | T2 a T5 (eñes, 100 000 letras, HTML, ligadura) | ok, sin inyección |
| Interfaz | **U1**, los 441 pares de los `<select>` | ok, con los mismos números que TC024-c: 420 ok, 21 rechazos (p = q), 2 314 de 10 920 letras con mᵉ < n, 404 pares con alguna distinta de la A, 52 letras fijas distintas de la A en 30 pares |
| | **U2**, la página de antes y la nueva, en las 1 323 corridas de U1 | idénticas en `publica`, `secreta`, `cuenta-n`, `cuenta-d`, el estado final y la tabla. En las 63 corridas con p = q no se comparan `cuenta-n` ni `cuenta-d`: la nueva las deja vacías y la de antes no (63 de 63) |
| Sin la llave | **S1**, el ejemplo con 61 y 53 | n = 3233, e = 7; «La B es el 2, y 2 × 2 × 2 × 2 × 2 × 2 × 2 = 128»; «le sale 2: ¡la B, sin la llave!»; «letras: B, C» |
| | **S2**, los 420 pares | la lista de la página es igual a la del oráculo (m ≥ 2, mᵉ < n) en 420 de 420; 1 894 letras (2 314 − 420 de la A); 404 pares con ejemplo que se abre de verdad y 16 que dicen «ninguna letra» |
| esPrimo (E) | E1 a E4 | ok (igual que FLINT) |
| | **E5** (318665857834031151167461) | **ok**: dice compuesto (antes, «falso») |
| | E6 (3317044064679887385961981, el límite), E7 (2¹²⁷ − 1), E8 (2⁵²¹ − 1), E9 (primo de 1024 bits), E10 (semiprimo de 2048 bits) | rechaza con aviso: «muy grande para esta página» |
| | E11 (0 y 1 → no primos), E12 (7 como Number → primo), E17 (los candados del espía: n compuestos, p y q primos) | ok |
| | E13 (−5), E14 («abc»), E15 (7.5) | rechaza con aviso |
| | E16 (límite − 2) | sin predicción: no hay oráculo para él en `h4_oraculo.json` |
| raiz (R) | n de 40, 60, 80, 81 y 82 bits (menores que el límite); R0 (0 a 4); R-exacta (k² − 1, k² y k² + 1 para 2 004 valores de k hasta √límite) | ok, exacta |
| | n de 100, 160, 1024 y 2048 bits; −4; «x» | rechaza con aviso |
| Espía (F) | F1 «cerca» | abre bien (en 1 paso) |
| | F2 «lejos», F14 (318665857834031151167461: sus primos no se parecen) | no abre en 100 000 pasos |
| | F6 (10007²), F12 (15) | abre bien |
| | F3 (101, primo), F4 (0), F5 (1), F7 (−15), F8 (256 bits), F9 (2048 bits), F10 (4, par), F11 (45 = 5 × 9), F13 («abc») | rechaza con aviso |

## Qué no dice

- Que la página sea segura como candado: sigue siendo RSA de juguete, con letras sueltas y e chico, y lo dice.
- Que Miller–Rabin con 13 bases sea exacto arriba del límite: no lo es (A014233(13) lo engaña), y por eso la página no acepta esos números.
- Nada sobre la hipótesis de Riemann.
