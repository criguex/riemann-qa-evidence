"""TC024 · Gráfica: tiempo contra bits, escala logarítmica, una línea por método. Modelo: tools/grafica_recursos.py.

Uso:  python3 -I experiments/TC024/grafica.py evidence/TC024 evidence/TC024/video/tc024-tiempos.svg
Dos paneles con el mismo tipo de eje (log10 de segundos contra bits de n): arriba, solo lo medido; abajo, lo medido
más la EXTRAPOLACIÓN (punteada y gris) hasta 1024 y 2048 bits. Al pasar el mouse por un punto se ve su valor (<title>).
Datos: medianas.tsv, ajustes.json y h1.json de la carpeta de evidencia. Nada se escribe a mano.
"""
import json
import math
import sys
from pathlib import Path

ANIO_S = 365.25 * 86400
W, M_IZQ, M_DER = 760, 74, 40
METODOS = [("tentativa", "División por tentativa", 1), ("rho", "Pollard ρ (Brent)", 2), ("flint", "FLINT (criba cuadrática)", 3)]


def leer_tsv(ruta):
    l = Path(ruta).read_text().splitlines()
    cab = l[0].split("\t")
    return [dict(zip(cab, x.split("\t"))) for x in l[1:] if x.strip()]


def L_half(bits):
    ln = bits * math.log(2)
    return math.sqrt(ln * math.log(ln))


def curva_ajuste(m, aj, b):
    """log10 de segundos según el ajuste del método (EXTRAPOLACIÓN fuera de lo medido)."""
    if m == "flint":
        return (aj["a"] + aj["c"] * L_half(b)) / math.log(10)
    return (aj["a"] + aj["b"] * b) * math.log10(2)


def unidad(l10):
    s = 10 ** l10
    for lim, txt, div in ((1e-3, "µs", 1e-6), (1, "ms", 1e-3), (60, "s", 1), (3600, "min", 60), (86400, "h", 3600), (ANIO_S, "días", 86400)):
        if s < lim:
            return f"{s / div:.3g} {txt}".replace(".", ",")
    a = s / ANIO_S
    return f"{a:.3g} años".replace(".", ",") if a < 1e6 else f"10^{math.log10(a):.0f} años"


def panel(y0, alto, xmin, xmax, ymin, ymax, titulo, series, extras, ticks_y, ticks_x):
    ancho = W - M_IZQ - M_DER
    px = lambda x: M_IZQ + ancho * (x - xmin) / (xmax - xmin)
    py = lambda y: y0 + 30 + (alto - 60) * (1 - (y - ymin) / (ymax - ymin))
    s = [f'<text class="t2" x="{M_IZQ}" y="{y0 + 16}">{titulo}</text>']
    for v, txt in ticks_y:
        if ymin <= v <= ymax:
            s.append(f'<line class="grid" x1="{M_IZQ}" x2="{M_IZQ + ancho}" y1="{py(v):.1f}" y2="{py(v):.1f}"/>')
            s.append(f'<text class="t3" x="{M_IZQ - 8}" y="{py(v) + 4:.1f}" text-anchor="end">{txt}</text>')
    s.append(f'<line class="eje" x1="{M_IZQ}" x2="{M_IZQ + ancho}" y1="{py(ymin):.1f}" y2="{py(ymin):.1f}"/>')
    for v in ticks_x:
        s.append(f'<text class="t3" x="{px(v):.1f}" y="{py(ymin) + 16:.1f}" text-anchor="middle">{v}</text>')
    s += [e(px, py) for e in extras]
    for serie in series:
        clase, pts, etiqueta, punteada, tips = serie[:5]
        dx, dy, anc = serie[5] if len(serie) > 5 else (8, 4, "start")
        if len(pts) < 2:
            continue
        d = " ".join(f"{'M' if j == 0 else 'L'}{px(x):.1f},{py(y):.1f}" for j, (x, y) in enumerate(pts))
        s.append(f'<path class="{clase}{" punteada" if punteada else ""}" d="{d}"/>')
        if tips:
            for (x, y), t in zip(pts, tips):
                s.append(f'<circle class="{clase}-p" cx="{px(x):.1f}" cy="{py(y):.1f}" r="3.5"/>')
                s.append(f'<circle class="hit" cx="{px(x):.1f}" cy="{py(y):.1f}" r="8"><title>{t}</title></circle>')
        if etiqueta:
            x, y = pts[-1]
            s.append(f'<text class="t1" x="{px(x) + dx:.1f}" y="{py(y) + dy:.1f}" text-anchor="{anc}">{etiqueta}</text>')
    return s, px, py


def main():
    d, salida = Path(sys.argv[1]), Path(sys.argv[2])
    med = leer_tsv(d / "medianas.tsv")
    aj = json.loads((d / "ajustes.json").read_text())
    h1 = json.loads((d / "h1.json").read_text())
    medidos = {}
    for f in med:
        if f["mediana_s"] and int(f["terminaron"]) == int(f["intentos"]):
            medidos.setdefault(f["metodo"], []).append((int(f["n_bits"]), math.log10(float(f["mediana_s"]))))
    mult = sorted((r["n_bits"], math.log10(r["mediana_s"])) for r in h1["filas"] if r["impl"] == "int de Python" and r["n_bits"] <= 2048)
    edad_l10 = math.log10(aj["edad_universo_anios"] * ANIO_S)
    anio_l10 = math.log10(ANIO_S)
    alto_a, alto_b = 330, 420
    H = 70 + alto_a + 20 + alto_b + 70
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="system-ui, sans-serif" role="img" '
         f'aria-label="TC024: tiempo de multiplicar y de des-multiplicar contra el tamaño del candado">',
         "<style>",
         ".fondo{fill:#fcfcfb}.t1{fill:#0b0b0b;font-size:12px}.t2{fill:#0b0b0b;font-size:13px;font-weight:600}"
         ".t3{fill:#898781;font-size:11px;font-variant-numeric:tabular-nums}.grid{stroke:#e1e0d9;stroke-width:1}.eje{stroke:#c3c2b7;stroke-width:1}"
         ".titulo{fill:#0b0b0b;font-size:16px;font-weight:600}.nota{fill:#52514e;font-size:11px}"
         ".s1{fill:none;stroke:#2a78d6;stroke-width:2}.s1-p{fill:#2a78d6;stroke:#fcfcfb;stroke-width:1.5}"
         ".s2{fill:none;stroke:#eb6834;stroke-width:2}.s2-p{fill:#eb6834;stroke:#fcfcfb;stroke-width:1.5}"
         ".s3{fill:none;stroke:#1baf7a;stroke-width:2}.s3-p{fill:#1baf7a;stroke:#fcfcfb;stroke-width:1.5}"
         ".s7{fill:none;stroke:#4a3aa7;stroke-width:2}.s7-p{fill:#4a3aa7;stroke:#fcfcfb;stroke-width:1.5}"
         ".ext{fill:none;stroke:#898781;stroke-width:2}.ext-p{fill:#898781;stroke:#fcfcfb;stroke-width:1.5}.punteada{stroke-dasharray:5 4}.zona{fill:#898781;fill-opacity:.10}"
         ".marca{stroke:#52514e;stroke-width:1;stroke-dasharray:2 3}.ref{stroke:#c3c2b7;stroke-width:1}"
         ".hit{fill:transparent}.hit:hover{fill:rgba(42,120,214,.18)}",
         "@media (prefers-color-scheme: dark){.fondo{fill:#1a1a19}.t1,.t2,.titulo{fill:#fff}.nota{fill:#c3c2b7}.grid{stroke:#2c2c2a}.eje{stroke:#383835}"
         ".s1{stroke:#3987e5}.s1-p{fill:#3987e5;stroke:#1a1a19}.s2{stroke:#d95926}.s2-p{fill:#d95926;stroke:#1a1a19}"
         ".s3{stroke:#199e70}.s3-p{fill:#199e70;stroke:#1a1a19}.s7{stroke:#9085e9}.s7-p{fill:#9085e9;stroke:#1a1a19}"
         ".ext{stroke:#898781}.ext-p{stroke:#1a1a19}.zona{fill:#c3c2b7;fill-opacity:.08}.marca{stroke:#c3c2b7}.ref{stroke:#383835}}",
         "</style>",
         f'<rect class="fondo" width="{W}" height="{H}"/>',
         f'<text class="titulo" x="{M_IZQ}" y="28">TC024 · Multiplicar es instantáneo; des-multiplicar explota</text>',
         f'<text class="nota" x="{M_IZQ}" y="46">Mediana de 3 semiprimos balanceados por tamaño, un núcleo de guerra. Eje vertical logarítmico.</text>']
    # ---- Panel A: solo lo medido
    todos = [y for v in medidos.values() for _, y in v] + [y for _, y in mult]
    ya0, ya1 = math.floor(min(todos)) - 0.3, math.ceil(max(todos)) + 0.3
    xa1 = max(x for v in medidos.values() for x, _ in v) + 20
    nombres = {-8: "10 ns", -7: "100 ns", -6: "1 µs", -5: "10 µs", -4: "100 µs", -3: "1 ms", -2: "10 ms", -1: "100 ms", 0: "1 s", 1: "10 s", 2: "100 s", 3: "1000 s"}
    ticks_a = [(v, nombres.get(v, f"10^{v} s")) for v in range(math.floor(ya0), math.ceil(ya1) + 1)]
    series_a = []
    for m, nombre, k in METODOS:
        pts = sorted(medidos.get(m, []))
        off = {"tentativa": (-8, -10, "end"), "rho": (8, 4, "start"), "flint": (-8, -12, "end")}[m]
        series_a.append((f"s{k}", pts, nombre, False, [f"{nombre}, n de {x} bits: mediana {unidad(y)}" for x, y in pts], off))
    mult_a = [(x, y) for x, y in mult if x <= xa1]
    series_a.append(("s7", mult_a, "Multiplicar p × q (H1, int de Python)", False, [f"Multiplicar, n de {x} bits: {unidad(y)}" for x, y in mult_a], (-8, -12, "end")))
    sa, _, _ = panel(60, alto_a, 0, xa1, ya0, ya1, "Lo medido (H1 y H2)", series_a, [], ticks_a, list(range(0, int(xa1) + 1, 50)))
    s += sa
    # ---- Panel B: medido + extrapolado
    y0b = 60 + alto_a + 20
    gn = aj["referencia_gnfs"]["anios_nucleo"]
    # Escala del panel B: hasta un poco más arriba de la curva más baja a 2048 bits (FLINT o GNFS); las que se salen llevan flecha.
    bajas = [aj["metodos"]["flint"]["extrapolacion_log10_s"]["2048"], math.log10(gn["2048"] * ANIO_S)]
    yb0, yb1 = -6, math.ceil((max(bajas) + 8) / 10) * 10
    ultimo = max(x for v in medidos.values() for x, _ in v)
    series_b, extras = [], []
    extras.append(lambda px, py: f'<rect class="zona" x="{px(ultimo):.1f}" y="{py(yb1):.1f}" width="{px(2100) - px(ultimo):.1f}" height="{py(yb0) - py(yb1):.1f}"/>'
                  f'<text class="t3" x="{px(ultimo) + 6:.1f}" y="{py(yb0) - 8:.1f}">EXTRAPOLACIÓN (no medido)</text>')
    for xb in (1024, 2048):
        extras.append(lambda px, py, xb=xb: f'<line class="marca" x1="{px(xb):.1f}" x2="{px(xb):.1f}" y1="{py(yb0):.1f}" y2="{py(yb1):.1f}"/>'
                      f'<text class="t1" x="{px(xb):.1f}" y="{py(yb0) + 30:.1f}" text-anchor="middle">{xb} bits</text>')
    extras.append(lambda px, py: f'<line class="ref" x1="{px(0):.1f}" x2="{px(2100):.1f}" y1="{py(edad_l10):.1f}" y2="{py(edad_l10):.1f}"/>'
                  f'<text class="t3" x="{px(300):.1f}" y="{py(edad_l10) - 5:.1f}">edad del universo: 1,38·10¹⁰ años</text>')
    for m, nombre, k in METODOS:
        pts = sorted(medidos.get(m, []))
        info = aj["metodos"].get(m, {})
        series_b.append((f"s{k}", pts, None, False, None))
        if "a" in info and pts:
            desde = info["puntos_del_ajuste"][-1]
            xs = list(range(desde, 2049, 8)) + [2048]
            ext = [(x, curva_ajuste(m, info, x)) for x in xs]
            l10a = info["extrapolacion_log10_anios"]["2048"]
            if ext[-1][1] > yb1:  # se sale por arriba: se corta donde cruza y se anota con flecha
                j = next(i for i, (_, y) in enumerate(ext) if y > yb1)
                (x0, y0_), (x1, y1_) = ext[j - 1], ext[j]
                xc = x0 + (x1 - x0) * (yb1 - y0_) / (y1_ - y0_)
                ext = ext[:j] + [(xc, yb1)]
                off = {"tentativa": (6, 14, "start"), "rho": (6, 30, "start")}[m]
                series_b.append(("ext", ext, f"↑ {nombre}: a 2048 bits, ~10^{l10a:.0f} años (fuera de escala)", True, None, off))
            else:
                series_b.append(("ext", ext, f"{nombre}: ~10^{l10a:.0f} años (extrapolado)", True, None, (-10, -10, "end")))
    gpts = [(829, math.log10(2700 * ANIO_S)), (1024, math.log10(gn["1024"] * ANIO_S)), (2048, math.log10(gn["2048"] * ANIO_S))]
    series_b.append(("ext", gpts, f"GNFS, referencia: ~10^{math.log10(gn['2048']):.0f} años-núcleo", True,
                     [f"RSA-250 (829 bits): 2700 años-núcleo (récord publicado, no medido aquí)",
                      f"1024 bits: {gn['1024']:.3g} años-núcleo (escala GNFS, no medido)".replace(".", ","),
                      f"2048 bits: {gn['2048']:.3g} años-núcleo (escala GNFS, no medido)".replace(".", ",")], (-10, 18, "end")))
    paso = 10
    ticks_b = [(v, "1 s" if v == 0 else f"10<tspan dy=\"-5\" font-size=\"9\">{v}</tspan><tspan dy=\"5\"> s</tspan>") for v in range(0, int(yb1) + 1, paso)]
    sb, _, _ = panel(y0b, alto_b, 0, 2100, yb0, yb1, "Medido y extrapolado hasta 2048 bits (un núcleo)", series_b, extras, ticks_b, [0, 256, 512, 768, 1024, 1280, 1536, 1792, 2048])
    s += sb
    s.append(f'<text class="nota" x="{M_IZQ}" y="{H - 30}">Datos: evidence/TC024/medianas.tsv, ajustes.json y h1.json. Gris punteado: extrapolación de cada ajuste.</text>')
    s.append(f'<text class="nota" x="{M_IZQ}" y="{H - 14}">GNFS: escala L[1/3] anclada en RSA-250 (Wikipedia). Nada de 1024 ni 2048 bits se midió en H2.</text></svg>')
    salida.parent.mkdir(parents=True, exist_ok=True)
    salida.write_text("\n".join(s), encoding="utf-8")
    print(salida)


if __name__ == "__main__":
    main()
