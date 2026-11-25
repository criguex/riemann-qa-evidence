#!/usr/bin/env python3
"""Arma site/escenas/index.html con las escenas de armar.py. Uso: python3 armar_indice.py <carpeta destino>"""
import html, pathlib, re, sys, importlib.util
AQUI = pathlib.Path(__file__).parent
DEST = pathlib.Path(sys.argv[1])
spec = importlib.util.spec_from_file_location("armar", AQUI / "armar.py")
sys.argv = [sys.argv[0], str(DEST)]
armar = importlib.util.module_from_spec(spec); spec.loader.exec_module(armar)
base = (AQUI / "base.plantilla").read_text()
estilo = base.split("<style>")[1].split("/* SVG del dibujo */")[0]
tarjetas = ""
for i, e in enumerate(armar.ESCENAS, 1):
    tarjetas += f'''    <li><a href="{e["slug"]}.html"><span class="numero" aria-hidden="true">{i}</span><span class="texto">
      <span class="pide">Un niño pregunta: «{html.escape(e["pregunta"])}»</span>
      <strong class="nombre">{html.escape(e["h1"])}</strong>
      <span class="casa"><b>En casa o en el salón:</b> {html.escape(e["actividad"])}</span>
      <span class="ir">Ver la escena {i} →</span></span></a></li>
'''
pagina = f'''<!doctype html>
<html lang="es">
<meta charset="utf-8">
<title>Escenas para niños</title>
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="description" content="Seis dibujos animados cortos, en bucle, para que niños de primaria entiendan la hipótesis de Riemann y la revisión de la prueba de Alpöge.">
<!-- Índice de las escenas. Página sola, sin dependencias externas. Las preguntas salen de una lectura hecha por una IA que hizo de niño de 10 años
     (no es una prueba con niños de verdad). Las cifras de cada escena y su ruta están en un comentario al principio de cada página. -->
<style>{estilo}
.lista {{ list-style: none; margin: 0; padding: 0; display: grid; gap: 14px; }}
.lista a {{ display: grid; grid-template-columns: auto minmax(0, 1fr); gap: 14px; align-items: start; text-decoration: none; background: var(--ficha); border: 2px solid var(--borde); border-radius: 18px; padding: 16px; }}
.lista a:hover {{ border-color: var(--tinta); }}
.numero {{ font: 800 1.6rem/1 var(--f-titulo); background: var(--amarillo); color: var(--sobre-amarillo); border: 2px solid var(--tinta); border-radius: 50%; width: 2.2em; height: 2.2em; display: grid; place-items: center; }}
.texto {{ display: grid; gap: 6px; min-width: 0; }}
.pide {{ color: var(--tinta-suave); }}
.nombre {{ font: 800 1.45rem/1.15 var(--f-titulo); }}
.casa {{ font-size: 1.05rem; }}
.ir {{ font-weight: 700; text-decoration: underline; text-decoration-thickness: 2px; text-underline-offset: 3px; }}
</style>
<body>
<header class="barra envoltura">
  <a href="../index.html">← Portada del sitio</a>
  <span class="etiqueta">6 escenas</span>
</header>
<main class="envoltura" id="contenido">
  <h1>Escenas para niños</h1>
  <p class="pregunta">Seis dibujos animados, cortos y en bucle. Cada uno responde la pregunta de un niño.</p>
  <ol class="lista">
{tarjetas}  </ol>
  <section class="ojo" aria-label="Antes de empezar">
    <strong>Antes de empezar</strong>
    <p>Alguien dice que demostró la regla de Riemann. Todavía se está revisando. Estos dibujos no dicen si la prueba está bien o mal.</p>
  </section>
  <p class="pregunta" style="font-size:1rem">Las preguntas salen de una lectura en la que una IA hizo de niño de 10 años. No es una prueba con niños de verdad.</p>
</main>
<footer class="pie envoltura">
  <nav aria-label="Sitio"><a href="../index.html">← Portada del sitio</a><a href="galletas.html">Empezar por la escena 1 →</a></nav>
  <p class="ia">Dibujos hechos por una IA (Claude) a pedido de Cristian Guerra. No reemplazan a matemáticos de verdad.</p>
</footer>
</html>
'''
(DEST / "index.html").write_text(pagina)
print("índice listo")
