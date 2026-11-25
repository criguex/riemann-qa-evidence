"""Une los cuadros de grabar_gifs.mjs en un GIF que se repite, para el README.

Uso: python3 site/pruebas/armar_gif.py <carpeta-de-cuadros> <salida.gif> [ms-por-cuadro] [ancho]
Necesita Pillow. Si el GIF pasa de 3 MB, lo vuelve a armar con la mitad de los cuadros
(el doble de ms por cuadro) y, si sigue pesado, más angosto.
"""
import sys
from pathlib import Path

from PIL import Image

LIMITE = 3 * 1024 * 1024


def armar(cuadros, salida, ms, ancho):
    rgb = []
    for c in cuadros:
        im = Image.open(c).convert("RGB")
        if ancho and im.width != ancho:
            im = im.resize((ancho, round(im.height * ancho / im.width)), Image.LANCZOS)
        rgb.append(im)
    # Una sola paleta para todos los cuadros: Pillow recorta cada cuadro a lo que cambió comparando
    # índices de color, y con paletas distintas por cuadro quedan pedazos del cuadro anterior.
    muestra = rgb[:: max(1, len(rgb) // 12)]
    mosaico = Image.new("RGB", (muestra[0].width, muestra[0].height * len(muestra)))
    for i, im in enumerate(muestra):
        mosaico.paste(im, (0, i * im.height))
    paleta = mosaico.quantize(colors=128, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    imgs = [im.quantize(palette=paleta, dither=Image.Dither.NONE) for im in rgb]
    imgs[0].save(salida, save_all=True, append_images=imgs[1:], duration=ms, loop=0, optimize=False, disposal=1)
    return Path(salida).stat().st_size


def main():
    carpeta, salida = Path(sys.argv[1]), Path(sys.argv[2])
    ms = int(sys.argv[3]) if len(sys.argv) > 3 else 125
    ancho = int(sys.argv[4]) if len(sys.argv) > 4 else 0
    cuadros = sorted(carpeta.glob("*.png"))
    if not cuadros:
        raise SystemExit(f"no hay cuadros en {carpeta}")
    salida.parent.mkdir(parents=True, exist_ok=True)
    paso = 1
    while True:
        usados = cuadros[::paso]
        peso = armar(usados, salida, ms * paso, ancho)
        if peso <= LIMITE or (paso >= 2 and ancho and ancho <= 360):
            break
        if paso == 1:
            paso = 2
        else:
            ancho = round((ancho or Image.open(cuadros[0]).width) * 0.8)
    print(f"{salida}: {len(usados)} cuadros, {len(usados) * ms * paso / 1000:.1f} s, {peso / 1024:.0f} KB")


if __name__ == "__main__":
    main()
