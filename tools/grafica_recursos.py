"""Gráfica de recursos de un build: tres paneles chicos (módulos hechos, RAM usada, disco crecido) contra minutos.

Uso:  python3 -I tools/grafica_recursos.py <recursos.csv> <resumen.json> <salida.svg> [--titulo "B0 · war"]
Un panel por medida, cada uno con su eje (no hay eje doble). Un solo color por serie; el texto va en tinta neutra.
Al pasar el mouse por un punto se ve su valor (<title>). La tabla de datos es el propio recursos.csv.
"""
import argparse
import json
from pathlib import Path

AZUL_CLARO, AZUL_OSCURO = "#2a78d6", "#3987e5"
W, H_PANEL, M_IZQ, M_DER, M_SUP, M_INF = 720, 170, 64, 84, 34, 30


def panel(i, titulo, unidad, xs, ys, xmax, fmt):
    y0 = 60 + i * (H_PANEL + 16)
    ancho, alto = W - M_IZQ - M_DER, H_PANEL - M_SUP - M_INF
    ymax = max(ys) if ys and max(ys) > 0 else 1
    ymax *= 1.1
    px = lambda x: M_IZQ + ancho * (x / xmax if xmax else 0)
    py = lambda y: y0 + M_SUP + alto * (1 - y / ymax)
    s = [f'<text class="t2" x="{M_IZQ}" y="{y0 + 18}">{titulo} <tspan class="t3">({unidad})</tspan></text>']
    for k in range(5):
        v = ymax * k / 4
        yy = py(v)
        s.append(f'<line class="grid" x1="{M_IZQ}" x2="{M_IZQ + ancho}" y1="{yy:.1f}" y2="{yy:.1f}"/>')
        s.append(f'<text class="t3" x="{M_IZQ - 8}" y="{yy + 4:.1f}" text-anchor="end">{fmt(v)}</text>')
    s.append(f'<line class="eje" x1="{M_IZQ}" x2="{M_IZQ + ancho}" y1="{py(0):.1f}" y2="{py(0):.1f}"/>')
    paso = 5 if xmax <= 40 else 10 if xmax <= 90 else 30
    for m in range(0, int(xmax) + 1, paso):
        s.append(f'<text class="t3" x="{px(m):.1f}" y="{y0 + H_PANEL - 10}" text-anchor="middle">{m}</text>')
    if xs:
        d = " ".join(f"{'M' if j == 0 else 'L'}{px(x):.1f},{py(y):.1f}" for j, (x, y) in enumerate(zip(xs, ys)))
        s.append(f'<path class="serie" d="{d}"/>')
        for x, y in zip(xs, ys):
            s.append(f'<circle class="hit" cx="{px(x):.1f}" cy="{py(y):.1f}" r="7"><title>min {x:.1f}: {fmt(y)} {unidad}</title></circle>')
        s.append(f'<circle class="punto" cx="{px(xs[-1]):.1f}" cy="{py(ys[-1]):.1f}" r="4"/>')
        s.append(f'<text class="t1" x="{px(xs[-1]) + 8:.1f}" y="{py(ys[-1]) + 4:.1f}">{fmt(ys[-1])}</text>')
    return s


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv")
    ap.add_argument("resumen")
    ap.add_argument("svg")
    ap.add_argument("--titulo", default="Recursos del build")
    a = ap.parse_args()
    filas = [l.split(",") for l in Path(a.csv).read_text().splitlines()[1:] if l.count(",") >= 6]
    t0 = float(filas[0][0])
    mins = [(float(f[0]) - t0) / 60 for f in filas]
    ram = [float(f[1]) / 2**20 for f in filas]
    disco = [(float(f[4]) - float(filas[0][4])) / 2**30 for f in filas]
    r = json.loads(Path(a.resumen).read_text())
    b = r["pasos"].get("build", {})
    serie = b.get("hechos_por_minuto_acumulado", [])
    # El build empieza después de la caché y de Statements: su minuto 0 se corre a ese desfase.
    desfase = (r["pasos"]["cache"].get("duracion_s", 0) + r["pasos"]["statements"].get("duracion_s", 0)) / 60
    mx = [desfase + k + 1 for k in range(len(serie))]
    xmax = max(mins + mx) if (mins or mx) else 1
    alto_total = 60 + 3 * (H_PANEL + 16) + 40
    entero = lambda v: f"{v:,.0f}".replace(",", " ")
    gb = lambda v: f"{v:.1f}"
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {alto_total}" font-family="system-ui, sans-serif" role="img" aria-label="{a.titulo}">',
         "<style>",
         f".fondo{{fill:#fcfcfb}}.t1{{fill:#0b0b0b;font-size:12px;font-variant-numeric:tabular-nums}}.t2{{fill:#0b0b0b;font-size:13px;font-weight:600}}"
         f".t3{{fill:#898781;font-size:11px;font-weight:400;font-variant-numeric:tabular-nums}}.grid{{stroke:#e1e0d9;stroke-width:1}}.eje{{stroke:#c3c2b7;stroke-width:1}}"
         f".serie{{fill:none;stroke:{AZUL_CLARO};stroke-width:2;stroke-linejoin:round}}.punto{{fill:{AZUL_CLARO};stroke:#fcfcfb;stroke-width:2}}"
         ".hit{fill:transparent}.hit:hover{fill:rgba(42,120,214,.18)}.titulo{fill:#0b0b0b;font-size:16px;font-weight:600}.nota{fill:#52514e;font-size:11px}",
         f"@media (prefers-color-scheme: dark){{.fondo{{fill:#1a1a19}}.t1,.t2,.titulo{{fill:#fff}}.nota{{fill:#c3c2b7}}.grid{{stroke:#2c2c2a}}.eje{{stroke:#383835}}"
         f".serie{{stroke:{AZUL_OSCURO}}}.punto{{fill:{AZUL_OSCURO};stroke:#1a1a19}}}}",
         "</style>",
         f'<rect class="fondo" width="{W}" height="{alto_total}"/>',
         f'<text class="titulo" x="{M_IZQ}" y="28">{a.titulo}</text>',
         f'<text class="nota" x="{M_IZQ}" y="46">Minutos desde el inicio del piloto. Datos: recursos.csv (cada 15 s) y el log sellado del build.</text>']
    s += panel(0, "Módulos terminados por lake", "acumulado", mx, serie, xmax, entero)
    s += panel(1, "RAM usada en WSL", "GB", mins, ram, xmax, gb)
    s += panel(2, "Disco usado de más", "GB", mins, disco, xmax, gb)
    s.append(f'<text class="nota" x="{M_IZQ}" y="{alto_total - 12}">minutos</text></svg>')
    Path(a.svg).write_text("\n".join(s), encoding="utf-8")
    print(a.svg)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
