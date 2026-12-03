#!/usr/bin/env python3
"""Arma site/escenas/*.html a partir de base.plantilla y js/<slug>.js.
Uso: python3 armar.py <carpeta destino> [es|en]
  español (por omisión): python3 armar.py site/escenas
  inglés:                python3 armar.py site/escenas/en en   (textos en en.py; el dibujo es el mismo js/<slug>.js)"""
import html, importlib.util, pathlib, sys

AQUI = pathlib.Path(__file__).parent
DEST = pathlib.Path(sys.argv[1])
IDIOMA = sys.argv[2] if len(sys.argv) > 2 else "es"
assert IDIOMA in ("es", "en"), IDIOMA
BASE = (AQUI / "base.plantilla").read_text()
_spec = importlib.util.spec_from_file_location("escenas_en", AQUI / "en.py")
EN = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(EN)


def cambiar(texto, pares, donde):
    """Cambia cada texto en español por su versión en inglés; falla si alguno ya no está (para que el inglés no quede atrás)."""
    for es, en in pares:
        assert es in texto, f"{donde}: no está {es!r}"
        texto = texto.replace(es, en)
    return texto

ESCENAS = [
    dict(
        slug="galletas", titulo="Galletas y primos",
        pregunta="¿Qué es un número primo?",
        h1="Las galletas que no se dejan repartir",
        descripcion="Escena 1 para niños: 12 galletas se reparten parejo de muchas formas; 7 no. Eso es un número primo.",
        aria="Animación: 12 galletas se reparten parejo entre 2, 3, 4 y 6 amigos. Después hay 7 galletas: entre 2 o entre 3 amigos siempre sobra una. Solo quedan bien todas juntas. 7 es un número primo.",
        fuentes="     Cifras: 12 y 7 son un ejemplo. No salen de ningún archivo: la página hace las cuentas.",
        texto=[
            "Hay 12 galletas. Se reparten parejo entre 2 amigos: 6 para cada uno.",
            "También entre 3 (4 para cada uno), entre 4 (3) y entre 6 (2).",
            "Ahora hay 7 galletas. Entre 2 amigos, sobra una. Entre 3, también.",
            "Con 7 solo se puede todas juntas, o una a cada uno.",
            "Un número así se llama <strong>primo</strong>. El 7 es primo. El 12 no.",
        ],
        actividad="Toma 12 tapas de botella y repártelas parejo entre 2, 3, 4 y 6 personas. Después prueba con 7, con 11 y con 13. ¿Con cuáles siempre sobra alguna?",
        grandes=[
            "Los números 12 y 7 son un ejemplo: no salen de ningún archivo y la página hace las cuentas.",
            "Para tachar los primos del 1 al 100 con la criba de Eratóstenes, ve a la <a href=\"../primos.html\">estación 1</a>.",
        ],
    ),
    dict(
        slug="monedas", titulo="La moneda balanceada",
        pregunta="¿Qué dice la regla de Riemann?",
        h1="La moneda bien balanceada",
        descripcion="Escena 2 para niños: una moneda lanzada muchas veces casi nunca da justo la mitad, pero se aleja solo lo normal. La hipótesis dice que los primos se portan así.",
        aria="Animación de una simulación: una moneda se lanza 200 veces. Una línea muestra cuántas caras de más o de menos van. Casi nunca está justo en la mitad, pero se queda dentro de una franja verde llamada lo normal. La hipótesis dice que los primos se portan así.",
        fuentes="     Cifras: es una SIMULACIÓN, no son datos de primos. 200 monedas de un generador mulberry32 con semilla fija 1 (sin Math.random); las cuentas se hacen aquí mismo.",
        texto=[
            "Lanzamos una moneda muchas veces y contamos caras y sellos.",
            "Casi nunca sale justo la mitad. Pero la diferencia es chiquita.",
            "La franja verde es «lo normal». La línea se mueve, pero no se sale.",
            "La hipótesis de Riemann dice que los primos se portan como esta moneda.",
            "Tienen sorpresas, pero solo sorpresas normales.",
            "Ojo: esto es una simulación con monedas. No son datos de primos.",
        ],
        actividad="Lanza 10 monedas y anota cuántas caras salen. Repite 5 veces. ¿Cuántas veces salieron 5 caras justas? ¿Alguna vez salieron 0 o 10?",
        grandes=[
            "Las monedas salen de un generador de números con semilla fija (mulberry32, semilla 1): siempre son las mismas 200. No usa <code>Math.random</code>.",
            "«Lo normal» es la franja de más o menos √n caras alrededor de n/2. Con otras semillas la línea a veces toca o pisa el borde: lo normal no es una pared.",
            "La comparación con los primos: a cada número se le da «cara» si tiene una cantidad par de factores primos y «sello» si es impar (la función λ de Liouville). La hipótesis de Riemann equivale a que la suma de esas caras y sellos hasta x crezca más despacio que x<sup>1/2 + ε</sup>, para todo ε &gt; 0. Eso es matemática conocida; esta escena no lo calcula ni lo comprueba.",
        ],
    ),
    dict(
        slug="equilibristas", titulo="Equilibristas en la cuerda",
        pregunta="¿Qué son los ceros, y por qué en ½?",
        h1="Los equilibristas de la cuerda ½",
        descripcion="Escena 3 para niños: cada equilibrista es un cero de la zeta y todos caminan sobre la cuerda ½. Si uno se saliera, la hipótesis sería falsa.",
        aria="Animación: siete equilibristas caen uno a uno sobre una cuerda roja marcada ½. Cada uno es un cero; los números de abajo dicen dónde está cada cero de verdad. Luego aparece un equilibrista rojo imaginario que se sale de la cuerda, y todo se tambalea: eso sería que la hipótesis es falsa. Al final todos siguen en la cuerda.",
        fuentes="     Cifras: dónde va cada equilibrista sale de site/datos/ceros.json («gamma», los 7 primeros; tabla zeros1 de Odlyzko, evidence/A/zeros1.gz).\n     «Más de 12 billones»: site/datos/marcador.json, citas.record_platt_trudgian (12 363 153 437 138 ceros; fuente docs/INVENTARIO.md).",
        texto=[
            "Una función es como una máquina: metes un número y saca otro.",
            "Un <strong>cero</strong> es un número que, si lo metes, la máquina zeta saca 0.",
            "Cada equilibrista es un cero. Todos caminan sobre la misma cuerda: ½.",
            "Los ceros vienen en parejas, como en un espejo. El ½ es justo el espejo.",
            "Si uno se saliera de la cuerda, la hipótesis sería falsa.",
            "El rojo es imaginario: nadie ha visto uno así.",
            "Las computadoras ya revisaron más de 12 billones de ceros. Todos están en la cuerda.",
            "Pero revisar muchos no es demostrar: siempre faltan los de más arriba.",
        ],
        actividad="Pinta una raya en el piso con tiza o cinta. Caminen por ella con los brazos abiertos, uno detrás de otro. ¿Alguien se sale? En la regla de Riemann, nadie se puede salir.",
        grandes=[
            "Cada cero es ½ + i·γ. A lo largo de la cuerda va la altura γ de los 7 primeros ceros, copiada de <code>site/datos/ceros.json</code> (tabla zeros1 de Odlyzko, <code>evidence/A/zeros1.gz</code>). Debajo se escribe con 2 decimales.",
            "El espejo: si ζ(s) = 0 en la franja, también ζ(1 − s̄) = 0. Un cero fuera de la recta Re s = ½ vendría con su gemelo al otro lado.",
            "«Más de 12 billones»: Platt y Trudgian, 12 363 153 437 138 ceros (<code>site/datos/marcador.json</code>, que cita <code>docs/INVENTARIO.md</code>).",
            "El equilibrista rojo es un dibujo de algo que nadie ha encontrado.",
        ],
    ),
    dict(
        slug="dominos", titulo="Dominós de Lean",
        pregunta="¿Cómo revisa la computadora una demostración?",
        h1="La fila de dominós de Lean",
        descripcion="Escena 4 para niños: una demostración es una fila de pasos, como dominós. Lean revisa cada paso y avisa si falta una ficha («sorry»).",
        aria="Animación: una fila de 11 dominós cae ficha por ficha, y cada una se pone verde con un chulito. Después, otra fila con un hueco marcado sorry: los dominós caen hasta el hueco y la fila se para. Lean avisa dónde falta una ficha.",
        fuentes="     Cifras: los 11 dominós son un dibujo, no datos.\n     «Créeme, lo hago después» es como lo dice la estación 8 (site/revisores.html).\n     «Terminar sin errores no es demostrar»: prereg/B1-build-completo-alpoge-war.md («Exit 0 no es demostrado»).",
        texto=[
            "Una demostración es una fila de pasos. Cada paso empuja al siguiente.",
            "Lean es un programa que revisa los pasos, uno por uno.",
            "Cada ficha verde es un paso revisado.",
            "Si falta una ficha, la fila se para.",
            "En Lean, ese hueco se llama <strong>sorry</strong>: «créeme, lo hago después».",
            "Lean avisa dónde hay huecos.",
            "Ojo: una prueba con huecos puede terminar «sin errores».",
            "Por eso después se le pregunta a Lean qué «créeme» usó.",
        ],
        actividad="Arma una fila de dominós o de libros parados. Empuja el primero. Después quita uno del medio y vuelve a probar: ¿hasta dónde llega?",
        grandes=[
            "En este repositorio, programas con <code>sorry</code> y teoremas de tipo <code>False</code> ya terminaron con exit 0: por eso «exit 0 no es demostrado» (<code>prereg/B1-build-completo-alpoge-war.md</code>).",
            "Qué «créeme» usa la prueba de Alpöge se midió en TC017-c, con <code>#print axioms</code> y recalculado desde las pruebas, sobre el build completo B1-b: solo los 3 de siempre (<code>propext</code>, <code>Classical.choice</code>, <code>Quot.sound</code>).",
            "Los 11 dominós son un dibujo; no representan una cifra del repositorio.",
        ],
    ),
    dict(
        slug="cocinero", titulo="El cocinero y la sal",
        pregunta="¿Cómo sabemos que los revisores no se duermen?",
        h1="El cocinero que pone sal a propósito",
        descripcion="Escena 5 para niños: un cocinero esconde sal en 10 galletas para probar a sus catadores. 3 de 10 se escaparon de los dos, como en la prueba TC015.",
        aria="Animación: un cocinero pone sal a propósito en 10 galletas que pasan por una banda. El catador 1 nota la sal en 6. El catador 2 nota una más. 3 galletas se escapan de los dos. Por eso se usan varios catadores distintos.",
        fuentes="     Cifras: 10 trampas, 6 atrapadas por el catador 1, 7 entre los dos y 3 que se escapan: experiments/TC015/RESULTADOS.md (tabla «Veredictos» y «Qué se aprende»).",
        texto=[
            "¿El catador está despierto? Para saberlo, el cocinero pone sal en vez de azúcar.",
            "Si el catador dice «¡Sal!», la atrapó. Si dice «¡Rica!», se le escapó.",
            "Los catadores son programas que buscan trampas en la prueba gigante.",
            "Las galletas con sal son trampas que escondimos nosotros, a propósito.",
            "En la prueba TC015 escondimos 10 trampas.",
            "El catador 1 atrapó 6. Entre los dos atraparon 7.",
            "A los dos se les escaparon las mismas 3.",
            "Por eso no basta un catador: se usan varios, y de distintas clases.",
        ],
        actividad="Prepara 10 vasos de agua. En 3, sin que nadie vea, pon un poquito de sal. ¿Tu familia encuentra los 3? ¿Y si prueban dos personas?",
        grandes=[
            "Catador 1 = el escáner <code>scan.sh</code> de tamnd (S-tamnd). Catador 2 = nuestro escáner (S-nuestro). Las 10 galletas son los mutantes M1 a M10 de <code>experiments/TC015/RESULTADOS.md</code>.",
            "Se escapan de los dos M4, M5 y M8. M7 solo la atrapa nuestro escáner. Las 22 predicciones se cumplieron.",
            "Nada de esto dice si la prueba de Alpöge está bien o mal: en la prueba sin trampas, los dos escáneres no encontraron nada.",
            "Un escáner de palabras no reemplaza preguntarle a Lean qué axiomas usa: eso lo hizo TC017-c, y salieron solo los 3 de siempre.",
        ],
    ),
    dict(
        slug="demostrado", titulo="¿Ya está demostrado?",
        pregunta="¿Entonces ya está demostrado?",
        h1="El semáforo de la prueba gigante",
        descripcion="Escena 6 para niños: lo que ya se comprobó de la prueba de Alpöge (la pregunta, las 175 187 piezas, los «créeme» y otro revisor) y lo que solo revisan personas.",
        aria="Animación de un semáforo de tres luces. Verde: ya se comprobó que la pregunta está bien escrita y que la zeta es la de verdad. Verde otra vez: el rompecabezas de 175 187 piezas está armado y revisado, sin errores; solo usa los 3 «créeme» de siempre y otro revisor lo aceptó. Gris: si la idea de fondo es correcta, lo dicen matemáticos. La computadora no encontró problemas; falta que lo revisen otras personas.",
        fuentes="     Al día el 2026-12-03.\n     Cifras: 175 187 piezas = módulos .lean de la prueba (experiments/TC014/RESULTADOS.md, H1).\n     Las 175 187 compiladas, exit 0 y 0 líneas «error:»: B1-b (experiments/B1/RESULTADOS.md).\n     Los 3 «créeme» de siempre: TC017-c (experiments/TC017/RESULTADOS.md).\n     Otro revisor: con-leche, TC021-c2 y TC021-c3 (experiments/TC021-c/RESULTADOS-c2.md y RESULTADOS-c3.md).\n     Luz verde de arriba: experiments/TC018/RESULTADOS.md (el enunciado) y experiments/TC023/RESULTADOS.md (la zeta de verdad).\n     Alpöge con Claude, 20-nov-2026: docs/CONTEXTO-ALPOGE.md.",
        texto=[
            "En noviembre de 2026, el matemático Levent Alpöge publicó una demostración escrita para Lean.",
            "La hizo con ayuda de Claude, una IA.",
            "<strong>Luz verde, ya comprobado:</strong> la pregunta es la regla de Riemann de verdad, con la zeta de verdad.",
            "<strong>Otra luz verde:</strong> la prueba es un rompecabezas de 175 187 piezas, y Lean las revisó todas, sin errores.",
            "Le preguntamos qué «créeme» usó: solo los 3 de siempre, los que usan casi todas las pruebas.",
            "Otro revisor, distinto de Lean, la revisó entera y dijo que sí responde la pregunta.",
            "<strong>Luz gris, solo personas:</strong> saber si la idea de fondo es correcta. Eso lo dicen matemáticos.",
            "Ojo: Claude ayudó a Alpöge, y Claude también hizo este dibujo. Esto no es una revisión independiente.",
            "Respuesta: la computadora no encontró problemas. Falta que lo revisen otras personas. No decimos si está bien o mal.",
        ],
        actividad="Armen un rompecabezas entre dos: uno arma y el otro revisa cada pieza. Al final, pídanle a una tercera persona que lo revise. ¿Encontró algo que ustedes no vieron?",
        grandes=[
            "Verde de arriba: TC018 cambió el enunciado a propósito (por ejemplo, ½ → ⅓) y comprobó que cada cambio da otra pregunta: 14 de 14 filas salieron como se predijo; TC023 comprobó en Lean que el <code>riemannZeta</code> de Mathlib es la única función que coincide con la serie Σ n<sup>−s</sup>. Eso mide el enunciado, no la prueba.",
            "Verde del medio: los 175 187 módulos compilan con exit 0 y 0 líneas <code>error:</code> (B1-b, <code>experiments/B1/RESULTADOS.md</code>); los 5 teoremas usan solo <code>propext</code>, <code>Classical.choice</code> y <code>Quot.sound</code> (TC017-c); y con-leche, un revisor distinto del kernel de Lean, acepta los 5 teoremas y confirma que demuestran exactamente los enunciados (TC021-c2 y TC021-c3).",
            "Gris: <code>docs/alpoge/REVISION-remark.md</code> separa lo que podemos medir de lo que no. Esto no es una revisión por pares.",
        ],
    ),
]

if IDIOMA == "en":
    for e in ESCENAS:
        e.update(EN.ESCENAS[e["slug"]])   # «fuentes» (el comentario con las rutas) queda en español
    BASE = cambiar(BASE, EN.BASE, "base.plantilla")
    TODAS_ATRAS, TODAS_ADELANTE = EN.TODAS_ATRAS, EN.TODAS_ADELANTE
else:
    TODAS_ATRAS, TODAS_ADELANTE = "← Todas las escenas", "Todas las escenas →"
NAV_INDICE = f'<a href="index.html">{TODAS_ATRAS}</a>'


def idioma(slug):
    """Enlace a la misma página en el otro idioma (como prueba-gigante y giant-proof)."""
    if IDIOMA == "en":
        return (f'<link rel="alternate" hreflang="es" href="../{slug}">',
                f'<a class="idioma" href="../{slug}" lang="es" hreflang="es">Español</a>')
    return (f'<link rel="alternate" hreflang="en" href="en/{slug}">',
            f'<a class="idioma" href="en/{slug}" lang="en" hreflang="en">English</a>')


def armar(i, e):
    prev = ESCENAS[i - 1] if i > 0 else None
    sig = ESCENAS[i + 1] if i + 1 < len(ESCENAS) else None
    nav = (f'<a href="{prev["slug"]}.html">← {html.escape(prev["titulo"])}</a>' if prev else NAV_INDICE) + \
          (f'<a href="{sig["slug"]}.html">{html.escape(sig["titulo"])} →</a>' if sig else f'<a href="index.html">{TODAS_ADELANTE}</a>')
    texto = "    <ul>\n" + "".join(f"      <li>{l}</li>\n" for l in e["texto"]) + "    </ul>"
    grandes = "    <ul>\n" + "".join(f"      <li>{l}</li>\n" for l in e["grandes"]) + "    </ul>"
    js = (AQUI / "js" / f'{e["slug"]}.js').read_text().rstrip()
    if IDIOMA == "en":
        js = cambiar(js, EN.JS[e["slug"]], f'js/{e["slug"]}.js')
    alterno, enlace = idioma(f'{e["slug"]}.html')
    out = BASE
    for k, v in {
        "__TITULO__": html.escape(e["titulo"]), "__DESCRIPCION__": html.escape(e["descripcion"], quote=True),
        "__FUENTES__": e["fuentes"], "__ESTILO__": "", "__NUM__": str(i + 1),
        "__PREGUNTA__": html.escape(e["pregunta"]), "__H1__": html.escape(e["h1"]),
        "__ARIA__": html.escape(e["aria"], quote=True), "__TEXTO__": texto, "__ACTIVIDAD__": html.escape(e["actividad"]),
        "__GRANDES__": grandes, "__NAV__": nav, "__ESCENA__": js,
        "__ALTERNO__": alterno, "__IDIOMA__": enlace,
    }.items():
        out = out.replace(k, v)
    assert "__" not in out.replace("__listo", ""), [l for l in out.splitlines() if "__" in l][:3]
    (DEST / f'{e["slug"]}.html').write_text(out)


if __name__ == "__main__":
    DEST.mkdir(parents=True, exist_ok=True)
    for i, e in enumerate(ESCENAS):
        armar(i, e)
    print("listo:", ", ".join(e["slug"] for e in ESCENAS))
