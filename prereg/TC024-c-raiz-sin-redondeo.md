# TC024-c · H4 otra vez: la raíz de la página sin el redondeo del arnés

Registrado el 2026-11-25, **después** de ver TC024-b y antes de correr TC024-c. Complementa a [TC024-estres-de-candados.md](TC024-estres-de-candados.md) y [TC024-b-repeticion-h3-y-h4.md](TC024-b-repeticion-h3-y-h4.md), que no se editan.

Uso de IA: lo escribe y lo corre un asistente de IA (Claude Code, Opus 5.5) a pedido de Cristian Guerra.

## Qué pasó en TC024-b

TC024-b terminó con código 0 y H3 completo. En H4, los casos R de 110, 120, 130, 140 y 150 bits salieron «falso», y 4 de ellos contaban como predicción fallida. Al mirar `evidence/TC024-b/h4.json`, la causa es del **arnés**, no de la página: el caso devolvía la raíz como texto (`String(raiz(n))`), y `correr()` de `pagina_b.mjs` le aplica `JSON.parse` a todo texto que vuelve, así que la raíz llegó convertida en un Number de 53 bits (por ejemplo, 20801235657477230 en vez de 20801235657477233) y el oráculo la comparó redondeada. Con raíces de 2⁵³ o más (n de unos 106 bits o más), el arnés no podía ver una raíz correcta. El error es mío.

## Ya visto

Todo TC024-b: H3 completo (29 de 29 celdas con predicción como se predijo, y FLINT abrió M4 en 39,9 s) y H4 completo, incluidos los tiempos de R: de 110 a 140 bits la página terminó en menos de 14 ms, en 150 bits en 286 ms, y desde 160 bits se colgó.

## Qué se corre

- `experiments/TC024/pagina_c.mjs`: copia de `pagina_b.mjs` con **una sola línea cambiada** en los casos R: devuelven `JSON.stringify(String(raiz(n)))`, para que `JSON.parse` devuelva el texto y el oráculo compare con BigInt. Mismas predicciones.
- Se corre H4 entero otra vez (con el mismo oráculo de TC024), para que el resultado de H4 salga de una sola corrida.
- `experiments/TC024/analizar_c.py`: `analizar.py` sin cambios, con H1, H2 y C-VER de TC024, H3 de TC024-b y H4 de TC024-c.
- Recibo: `tools/evidencia.py --id TC024-c`, en guerra, sobre un clon limpio con la evidencia de TC024 y TC024-b commiteada.

## Predicciones

Las mismas del registro de TC024, sin cambios: R de 40 a 140 bits, ok; 150 y 160 bits, sin predicción; de 170 a 1024 bits, cuelga; 2048 bits, excepción. Para el resto de H4 se espera lo mismo que en TC024-b. H4 cuenta desde TC024-c; lo de TC024-b queda en su `h4.json`.
