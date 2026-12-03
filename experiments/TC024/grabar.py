"""TC024 · Graba la animación cuadro por cuadro con Playwright y Chromium (headless), sin tiempo real.

Uso:  python grabar.py <candados.html> <carpeta de cuadros> [cuadros por segundo, 25]
Carga la página con ?quieto, llama window.__pintar(t) para cada cuadro y toma una captura de 1280×720.
El MP4 y el GIF se arman después con ffmpeg.
"""
import sys
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

html, carpeta = Path(sys.argv[1]).resolve(), Path(sys.argv[2])
fps = int(sys.argv[3]) if len(sys.argv) > 3 else 25
carpeta.mkdir(parents=True, exist_ok=True)
t0 = time.time()
with sync_playwright() as pw:
    nav = pw.chromium.launch()
    pag = nav.new_page(viewport={"width": 1280, "height": 720}, device_scale_factor=1)
    pag.goto(html.as_uri() + "?quieto")
    pag.wait_for_function("typeof window.__pintar === 'function'")
    dur = pag.evaluate("window.__duracion")
    n = int(dur * fps)
    for i in range(n):
        pag.evaluate(f"window.__pintar({i / fps})")
        pag.screenshot(path=str(carpeta / f"c{i:05d}.png"))
    print(f"{n} cuadros a {fps} fps ({dur} s) en {time.time() - t0:.1f} s; Chromium {nav.version}")
    nav.close()
